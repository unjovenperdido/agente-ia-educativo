package ia.agente.app;

import android.content.Context;
import android.content.SharedPreferences;
import android.security.keystore.KeyGenParameterSpec;
import android.security.keystore.KeyProperties;
import android.util.Base64;

import java.nio.ByteBuffer;
import java.security.KeyStore;

import javax.crypto.Cipher;
import javax.crypto.KeyGenerator;
import javax.crypto.SecretKey;
import javax.crypto.spec.GCMParameterSpec;

/** Ajustes locales. La clave de API se cifra con AES-GCM usando una clave del Android Keystore
 *  (no sale del chip de seguridad del teléfono y no se incluye en copias de seguridad). */
final class SecureStore {
    private static final String ALIAS = "agente_ia_clave";
    private final SharedPreferences prefs;

    SecureStore(Context ctx) {
        prefs = ctx.getSharedPreferences("ajustes", Context.MODE_PRIVATE);
    }

    String get(String k) {
        return prefs.getString(k, "");
    }

    void put(String k, String v) {
        prefs.edit().putString(k, v).apply();
    }

    boolean hasKey() {
        return !prefs.getString("clave", "").isEmpty();
    }

    void clearKey() {
        prefs.edit().remove("clave").apply();
    }

    private static SecretKey secretKey() throws Exception {
        KeyStore ks = KeyStore.getInstance("AndroidKeyStore");
        ks.load(null);
        if (!ks.containsAlias(ALIAS)) {
            KeyGenerator g = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, "AndroidKeyStore");
            g.init(new KeyGenParameterSpec.Builder(ALIAS, KeyProperties.PURPOSE_ENCRYPT | KeyProperties.PURPOSE_DECRYPT)
                    .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
                    .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
                    .setKeySize(256)
                    .build());
            return g.generateKey();
        }
        return (SecretKey) ks.getKey(ALIAS, null);
    }

    void putApiKey(String plain) throws Exception {
        Cipher c = Cipher.getInstance("AES/GCM/NoPadding");
        c.init(Cipher.ENCRYPT_MODE, secretKey());
        byte[] iv = c.getIV();
        byte[] ct = c.doFinal(plain.getBytes("UTF-8"));
        ByteBuffer b = ByteBuffer.allocate(1 + iv.length + ct.length);
        b.put((byte) iv.length).put(iv).put(ct);
        prefs.edit().putString("clave", Base64.encodeToString(b.array(), Base64.NO_WRAP)).apply();
    }

    String getApiKey() {
        try {
            String s = prefs.getString("clave", "");
            if (s.isEmpty()) return "";
            ByteBuffer b = ByteBuffer.wrap(Base64.decode(s, Base64.NO_WRAP));
            byte[] iv = new byte[b.get()];
            b.get(iv);
            byte[] ct = new byte[b.remaining()];
            b.get(ct);
            Cipher c = Cipher.getInstance("AES/GCM/NoPadding");
            c.init(Cipher.DECRYPT_MODE, secretKey(), new GCMParameterSpec(128, iv));
            return new String(c.doFinal(ct), "UTF-8");
        } catch (Exception e) {
            return "";   // clave ilegible (p. ej. tras restaurar el teléfono): se pedirá de nuevo
        }
    }
}
