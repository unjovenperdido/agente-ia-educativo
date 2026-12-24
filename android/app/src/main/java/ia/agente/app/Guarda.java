package ia.agente.app;

import java.util.ArrayDeque;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Map;
import java.util.Set;

/** Guarda contra bucles (idea de OpenJarvis agents/loop_guard.py): llamadas idénticas, presupuesto por herramienta y
 *  ping-pong; avisa la primera vez y bloquea si el modelo insiste. Clase pura (sin Android) para poder probarla. */
final class Guarda {
    static final class Veredicto {
        final boolean bloqueado, aviso;
        final String motivo;

        Veredicto(boolean bloqueado, boolean aviso, String motivo) {
            this.bloqueado = bloqueado;
            this.aviso = aviso;
            this.motivo = motivo;
        }
    }

    private final int maxIdenticas, ventana, presupuesto;
    private final Map<String, Integer> hashes = new HashMap<>(), porHerramienta = new HashMap<>();
    private final ArrayDeque<String> secuencia = new ArrayDeque<>();
    private final Set<String> avisados = new HashSet<>();

    Guarda(int maxIdenticas, int ventana, int presupuesto) {
        this.maxIdenticas = maxIdenticas;
        this.ventana = ventana;
        this.presupuesto = presupuesto;
    }

    Guarda() {
        this(3, 6, 6);
    }

    private boolean pingPong() {
        String[] s = secuencia.toArray(new String[0]);
        if (s.length < ventana) return false;
        int ini = s.length - ventana;
        for (int ciclo = 2; ciclo <= 3; ciclo++) {
            boolean ok = true;
            for (int i = 0; i < ventana; i++) if (!s[ini + i].equals(s[ini + (i % ciclo)])) ok = false;
            Set<String> distintos = new HashSet<>();
            for (int i = 0; i < ciclo; i++) distintos.add(s[ini + i]);
            if (ok && distintos.size() == ciclo) return true;
        }
        return false;
    }

    Veredicto comprobar(String nombre, String args) {
        String h = nombre + ":" + args;
        int n = hashes.merge(h, 1, Integer::sum);
        int t = porHerramienta.merge(nombre, 1, Integer::sum);
        secuencia.addLast(nombre);
        while (secuencia.size() > ventana * 2) secuencia.removeFirst();
        String motivo = "", clave = "";
        if (n > maxIdenticas) {
            motivo = "llamada idéntica a '" + nombre + "' repetida " + n + " veces";
            clave = "id:" + h;
        } else if (t > presupuesto) {
            motivo = "'" + nombre + "' superó su presupuesto (" + presupuesto + " usos)";
            clave = "pres:" + nombre;
        } else if (pingPong()) {
            motivo = "patrón repetitivo de herramientas (ping-pong)";
            clave = "pingpong";
        }
        if (motivo.isEmpty()) return new Veredicto(false, false, "");
        if (avisados.add(clave)) return new Veredicto(false, true, motivo);   // primera vez: solo avisa
        return new Veredicto(true, false, motivo);
    }
}
