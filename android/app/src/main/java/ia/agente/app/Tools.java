package ia.agente.app;

import java.io.IOException;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.InetAddress;
import java.net.URL;
import java.net.URLDecoder;
import java.net.URLEncoder;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** Herramientas del asistente: búsqueda web y lectura de páginas públicas (con protección contra redes internas). */
final class Tools {
    private Tools() {}

    private static final String UA = "agente-ia-android/0.1 (+https://github.com/unjovenperdido/agente-ia-educativo)";
    private static final Pattern RESULT = Pattern.compile(
            "class=\"result__a\"[^>]*href=\"([^\"]+)\"[^>]*>(.*?)</a>", Pattern.DOTALL);

    /** Lanza excepción si la URL no es http(s) hacia una IP pública. */
    static void checkPublic(URL u) throws IOException {
        String p = u.getProtocol();
        if (!"http".equals(p) && !"https".equals(p)) throw new IOException("solo http/https");
        for (InetAddress a : InetAddress.getAllByName(u.getHost())) {
            byte[] b = a.getAddress();
            boolean ula = b.length == 16 && (b[0] & 0xfe) == 0xfc;   // IPv6 privada fc00::/7
            if (a.isAnyLocalAddress() || a.isLoopbackAddress() || a.isLinkLocalAddress()
                    || a.isSiteLocalAddress() || a.isMulticastAddress() || ula) {
                throw new IOException("dirección no pública bloqueada");
            }
        }
    }

    static String get(String url, String postBody) throws Exception {
        URL u = new URL(url);
        for (int salto = 0; salto < 4; salto++) {
            checkPublic(u);
            HttpURLConnection c = (HttpURLConnection) u.openConnection();
            c.setInstanceFollowRedirects(false);   // se siguen a mano para revisar cada destino
            c.setConnectTimeout(15000);
            c.setReadTimeout(20000);
            c.setRequestProperty("User-Agent", UA);
            if (postBody != null && salto == 0) {
                c.setRequestMethod("POST");
                c.setDoOutput(true);
                c.setRequestProperty("Content-Type", "application/x-www-form-urlencoded");
                try (OutputStream os = c.getOutputStream()) {
                    os.write(postBody.getBytes("UTF-8"));
                }
            }
            int code = c.getResponseCode();
            if (code >= 300 && code < 400 && c.getHeaderField("Location") != null) {
                u = new URL(u, c.getHeaderField("Location"));
                continue;
            }
            if (code >= 400) throw new IOException("HTTP " + code);
            return Llm.read(c.getInputStream(), 300_000);
        }
        throw new IOException("demasiadas redirecciones");
    }

    static String htmlToText(String h) {
        h = h.replaceAll("(?is)<(script|style|noscript|svg|head)\\b.*?</\\1>", " ");
        h = h.replaceAll("(?s)<[^>]+>", " ");
        h = h.replace("&nbsp;", " ").replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
                .replace("&quot;", "\"").replace("&#x27;", "'");
        return h.replaceAll("\\s+", " ").trim();
    }

    static String buscarWeb(String query) {
        StringBuilder sb = new StringBuilder();
        try {
            String page = get("https://html.duckduckgo.com/html/",
                    "q=" + URLEncoder.encode(query.length() > 200 ? query.substring(0, 200) : query, "UTF-8"));
            Matcher m = RESULT.matcher(page);
            int n = 0;
            while (m.find() && n < 6) {
                String href = m.group(1).replace("&amp;", "&");
                Matcher d = Pattern.compile("uddg=([^&]+)").matcher(href);
                if (d.find()) href = URLDecoder.decode(d.group(1), "UTF-8");
                sb.append("- ").append(htmlToText(m.group(2))).append(" — ").append(href).append('\n');
                n++;
            }
        } catch (Exception e) {
            sb.append("(la búsqueda falló: ").append(e.getClass().getSimpleName()).append(")");
        }
        return sb.length() == 0 ? "sin resultados" : sb.toString();
    }

    static String leerUrl(String url) throws Exception {
        String t = htmlToText(get(url, null));
        return t.length() > 3000 ? t.substring(0, 3000) : t;
    }
}
