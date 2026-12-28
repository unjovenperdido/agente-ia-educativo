#!/usr/bin/env bash
# Instala el agente como servicio aislado en una computadora dedicada (Linux con systemd: Debian, Ubuntu, Mint…).
#   sudo bash packaging/instalar_servidor.sh [agente-ia_X.Y.Z_all.deb]
#   SIMULAR=1 bash packaging/instalar_servidor.sh        # solo muestra lo que haría
set -euo pipefail
hacer() { if [ "${SIMULAR:-0}" = 1 ]; then echo "[simulación] $*"; else eval "$@"; fi; }
[ "${SIMULAR:-0}" = 1 ] || [ "$(id -u)" = 0 ] || { echo "Ejecuta con sudo."; exit 1; }
aqui="$(cd "$(dirname "$0")" && pwd)"
deb="${1:-}"
command -v systemctl >/dev/null || { echo "Hace falta systemd."; exit 1; }
if [ -n "$deb" ]; then hacer "apt-get install -y '$deb'"; fi
command -v agente-ia >/dev/null || [ "${SIMULAR:-0}" = 1 ] || { echo "Instala primero el .deb (pásalo como argumento)."; exit 1; }
hacer "apt-get install -y bubblewrap || true"
id agente-ia >/dev/null 2>&1 || hacer "useradd --system --home-dir /var/lib/agente-ia --create-home --shell /usr/sbin/nologin agente-ia"
hacer "install -d -o agente-ia -g agente-ia -m 0700 /var/lib/agente-ia"
# Argumentos según el aislamiento disponible para el código ajeno
# El agente comprueba por sí mismo el aislamiento (Landlock o bubblewrap) y, si no hay, analiza sin ejecutar nada.
args="--execute-untrusted"
if [ ! -e /etc/agente-ia.env ]; then
  hacer "printf '# Modelo local (instala Ollama y haz: ollama pull qwen3:4b)\nOLLAMA_MODEL=qwen3:4b\nAGENTE_ARGS=\"$args\"\n# GITHUB_TOKEN=   (opcional, solo lectura: sube el límite de la API)\n' > /etc/agente-ia.env"
  hacer "chmod 0640 /etc/agente-ia.env && chgrp agente-ia /etc/agente-ia.env"
fi
hacer "install -m 0644 '$aqui/agente-ia.service' /etc/systemd/system/agente-ia.service"
hacer "systemctl daemon-reload && systemctl enable --now agente-ia"
echo "Listo. Estado: systemctl status agente-ia · Registro: journalctl -u agente-ia -f · Pausar: sudo touch /var/lib/agente-ia/PAUSA"
