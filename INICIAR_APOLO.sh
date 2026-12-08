#!/usr/bin/env bash
# Ubuntu / WSL: no sudo, no instalaciones automáticas de dependencias.
set -euo pipefail
cd "$(dirname "$0")"
prepare=0
check=0
no_browser=0
for arg in "$@"; do
  case "$arg" in
    --prepare) prepare=1 ;;
    --check) check=1 ;;
    --no-browser) no_browser=1 ;;
    *) printf 'Opción desconocida: %s\n' "$arg" >&2; exit 2 ;;
  esac
done
command -v python3 >/dev/null && python3 -c 'import sys; sys.exit(sys.version_info < (3,10))' || { echo 'Necesitas Python 3.10+.' >&2; exit 1; }
python3 -c 'import servidor, colmena; assert len(colmena.AGENTS)==6; print("APOLO: seis agentes disponibles")'
if [[ "$check" == 1 ]]; then exit 0; fi
if [[ "$prepare" == 1 ]]; then
  command -v ollama >/dev/null || { echo 'Instala Ollama para Linux desde https://ollama.com/download/linux.' >&2; exit 1; }
  export OLLAMA_HOST=127.0.0.1:11434
  python3 -c 'import urllib.request; urllib.request.build_opener(urllib.request.ProxyHandler({})).open("http://127.0.0.1:11434/api/version",timeout=3).close()' 2>/dev/null || { echo 'Abre otra terminal y ejecuta ollama serve; vuelve a iniciar APOLO.' >&2; exit 1; }
  ollama show qwen2.5:3b >/dev/null 2>&1 || ollama pull qwen2.5:3b
fi
export APOLO_MODEL=qwen2.5:3b
echo 'APOLO LAW FIRM | http://127.0.0.1:8765'
echo 'Conserva esta terminal abierta. Para detener el servidor, Ctrl+C.'
# WSL: el navegador de Windows puede abrir localhost por el reenvío habitual.
if [[ "$no_browser" == 1 ]] || grep -qi microsoft /proc/sys/kernel/osrelease 2>/dev/null; then
  exec python3 servidor.py --no-browser
fi
exec python3 servidor.py
