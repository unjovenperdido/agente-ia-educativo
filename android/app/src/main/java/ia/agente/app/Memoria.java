package ia.agente.app;

import android.content.Context;
import android.content.SharedPreferences;

import org.json.JSONArray;

import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Set;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** Memoria de hechos del usuario, solo en el teléfono (no entra en copias de seguridad). El usuario puede verla y borrarla. */
final class Memoria {
    private static final int MAX = 200;
    private static final Pattern PALABRA = Pattern.compile("\\p{L}{4,}");
    private final SharedPreferences prefs;

    Memoria(Context ctx) {
        prefs = ctx.getSharedPreferences("memoria", Context.MODE_PRIVATE);
    }

    synchronized List<String> todos() {
        List<String> r = new ArrayList<>();
        try {
            JSONArray a = new JSONArray(prefs.getString("hechos", "[]"));
            for (int i = 0; i < a.length(); i++) r.add(a.getString(i));
        } catch (Exception e) {
            // memoria corrupta: se empieza de cero
        }
        return r;
    }

    private void guardar(List<String> l) {
        while (l.size() > MAX) l.remove(0);
        prefs.edit().putString("hechos", new JSONArray(l).toString()).apply();
    }

    /** Añade hechos nuevos (sin duplicados). Devuelve cuántos eran nuevos. */
    synchronized int agregar(List<String> nuevos) {
        List<String> l = todos();
        Set<String> bajos = new HashSet<>();
        for (String s : l) bajos.add(s.toLowerCase());
        int n = 0;
        for (String h : nuevos) {
            if (bajos.add(h.toLowerCase())) {
                l.add(h);
                n++;
            }
        }
        if (n > 0) guardar(l);
        return n;
    }

    synchronized void borrar(int i) {
        List<String> l = todos();
        if (i >= 0 && i < l.size()) {
            l.remove(i);
            guardar(l);
        }
    }

    synchronized void borrarTodo() {
        prefs.edit().remove("hechos").apply();
    }

    private static Set<String> palabras(String t) {
        Set<String> s = new HashSet<>();
        Matcher m = PALABRA.matcher(t.toLowerCase());
        while (m.find()) s.add(m.group());
        return s;
    }

    /** Los hechos más relacionados con la consulta; si ninguno lo está, los 3 más recientes. */
    synchronized List<String> relevantes(String consulta, int k) {
        List<String> todos = todos();
        Set<String> q = palabras(consulta);
        List<String> out = new ArrayList<>();
        List<int[]> puntos = new ArrayList<>();
        for (int i = 0; i < todos.size(); i++) {
            Set<String> p = palabras(todos.get(i));
            p.retainAll(q);
            if (!p.isEmpty()) puntos.add(new int[]{p.size(), i});
        }
        puntos.sort((a, b) -> b[0] - a[0]);
        for (int j = 0; j < puntos.size() && out.size() < k; j++) out.add(todos.get(puntos.get(j)[1]));
        if (out.isEmpty()) {
            for (int i = Math.max(0, todos.size() - 3); i < todos.size(); i++) out.add(todos.get(i));
        }
        return out;
    }
}
