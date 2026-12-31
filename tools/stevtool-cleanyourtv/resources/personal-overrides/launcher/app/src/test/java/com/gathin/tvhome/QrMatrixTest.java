package com.gathin.tvhome;

import org.junit.Test;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertTrue;

public class QrMatrixTest {

    @Test
    public void encodesLocalPairingUrlWithValidFinderPatterns() {
        QrMatrix qr = QrMatrix.encode("http://192.168.100.9:8765");
        assertEquals(25, qr.size); // 25 bytes fits in Version 2 (25x25)
        // Top-left finder center 3x3 solid dark + 1-module white ring
        assertTrue(qr.get(3, 3));
        assertTrue(qr.get(0, 0));
        assertFalse(qr.get(1, 1));
        assertFalse(qr.get(7, 3));
        // Dark module at (8, size - 8)
        assertTrue(qr.get(8, qr.size - 8));
        // Timing pattern alternating
        assertTrue(qr.get(6, 8));
        assertFalse(qr.get(6, 9));
    }
}
