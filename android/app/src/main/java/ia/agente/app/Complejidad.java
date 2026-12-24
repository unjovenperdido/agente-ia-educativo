package ia.agente.app;

import java.util.regex.Pattern;

/** ¿Cuánto hay que pensar? (idea de OpenJarvis learning/routing/complexity.py). Devuelve pasos y tokens máximos. Clase pura. */
final class Complejidad {
    final double puntuacion;
    final String nivel;
    final int pasos, tokens;

    private Complejidad(double puntuacion, String nivel, int pasos, int tokens) {
        this.puntuacion = puntuacion;
        this.nivel = nivel;
        this.pasos = pasos;
        this.tokens = tokens;
    }

    private static final Pattern[] SENALES = {
            Pattern.compile("(?i)```|\\bdef\\s|\\bclass\\s|\\bimport\\s|\\bfunction\\b|\\bscript\\b|\\bcódigo\\b|\\bcode\\b"),
            Pattern.compile("(?i)\\bcalcul|\\bresuelv|\\becuaci|\\bprobabilidad|\\bsolve\\b|\\bcompute\\b"),
            Pattern.compile("(?i)\\bexplica|\\banaliz|\\bcompara|\\bpor qu[eé]\\b|\\bpaso a paso|\\bventajas\\b|\\bevalúa|\\bwhy\\b|\\bcompare\\b"),
            Pattern.compile("(?im)\\bluego\\b|\\bdespués\\b|\\bademás\\b|\\bprimero\\b|\\bthen\\b|\\bfirst\\b|^\\s*\\d+[.)]\\s"),
            Pattern.compile("(?i)\\binvestiga|\\bbusca|\\bfuentes\\b|\\bresearch\\b|\\bsearch\\b"),
    };
    private static final double[] PESOS = {0.2, 0.2, 0.2, 0.2, 0.1};

    static Complejidad de(String q) {
        int n = q.length();
        double s = n < 20 ? 0.0 : n < 80 ? 0.1 : n < 250 ? 0.2 : 0.3;
        for (int i = 0; i < q.length(); i++) if (q.charAt(i) == '?') s += 0.05;
        for (int i = 0; i < SENALES.length; i++) if (SENALES[i].matcher(q).find()) s += PESOS[i];
        s = Math.min(1.0, s);
        if (s < 0.15) return new Complejidad(s, "trivial", 3, 600);
        if (s < 0.35) return new Complejidad(s, "simple", 5, 900);
        if (s < 0.6) return new Complejidad(s, "moderada", 8, 1400);
        return new Complejidad(s, "compleja", 12, 2200);
    }
}
