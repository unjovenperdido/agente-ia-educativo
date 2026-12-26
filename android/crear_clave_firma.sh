#!/usr/bin/env bash
# Crea (UNA vez) la clave con la que se firma la app Android, para que las versiones nuevas se instalen
# encima de las anteriores sin desinstalar. Ejecútalo en TU computadora; nada sale de ella.
#   bash android/crear_clave_firma.sh
set -euo pipefail
command -v keytool >/dev/null || { echo "Falta keytool: sudo apt install default-jre-headless"; exit 1; }
destino="${1:-$HOME/agente-ia-clave-firma.jks}"
[ -e "$destino" ] && { echo "Ya existe $destino; no lo sobrescribo."; exit 1; }
clave="$(python3 -c 'import secrets;print(secrets.token_urlsafe(24))')"
alias_="agente-ia"
umask 077
keytool -genkeypair -keystore "$destino" -alias "$alias_" -keyalg RSA -keysize 4096 -validity 10000 \
  -storepass "$clave" -keypass "$clave" -dname "CN=Agente IA, O=personal" >/dev/null 2>&1
echo
echo "Clave creada en: $destino   (guarda una COPIA fuera de esta computadora; si la pierdes, no podrás actualizar la app)"
echo
echo "En GitHub: Settings → Secrets and variables → Actions → New repository secret. Crea estos 3:"
echo "  ANDROID_KEY_ALIAS     = $alias_"
echo "  ANDROID_KEYSTORE_PASS = $clave"
echo "  ANDROID_KEYSTORE_B64  = (el contenido de la línea siguiente)"
echo
base64 -w0 "$destino"; echo
echo
echo "No compartas esta salida con nadie (tampoco conmigo) y no la pegues en el repositorio."
