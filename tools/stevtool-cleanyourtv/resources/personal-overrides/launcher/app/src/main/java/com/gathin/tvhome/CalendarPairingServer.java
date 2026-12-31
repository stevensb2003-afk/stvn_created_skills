package com.gathin.tvhome;

import android.os.Handler;
import android.os.Looper;

import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.Inet4Address;
import java.net.InetAddress;
import java.net.NetworkInterface;
import java.net.ServerSocket;
import java.net.Socket;
import java.net.URLDecoder;
import java.nio.charset.StandardCharsets;
import java.util.Enumeration;
import java.util.Locale;

/**
 * Ephemeral local-LAN Phone Companion Web App (shared by Classic & Minimal modes):
 *  1) Pick any photo from phone gallery with live 16:9 preview -> auto-optimized to 1080p JPEG (~180 KB)
 *  2) Human-friendly Google Calendar connector with 3-step guide, direct Google Calendar link & smart validation
 */
final class CalendarPairingServer {

    private static final int MAX_UPLOAD_BYTES = 3 * 1024 * 1024;

    interface Callback {
        void onCalendarUrlSubmitted(String url, boolean privacy);
        void onPhotoUploaded(byte[] jpegBytes);
        void onPhotoCleared();
    }

    private ServerSocket socket;
    private volatile boolean running;
    private final Handler main = new Handler(Looper.getMainLooper());
    private int port = -1;

    String start(String currentUrl, boolean currentPrivacy, boolean hasPhoto, Callback callback) throws IOException {
        try {
            socket = new ServerSocket(8765);
        } catch (IOException busy) {
            socket = new ServerSocket(0);
        }
        port = socket.getLocalPort();
        running = true;
        final String initUrl = currentUrl == null ? "" : currentUrl;
        final boolean initPrivacy = currentPrivacy;
        final boolean initHasPhoto = hasPhoto;

        Thread worker = new Thread(() -> {
            while (running && socket != null && !socket.isClosed()) {
                try (Socket client = socket.accept()) {
                    client.setSoTimeout(12_000);
                    handleClient(client, initUrl, initPrivacy, initHasPhoto, callback);
                } catch (IOException ignored) {
                }
            }
        }, "tvhome-companion");
        worker.setDaemon(true);
        worker.start();

        String ip = localIpv4();
        return "http://" + (ip != null ? ip : "127.0.0.1") + ":" + port;
    }

    void stop() {
        running = false;
        if (socket != null) {
            try { socket.close(); } catch (IOException ignored) {}
            socket = null;
        }
    }

    private void handleClient(Socket client, String currentUrl, boolean currentPrivacy,
                              boolean hasPhoto, Callback cb) throws IOException {
        InputStream in = client.getInputStream();
        String headerBlock = readHeaders(in);
        if (headerBlock.isEmpty()) return;
        String[] headerLines = headerBlock.split("\r\n");
        String[] reqParts = headerLines[0].split(" ");
        String method = reqParts.length > 0 ? reqParts[0] : "GET";
        String path = reqParts.length > 1 ? reqParts[1] : "/";

        int contentLen = 0;
        for (int i = 1; i < headerLines.length; i++) {
            String h = headerLines[i];
            if (h.toLowerCase(Locale.ROOT).startsWith("content-length:")) {
                try {
                    contentLen = Math.min(MAX_UPLOAD_BYTES, Integer.parseInt(h.substring(15).trim()));
                } catch (NumberFormatException ignored) {}
            }
        }

        if ("POST".equalsIgnoreCase(method) && "/save".equals(path)) {
            byte[] raw = readExact(in, Math.min(contentLen, 16384));
            String body = new String(raw, StandardCharsets.UTF_8);
            String url = "";
            boolean privacy = false;
            for (String pair : body.split("&")) {
                int eq = pair.indexOf('=');
                if (eq <= 0) continue;
                String k = URLDecoder.decode(pair.substring(0, eq), "UTF-8");
                String v = URLDecoder.decode(pair.substring(eq + 1), "UTF-8");
                if ("url".equals(k)) url = v.trim();
                else if ("privacy".equals(k)) privacy = "1".equals(v) || "on".equalsIgnoreCase(v);
            }
            final String finalUrl = url;
            final boolean finalPrivacy = privacy;
            String titleMsg = finalUrl.isEmpty() ? "Calendario desvinculado" : "¡Listo! Calendario conectado";
            String subMsg = finalUrl.isEmpty()
                    ? "Tu televisor ya no mostrará eventos."
                    : "Mira tu televisor: ya está sincronizando tus próximos eventos.";
            writeResponse(client.getOutputStream(), "text/html; charset=UTF-8",
                    "<!doctype html><html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
                            + "<style>body{font-family:-apple-system,BlinkMacSystemFont,sans-serif;background:#0a0d14;color:#fff;padding:36px 22px;max-width:460px;margin:auto;text-align:center}"
                            + ".badge{display:inline-block;padding:8px 14px;border-radius:99px;background:#132a1d;color:#6fdc8c;font-weight:600;margin-bottom:14px}"
                            + "h1{font-size:21px;margin:0 0 8px}p{color:#94a3b8;font-size:14px;line-height:1.5}a{display:inline-block;margin-top:18px;color:#8cc2ff;text-decoration:none;font-weight:600}</style></head><body>"
                            + "<div class='badge'>Enviado al TV</div><h1>" + titleMsg + "</h1><p>" + subMsg + "</p>"
                            + "<a href='/'>← Volver al panel</a></body></html>");
            main.post(() -> cb.onCalendarUrlSubmitted(finalUrl, finalPrivacy));
            return;
        }

        if ("POST".equalsIgnoreCase(method) && "/wallpaper".equals(path)) {
            byte[] img = readExact(in, contentLen);
            if (img.length < 512) {
                writeResponse(client.getOutputStream(), "application/json", "{\"ok\":false}");
                return;
            }
            writeResponse(client.getOutputStream(), "application/json", "{\"ok\":true}");
            main.post(() -> cb.onPhotoUploaded(img));
            return;
        }

        if ("POST".equalsIgnoreCase(method) && "/wallpaper/clear".equals(path)) {
            writeResponse(client.getOutputStream(), "application/json", "{\"ok\":true}");
            main.post(cb::onPhotoCleared);
            return;
        }

        String safeUrl = currentUrl.replace("\"", "&quot;").replace("<", "&lt;");
        String html = "<!doctype html><html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
                + "<title>Tu Televisor · Personalizar</title>"
                + "<style>"
                + "*{box-sizing:border-box}body{font-family:-apple-system,BlinkMacSystemFont,sans-serif;background:#090c12;color:#f8fafc;padding:20px 16px 36px;max-width:460px;margin:auto}"
                + ".top{margin-bottom:18px}.top h1{font-size:21px;margin:0 0 4px;letter-spacing:-.02em}.top p{color:#94a3b8;font-size:13.5px;margin:0}"
                + ".card{background:#121722;border:1px solid #222c3f;border-radius:18px;padding:18px;margin-bottom:14px}"
                + "h2{font-size:16px;margin:0 0 6px}p{color:#94a3b8;font-size:13.5px;line-height:1.45;margin:0 0 12px}"
                + ".preview{width:100%;aspect-ratio:16/9;border-radius:12px;background:#0a0e16;border:1px dashed #2b3850;display:flex;align-items:center;justify-content:center;overflow:hidden;margin-bottom:12px;color:#64748b;font-size:13px}"
                + ".preview img{width:100%;height:100%;object-fit:cover;display:none}"
                + "input[type=url]{width:100%;padding:12px;border-radius:12px;border:1px solid #2a374f;background:#0a0e16;color:#fff;font-size:14px;margin:6px 0 10px}"
                + ".file-btn{display:block;width:100%;text-align:center;padding:12px;border-radius:12px;background:#1b2435;color:#e2e8f0;font-weight:600;font-size:14px;cursor:pointer;margin-bottom:8px}"
                + "input[type=file]{display:none}"
                + "label.chk{display:flex;align-items:center;gap:10px;font-size:13.5px;margin:6px 0 14px;color:#cbd5e1}"
                + "button{width:100%;padding:13px;border-radius:12px;border:0;background:#ffffff;color:#0a0d14;font-weight:700;font-size:14.5px;cursor:pointer}"
                + ".sec{background:#1b2435;color:#e2e8f0;margin-top:8px;font-weight:600}"
                + ".link-btn{display:block;text-align:center;padding:11px;border-radius:12px;background:#162338;color:#8cc2ff;text-decoration:none;font-weight:600;font-size:13.5px;margin-bottom:10px}"
                + "details{background:#0d121c;border:1px solid #1e293b;border-radius:12px;padding:10px 12px;margin-bottom:12px}"
                + "summary{font-size:13px;font-weight:600;color:#cbd5e1;cursor:pointer}"
                + "ol{margin:8px 0 0 18px;padding:0;color:#94a3b8;font-size:12.8px;line-height:1.55}li{margin-bottom:4px}"
                + ".msg{font-size:13px;margin-top:10px;min-height:18px;font-weight:500}"
                + "</style></head><body>"
                + "<div class='top'><h1>Foto para tu televisor</h1><p>Elige una foto de tu galería y se aplica al instante en el TV.</p></div>"

                + "<div class='card'><h2>Foto de fondo</h2>"
                + "<p>Se ajusta automáticamente en alta calidad 1080p para tu pantalla.</p>"
                + "<div class='preview' id='prevBox'><span id='prevTxt'>Vista previa 16:9</span><img id='prevImg' alt=''/></div>"
                + "<label class='file-btn' for='file'>Elegir foto de mi galería</label>"
                + "<input id='file' type='file' accept='image/*' onchange='previewPhoto()' />"
                + "<button type='button' onclick='uploadPhoto()'>Poner esta foto en el TV</button>"
                + (hasPhoto ? "<button type='button' class='sec' onclick='clearPhoto()'>Quitar foto actual</button>" : "")
                + "<div id='msg' class='msg'></div></div>"

                + "<details style='margin-top:14px'><summary>Opción avanzada: calendario externo por enlace</summary>"
                + "<p style='margin-top:8px'>Tu televisor ya lee automáticamente todos los calendarios de tu cuenta de Google. Usa esto solo si tu TV no tiene cuenta de Google.</p>"
                + "<form method='POST' action='/save' onsubmit='return checkCal(event)'>"
                + "<input id='calUrl' type='url' name='url' placeholder='Enlace externo opcional (.ics o JSON)' value=\"" + safeUrl + "\" />"
                + "<label class='chk'><input type='checkbox' name='privacy' value='1'" + (currentPrivacy ? " checked" : "") + "/> Modo discreto (ocultar títulos en el TV)</label>"
                + "<button type='submit'>Guardar enlace</button>"
                + (currentUrl.isEmpty() ? "" : "<button type='button' class='sec' onclick='unlinkCal()'>Quitar enlace</button>")
                + "<div id='calMsg' class='msg'></div></form></details>"

                + "<script>"
                + "function previewPhoto(){const f=document.getElementById('file').files[0];if(!f)return;"
                + "const img=document.getElementById('prevImg');img.src=URL.createObjectURL(f);img.style.display='block';"
                + "document.getElementById('prevTxt').style.display='none';}"
                + "async function uploadPhoto(){"
                + "const f=document.getElementById('file').files[0];const m=document.getElementById('msg');"
                + "if(!f){m.style.color='#f87171';m.textContent='Primero toca \"Elegir foto de mi galería\".';return;}"
                + "m.style.color='#94a3b8';m.textContent='Preparando foto para el TV...';"
                + "const img=new Image();img.src=URL.createObjectURL(f);await img.decode();"
                + "const c=document.createElement('canvas');c.width=1920;c.height=1080;const ctx=c.getContext('2d');"
                + "const s=Math.max(1920/img.width,1080/img.height);const w=img.width*s,h=img.height*s;"
                + "ctx.drawImage(img,(1920-w)/2,(1080-h)/2,w,h);"
                + "const blob=await new Promise(r=>c.toBlob(r,'image/jpeg',0.85));"
                + "const res=await fetch('/wallpaper',{method:'POST',body:blob});"
                + "if(res.ok){m.style.color='#6fdc8c';m.textContent='¡Listo! Mira tu televisor.';}"
                + "else{m.style.color='#f87171';m.textContent='No se pudo enviar la foto. Intenta de nuevo.';}}"
                + "async function clearPhoto(){await fetch('/wallpaper/clear',{method:'POST'});"
                + "document.getElementById('msg').style.color='#6fdc8c';document.getElementById('msg').textContent='Foto quitada del televisor.';}"
                + "function checkCal(e){const u=document.getElementById('calUrl').value.trim();const m=document.getElementById('calMsg');"
                + "if(u && u.includes('calendar.google.com/calendar/u/') && !u.includes('.ics')){e.preventDefault();"
                + "m.style.color='#fbbf24';m.textContent='Ese es el enlace de la página. Baja en Ajustes de tu calendario y copia la \"Dirección secreta en formato iCal\" (termina en .ics).';return false;}return true;}"
                + "function unlinkCal(){document.getElementById('calUrl').value='';document.querySelector('form').submit();}"
                + "</script></body></html>";
        writeResponse(client.getOutputStream(), "text/html; charset=UTF-8", html);
    }

    private static String readHeaders(InputStream in) throws IOException {
        ByteArrayOutputStream buf = new ByteArrayOutputStream(1024);
        int state = 0;
        int b;
        while (buf.size() < 16384 && (b = in.read()) != -1) {
            buf.write(b);
            if ((state == 0 && b == '\r') || (state == 2 && b == '\r')) state++;
            else if ((state == 1 && b == '\n') || (state == 3 && b == '\n')) {
                state++;
                if (state == 4) break;
            } else {
                state = (b == '\r') ? 1 : 0;
            }
        }
        return new String(buf.toByteArray(), StandardCharsets.ISO_8859_1);
    }

    private static byte[] readExact(InputStream in, int length) throws IOException {
        if (length <= 0) return new byte[0];
        byte[] out = new byte[length];
        int off = 0;
        while (off < length) {
            int r = in.read(out, off, length - off);
            if (r < 0) break;
            off += r;
        }
        if (off == length) return out;
        byte[] trimmed = new byte[off];
        System.arraycopy(out, 0, trimmed, 0, off);
        return trimmed;
    }

    private static void writeResponse(OutputStream out, String contentType, String body) throws IOException {
        byte[] bytes = body.getBytes(StandardCharsets.UTF_8);
        String headers = "HTTP/1.1 200 OK\r\nContent-Type: " + contentType + "\r\nContent-Length: "
                + bytes.length + "\r\nConnection: close\r\n\r\n";
        out.write(headers.getBytes(StandardCharsets.US_ASCII));
        out.write(bytes);
        out.flush();
    }

    static String localIpv4() {
        try {
            Enumeration<NetworkInterface> ifaces = NetworkInterface.getNetworkInterfaces();
            while (ifaces != null && ifaces.hasMoreElements()) {
                NetworkInterface nif = ifaces.nextElement();
                if (!nif.isUp() || nif.isLoopback()) continue;
                Enumeration<InetAddress> addrs = nif.getInetAddresses();
                while (addrs.hasMoreElements()) {
                    InetAddress addr = addrs.nextElement();
                    if (addr instanceof Inet4Address && !addr.isLoopbackAddress() && addr.isSiteLocalAddress()) {
                        return addr.getHostAddress();
                    }
                }
            }
        } catch (Exception ignored) {
        }
        return null;
    }
}
