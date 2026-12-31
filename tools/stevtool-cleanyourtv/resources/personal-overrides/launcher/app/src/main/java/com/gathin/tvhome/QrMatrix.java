package com.gathin.tvhome;

import java.nio.charset.StandardCharsets;

/**
 * Compact pure-Java QR Code encoder (ISO/IEC 18004, Byte Mode, ECC Level L, Versions 1..4: up to 78 UTF-8 bytes).
 * Enough for any local LAN pairing URL like "http://192.168.100.9:8765" with zero external dependencies.
 */
final class QrMatrix {

    final int size;
    private final boolean[][] modules;
    private final boolean[][] isFunction;

    // Version 1..4 ECC-L capacities (single block, 0..1 alignment patterns)
    private static final int[] DATA_CODEWORDS = {0, 19, 34, 55, 80};
    private static final int[] ECC_CODEWORDS  = {0, 7,  10, 15, 20};
    private static final int[] ALIGN_POS      = {0, 0,  18, 22, 26};

    private QrMatrix(int version) {
        this.size = 17 + version * 4;
        this.modules = new boolean[size][size];
        this.isFunction = new boolean[size][size];
    }

    boolean get(int x, int y) {
        return x >= 0 && y >= 0 && x < size && y < size && modules[y][x];
    }

    static QrMatrix encode(String text) {
        byte[] data = text.getBytes(StandardCharsets.UTF_8);
        int version = 0;
        for (int v = 1; v <= 4; v++) {
            // 4-bit mode + 8-bit length + 8*N data bits <= DATA_CODEWORDS[v]*8
            if (12 + data.length * 8 <= DATA_CODEWORDS[v] * 8) {
                version = v;
                break;
            }
        }
        if (version == 0) {
            throw new IllegalArgumentException("URL too long for Version 1-4 QR: " + data.length + " bytes");
        }
        int totalData = DATA_CODEWORDS[version];
        int totalEcc = ECC_CODEWORDS[version];

        // Build bitstream: Byte mode (0100), 8-bit length, payload, terminator, pad bytes
        int[] bits = new int[totalData * 8];
        int bitLen = 0;
        bitLen = appendBits(bits, bitLen, 0b0100, 4);
        bitLen = appendBits(bits, bitLen, data.length, 8);
        for (byte b : data) bitLen = appendBits(bits, bitLen, b & 0xFF, 8);
        int term = Math.min(4, totalData * 8 - bitLen);
        bitLen += term;
        while ((bitLen & 7) != 0) bitLen++;

        byte[] codewords = new byte[totalData + totalEcc];
        for (int i = 0; i < bitLen / 8; i++) {
            int val = 0;
            for (int b = 0; b < 8; b++) val = (val << 1) | bits[i * 8 + b];
            codewords[i] = (byte) val;
        }
        int padIdx = 0;
        for (int i = bitLen / 8; i < totalData; i++) {
            codewords[i] = (byte) ((padIdx++ & 1) == 0 ? 0xEC : 0x11);
        }

        byte[] ecc = reedSolomon(codewords, totalData, totalEcc);
        System.arraycopy(ecc, 0, codewords, totalData, totalEcc);

        QrMatrix qr = new QrMatrix(version);
        qr.drawFunctionPatterns(version);
        qr.drawCodewords(codewords);
        // Use mask 0 ((x + y) % 2 == 0) with ECC-L format bits (01 000 -> BCH 111011111000100)
        qr.applyMask(0);
        qr.drawFormatBits(0x77C4); // ECC-L (01) + Mask 0 (000) masked with 101010000010010 = 0x77C4
        return qr;
    }

    private static int appendBits(int[] buf, int pos, int val, int count) {
        for (int i = count - 1; i >= 0; i--) {
            buf[pos++] = (val >>> i) & 1;
        }
        return pos;
    }

    private void setFunc(int x, int y, boolean dark) {
        modules[y][x] = dark;
        isFunction[y][x] = true;
    }

    private void drawFunctionPatterns(int version) {
        // Timing patterns
        for (int i = 0; i < size; i++) {
            setFunc(6, i, (i & 1) == 0);
            setFunc(i, 6, (i & 1) == 0);
        }
        // Finder patterns + separators
        drawFinder(3, 3);
        drawFinder(size - 4, 3);
        drawFinder(3, size - 4);
        // Alignment pattern (Versions 2..4)
        int align = ALIGN_POS[version];
        if (align > 0) {
            for (int dy = -2; dy <= 2; dy++) {
                for (int dx = -2; dx <= 2; dx++) {
                    int dist = Math.max(Math.abs(dx), Math.abs(dy));
                    setFunc(align + dx, align + dy, dist != 1);
                }
            }
        }
        // Reserve format info cells
        for (int i = 0; i <= 8; i++) {
            if (i != 6) {
                setFunc(8, i, false);
                setFunc(i, 8, false);
            }
        }
        for (int i = 0; i < 8; i++) {
            setFunc(size - 1 - i, 8, false);
            if (i < 7) setFunc(8, size - 1 - i, false);
        }
        // Dark module
        setFunc(8, size - 8, true);
    }

    private void drawFinder(int cx, int cy) {
        for (int dy = -4; dy <= 4; dy++) {
            for (int dx = -4; dx <= 4; dx++) {
                int x = cx + dx, y = cy + dy;
                if (x < 0 || y < 0 || x >= size || y >= size) continue;
                int dist = Math.max(Math.abs(dx), Math.abs(dy));
                setFunc(x, y, dist != 2 && dist != 4);
            }
        }
    }

    private void drawCodewords(byte[] data) {
        int bitIdx = 0;
        int totalBits = data.length * 8;
        for (int right = size - 1; right >= 1; right -= 2) {
            if (right == 6) right = 5;
            for (int vert = 0; vert < size; vert++) {
                boolean upward = ((right + 1) & 2) == 0;
                int y = upward ? (size - 1 - vert) : vert;
                for (int j = 0; j < 2; j++) {
                    int x = right - j;
                    if (!isFunction[y][x]) {
                        boolean dark = false;
                        if (bitIdx < totalBits) {
                            dark = (((data[bitIdx >>> 3] & 0xFF) >>> (7 - (bitIdx & 7))) & 1) != 0;
                            bitIdx++;
                        }
                        modules[y][x] = dark;
                    }
                }
            }
        }
    }

    private void applyMask(int mask) {
        for (int y = 0; y < size; y++) {
            for (int x = 0; x < size; x++) {
                if (isFunction[y][x]) continue;
                boolean invert = mask == 0 && ((x + y) & 1) == 0;
                if (invert) modules[y][x] = !modules[y][x];
            }
        }
    }

    private void drawFormatBits(int formatBits) {
        // First copy around top-left finder
        for (int i = 0; i <= 5; i++) setFunc(8, i, ((formatBits >>> i) & 1) != 0);
        setFunc(8, 7, ((formatBits >>> 6) & 1) != 0);
        setFunc(8, 8, ((formatBits >>> 7) & 1) != 0);
        setFunc(7, 8, ((formatBits >>> 8) & 1) != 0);
        for (int i = 9; i < 15; i++) setFunc(14 - i, 8, ((formatBits >>> i) & 1) != 0);
        // Second copy split across top-right & bottom-left
        for (int i = 0; i < 8; i++) setFunc(size - 1 - i, 8, ((formatBits >>> i) & 1) != 0);
        for (int i = 8; i < 15; i++) setFunc(8, size - 15 + i, ((formatBits >>> i) & 1) != 0);
        setFunc(8, size - 8, true);
    }

    // ---- GF(256) Reed-Solomon (primitive polynomial 0x11D) --------------------------------------

    private static byte[] reedSolomon(byte[] data, int dataLen, int eccLen) {
        byte[] gen = rsGenerator(eccLen);
        byte[] rem = new byte[eccLen];
        for (int i = 0; i < dataLen; i++) {
            int factor = (data[i] ^ rem[0]) & 0xFF;
            System.arraycopy(rem, 1, rem, 0, eccLen - 1);
            rem[eccLen - 1] = 0;
            for (int j = 0; j < eccLen; j++) {
                rem[j] ^= (byte) gfMul(gen[j] & 0xFF, factor);
            }
        }
        return rem;
    }

    private static byte[] rsGenerator(int degree) {
        byte[] result = new byte[degree];
        result[degree - 1] = 1;
        int root = 1;
        for (int i = 0; i < degree; i++) {
            for (int j = 0; j < degree; j++) {
                result[j] = (byte) gfMul(result[j] & 0xFF, root);
                if (j + 1 < degree) result[j] ^= result[j + 1];
            }
            root = gfMul(root, 0x02);
        }
        return result;
    }

    private static int gfMul(int x, int y) {
        int z = 0;
        for (int i = 7; i >= 0; i--) {
            z = (z << 1) ^ ((z >>> 7) * 0x11D);
            z ^= ((y >>> i) & 1) * x;
        }
        return z;
    }
}
