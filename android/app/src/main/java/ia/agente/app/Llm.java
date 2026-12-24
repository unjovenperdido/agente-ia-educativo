package ia.agente.app;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;

/** Cliente mínimo de la API compatible con OpenAI (Grok/xAI, Groq, OpenRouter, Gemini compat...). Solo HTTPS. */
final class Llm {
    private Llm() {}

    static String chat(String baseUrl, String apiKey, String model, JSONArray messages, int maxTokens) throws Exception {
        URL u = new URL(baseUrl.replaceAll("/+$", "") + "/chat/completions");
        if (!"https".equals(u.getProtocol())) throw new IOException("La URL del modelo debe ser https://");
        HttpURLConnection c = (HttpURLConnection) u.openConnection();
        c.setInstanceFollowRedirects(false);      // no reenviar la clave a otro sitio por una redirección
        c.setRequestMethod("POST");
        c.setConnectTimeout(15000);
        c.setReadTimeout(120000);
        c.setDoOutput(true);
        c.setRequestProperty("Content-Type", "application/json");
        if (!apiKey.isEmpty()) c.setRequestProperty("Authorization", "Bearer " + apiKey);
        JSONObject body = new JSONObject()
                .put("model", model)
                .put("messages", messages)
                .put("temperature", 0.2)
                .put("max_tokens", maxTokens);
        try (OutputStream os = c.getOutputStream()) {
            os.write(body.toString().getBytes("UTF-8"));
        }
        int code = c.getResponseCode();
        InputStream in = code < 400 ? c.getInputStream() : c.getErrorStream();
        String resp = read(in, 2_000_000);
        if (code >= 400) {
            throw new IOException("HTTP " + code + ": " + (resp.length() > 300 ? resp.substring(0, 300) : resp));
        }
        return new JSONObject(resp).getJSONArray("choices").getJSONObject(0)
                .getJSONObject("message").getString("content");
    }

    static String read(InputStream in, int max) throws IOException {
        if (in == null) return "";
        ByteArrayOutputStream out = new ByteArrayOutputStream();
        byte[] buf = new byte[8192];
        int n;
        while ((n = in.read(buf)) > 0 && out.size() < max) out.write(buf, 0, n);
        in.close();
        return out.toString("UTF-8");
    }
}
