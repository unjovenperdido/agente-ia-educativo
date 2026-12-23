package ia.agente.app;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.Intent;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.Color;
import android.graphics.drawable.GradientDrawable;
import android.net.Uri;
import android.os.Bundle;
import android.util.Base64;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.Button;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import android.widget.Toast;
import android.text.InputType;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

/** Interfaz mínima, sin librerías externas: chat + imagen adjunta + ajustes. */
public class MainActivity extends Activity {
    private static final int PICK_IMAGE = 11;

    private SecureStore store;
    private LinearLayout chat;
    private ScrollView scroll;
    private EditText input;
    private Button enviar;
    private TextView estado;
    private final JSONArray historial = new JSONArray();
    private final ExecutorService hilo = Executors.newSingleThreadExecutor();
    private String imagen;   // data URL de la imagen adjunta (solo para el siguiente mensaje)
    private boolean ocupado;

    @Override
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        store = new SecureStore(this);
        construirUi();
        if (store.get("url").isEmpty()) {
            burbuja("Bienvenido. Abre Ajustes y escribe la URL de tu API (https://...), el modelo y tu clave. "
                    + "Todo se queda en este teléfono; la clave se guarda cifrada.", false);
            ajustes();
        } else {
            burbuja("Listo. Pregúntame algo, o adjunta una imagen con 📷.", false);
        }
    }

    private int dp(int v) {
        return Math.round(v * getResources().getDisplayMetrics().density);
    }

    private void construirUi() {
        LinearLayout raiz = new LinearLayout(this);
        raiz.setOrientation(LinearLayout.VERTICAL);
        raiz.setBackgroundColor(Color.WHITE);
        raiz.setPadding(dp(12), dp(36), dp(12), dp(8));

        LinearLayout barra = new LinearLayout(this);
        barra.setGravity(Gravity.CENTER_VERTICAL);
        TextView titulo = new TextView(this);
        titulo.setText("Agente IA");
        titulo.setTextSize(20);
        titulo.setTextColor(Color.parseColor("#1D2330"));
        barra.addView(titulo, new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1));
        Button nueva = new Button(this);
        nueva.setText("Nueva");
        nueva.setOnClickListener(v -> nuevaConversacion());
        Button aj = new Button(this);
        aj.setText("Ajustes");
        aj.setOnClickListener(v -> ajustes());
        barra.addView(nueva);
        barra.addView(aj);
        raiz.addView(barra);

        scroll = new ScrollView(this);
        chat = new LinearLayout(this);
        chat.setOrientation(LinearLayout.VERTICAL);
        scroll.addView(chat);
        raiz.addView(scroll, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1));

        estado = new TextView(this);
        estado.setTextColor(Color.parseColor("#5B6475"));
        raiz.addView(estado);

        LinearLayout fila = new LinearLayout(this);
        fila.setGravity(Gravity.CENTER_VERTICAL);
        Button foto = new Button(this);
        foto.setText("📷");
        foto.setOnClickListener(v -> elegirImagen());
        input = new EditText(this);
        input.setHint("Escribe aquí");
        input.setInputType(InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_FLAG_MULTI_LINE
                | InputType.TYPE_TEXT_FLAG_CAP_SENTENCES);
        input.setMaxLines(4);
        enviar = new Button(this);
        enviar.setText("Enviar");
        enviar.setOnClickListener(v -> enviar());
        fila.addView(foto);
        fila.addView(input, new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1));
        fila.addView(enviar);
        raiz.addView(fila);
        setContentView(raiz);
    }

    private TextView burbuja(String texto, boolean mio) {
        TextView t = new TextView(this);
        t.setText(texto);
        t.setTextSize(16);
        t.setTextIsSelectable(true);
        t.setTextColor(mio ? Color.WHITE : Color.parseColor("#1D2330"));
        t.setPadding(dp(12), dp(8), dp(12), dp(8));
        GradientDrawable g = new GradientDrawable();
        g.setCornerRadius(dp(12));
        g.setColor(Color.parseColor(mio ? "#2F5BD8" : "#F0F2F7"));
        t.setBackground(g);
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.WRAP_CONTENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        lp.setMargins(mio ? dp(48) : 0, dp(4), mio ? 0 : dp(48), dp(4));
        lp.gravity = mio ? Gravity.END : Gravity.START;
        chat.addView(t, lp);
        scroll.post(() -> scroll.fullScroll(View.FOCUS_DOWN));
        return t;
    }

    private void nuevaConversacion() {
        if (ocupado) return;
        while (historial.length() > 0) historial.remove(0);
        chat.removeAllViews();
        imagen = null;
        burbuja("Conversación nueva. No se guardó nada de la anterior.", false);
    }

    private void enviar() {
        String texto = input.getText().toString().trim();
        if (texto.isEmpty() || ocupado) return;
        String url = store.get("url"), modelo = store.get("modelo");
        if (url.isEmpty() || modelo.isEmpty()) {
            ajustes();
            return;
        }
        final String img = imagen;
        imagen = null;
        input.setText("");
        burbuja(img != null ? "📷 " + texto : texto, true);
        ocupado = true;
        enviar.setEnabled(false);
        estado.setText("Pensando…");
        final String clave = store.getApiKey();
        hilo.execute(() -> {
            String respuesta;
            try {
                Agent a = new Agent(url, clave, modelo);
                respuesta = a.resolver(historial, texto, img, p -> runOnUiThread(() -> estado.setText(p)));
                historial.put(new JSONObject().put("role", "user").put("content", texto));
                historial.put(new JSONObject().put("role", "assistant").put("content", respuesta));
                while (historial.length() > 12) historial.remove(0);   // memoria corta
            } catch (Exception e) {
                respuesta = "Error: " + e.getClass().getSimpleName() + " — " + e.getMessage();
            }
            final String r = respuesta;
            runOnUiThread(() -> {
                burbuja(r, false);
                estado.setText("");
                enviar.setEnabled(true);
                ocupado = false;
            });
        });
    }

    private void elegirImagen() {
        Intent i = new Intent(Intent.ACTION_GET_CONTENT);
        i.setType("image/*");
        i.addCategory(Intent.CATEGORY_OPENABLE);
        startActivityForResult(i, PICK_IMAGE);
    }

    @Override
    protected void onActivityResult(int req, int res, Intent data) {
        super.onActivityResult(req, res, data);
        if (req != PICK_IMAGE || res != RESULT_OK || data == null || data.getData() == null) return;
        try {
            imagen = reducir(data.getData());
            Toast.makeText(this, "Imagen adjunta al próximo mensaje", Toast.LENGTH_SHORT).show();
        } catch (Exception e) {
            Toast.makeText(this, "No pude leer la imagen", Toast.LENGTH_SHORT).show();
        }
    }

    /** Lee la imagen elegida, la reduce a ≤ 1024 px y la devuelve como data URL JPEG. No se guarda en disco. */
    private String reducir(Uri uri) throws Exception {
        BitmapFactory.Options o = new BitmapFactory.Options();
        o.inJustDecodeBounds = true;
        try (InputStream in = getContentResolver().openInputStream(uri)) {
            BitmapFactory.decodeStream(in, null, o);
        }
        int lado = Math.max(o.outWidth, o.outHeight), muestra = 1;
        while (lado / muestra > 2048) muestra *= 2;
        BitmapFactory.Options d = new BitmapFactory.Options();
        d.inSampleSize = muestra;
        Bitmap bm;
        try (InputStream in = getContentResolver().openInputStream(uri)) {
            bm = BitmapFactory.decodeStream(in, null, d);
        }
        if (bm == null) throw new Exception("imagen ilegible");
        float f = 1024f / Math.max(bm.getWidth(), bm.getHeight());
        if (f < 1f) bm = Bitmap.createScaledBitmap(bm, Math.round(bm.getWidth() * f), Math.round(bm.getHeight() * f), true);
        ByteArrayOutputStream bo = new ByteArrayOutputStream();
        bm.compress(Bitmap.CompressFormat.JPEG, 80, bo);
        return "data:image/jpeg;base64," + Base64.encodeToString(bo.toByteArray(), Base64.NO_WRAP);
    }

    private void ajustes() {
        LinearLayout l = new LinearLayout(this);
        l.setOrientation(LinearLayout.VERTICAL);
        l.setPadding(dp(20), dp(8), dp(20), 0);
        EditText url = campo(l, "URL de la API (https://api.x.ai/v1)", store.get("url"), false);
        EditText mod = campo(l, "Modelo", store.get("modelo"), false);
        EditText key = campo(l, store.hasKey() ? "Clave (guardada; vacío = no cambiar)" : "Clave de API", "", true);
        new AlertDialog.Builder(this)
                .setTitle("Ajustes del modelo")
                .setView(l)
                .setPositiveButton("Guardar", (d, w) -> {
                    String u = url.getText().toString().trim();
                    if (!u.isEmpty() && !u.startsWith("https://")) {
                        Toast.makeText(this, "La URL debe empezar por https://", Toast.LENGTH_LONG).show();
                        return;
                    }
                    store.put("url", u);
                    store.put("modelo", mod.getText().toString().trim());
                    String k = key.getText().toString().trim();
                    if (!k.isEmpty()) {
                        try {
                            store.putApiKey(k);
                        } catch (Exception e) {
                            Toast.makeText(this, "No pude cifrar la clave", Toast.LENGTH_LONG).show();
                        }
                    }
                })
                .setNeutralButton("Borrar clave", (d, w) -> store.clearKey())
                .setNegativeButton("Cancelar", null)
                .show();
    }

    private EditText campo(LinearLayout padre, String pista, String valor, boolean secreto) {
        EditText e = new EditText(this);
        e.setHint(pista);
        e.setText(valor);
        e.setSingleLine(true);
        e.setInputType(secreto ? InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_VARIATION_PASSWORD
                : InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_VARIATION_URI);
        padre.addView(e);
        return e;
    }
}
