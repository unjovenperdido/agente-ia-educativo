package ia.agente.app;

import org.json.JSONArray;
import org.json.JSONObject;
import org.json.JSONTokener;

/** Bucle de herramientas: el modelo responde con JSON {"herramienta":...,"args":{...}} o {"respuesta":"..."}. */
final class Agent {
    interface Progress { void paso(String texto); }

    private static final int MAX_PASOS = 6;
    private static final String SISTEMA =
            "Eres un asistente útil que responde en el idioma del usuario. Responde SIEMPRE con UN solo objeto JSON, sin texto extra.\n"
            + "Para usar una herramienta: {\"herramienta\":\"nombre\",\"args\":{...}}\n"
            + "Para terminar: {\"respuesta\":\"tu respuesta final\"}\n"
            + "Herramientas:\n"
            + "- buscar_web: args {\"query\":\"texto\"} — datos actuales; cita las URLs.\n"
            + "- leer_url: args {\"url\":\"https://...\"} — texto de una página pública.\n"
            + "No inventes resultados de herramientas. Si el usuario adjunta una imagen, descríbela y úsala en tu respuesta. "
            + "Termina en pocos pasos.";

    private final String url, key, model;

    Agent(String url, String key, String model) {
        this.url = url;
        this.key = key;
        this.model = model;
    }

    /** historial: turnos anteriores (user/assistant en texto). imagenDataUrl puede ser null. */
    String resolver(JSONArray historial, String texto, String imagenDataUrl, Progress p) throws Exception {
        JSONArray msgs = new JSONArray();
        msgs.put(new JSONObject().put("role", "system").put("content", SISTEMA));
        for (int i = 0; i < historial.length(); i++) msgs.put(historial.getJSONObject(i));
        if (imagenDataUrl != null) {
            JSONArray partes = new JSONArray()
                    .put(new JSONObject().put("type", "text").put("text", texto))
                    .put(new JSONObject().put("type", "image_url")
                            .put("image_url", new JSONObject().put("url", imagenDataUrl)));
            msgs.put(new JSONObject().put("role", "user").put("content", partes));
        } else {
            msgs.put(new JSONObject().put("role", "user").put("content", texto));
        }
        for (int paso = 1; paso <= MAX_PASOS; paso++) {
            String out = Llm.chat(url, key, model, msgs);
            msgs.put(new JSONObject().put("role", "assistant").put("content", out));
            JSONObject a = parse(out);
            if (a == null) {
                msgs.put(new JSONObject().put("role", "user")
                        .put("content", "Formato inválido. Responde solo con JSON."));
                continue;
            }
            if (a.has("respuesta")) return a.optString("respuesta");
            String h = a.optString("herramienta");
            JSONObject args = a.optJSONObject("args");
            if (args == null) args = new JSONObject();
            String obs;
            try {
                if ("buscar_web".equals(h)) {
                    p.paso("Buscando: " + args.optString("query"));
                    obs = Tools.buscarWeb(args.optString("query"));
                } else if ("leer_url".equals(h)) {
                    p.paso("Leyendo: " + args.optString("url"));
                    obs = Tools.leerUrl(args.optString("url"));
                } else {
                    obs = "Herramienta desconocida. Disponibles: buscar_web, leer_url";
                }
            } catch (Exception e) {
                obs = "ERROR " + e.getClass().getSimpleName() + ": " + e.getMessage();
            }
            msgs.put(new JSONObject().put("role", "user")
                    .put("content", "Resultado de " + h + ":\n" + (obs.length() > 3000 ? obs.substring(0, 3000) : obs)));
        }
        return "Llegué al límite de pasos sin terminar. Prueba con una pregunta más concreta.";
    }

    /** Primer objeto JSON del texto (tolera ```json y texto alrededor). */
    static JSONObject parse(String t) {
        int i = t.indexOf('{');
        if (i < 0) return null;
        try {
            Object o = new JSONTokener(t.substring(i)).nextValue();
            return o instanceof JSONObject ? (JSONObject) o : null;
        } catch (Exception e) {
            return null;
        }
    }
}
