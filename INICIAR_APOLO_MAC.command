#!/bin/bash
# Lanzador local; no necesita sudo, Homebrew, Git ni paquetes pip.
set -euo pipefail
cd "$(dirname "$0")"
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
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
pause_error() {
  printf '\n%s\n' "$1" >&2
  if [[ -t 0 ]]; then read -r -p "Pulsa Intro para cerrar. " unused || true; fi
  exit 1
}
python=""
for candidate in python3 /usr/local/bin/python3 /opt/homebrew/bin/python3; do
  if command -v "$candidate" >/dev/null 2>&1 && "$candidate" -c 'import sys; sys.exit(sys.version_info < (3,10))' >/dev/null 2>&1; then
    python="$(command -v "$candidate")"; break
  fi
done
[[ -n "$python" ]] || pause_error "Instala Python 3.10 o posterior desde https://www.python.org/downloads/macos/ y vuelve a abrir este archivo."
for f in servidor.py colmena.py controles_fondo.py datos_proyecto.json Apolo_Law_Firm.html engine.js; do
  [[ -f "$f" ]] || pause_error "Falta $f. Extrae todo el ZIP antes de abrir APOLO."
done
"$python" -c 'import sys; print("Python",sys.version.split()[0])'
if [[ "$check" == 1 ]]; then
  "$python" -c 'import servidor, colmena; assert len(colmena.AGENTS)==6; print("APOLO listo: seis agentes")'
  exit 0
fi
if [[ "$prepare" == 1 ]]; then
  if [[ "$(uname -s)" == Darwin ]]; then
    major="$(sw_vers -productVersion | cut -d. -f1)"
    [[ "$major" -ge 14 ]] || pause_error "La versión actual de Ollama necesita macOS Sonoma 14 o posterior. Puedes abrir APOLO en modo reglas."
  fi
  ollama=""
  if command -v ollama >/dev/null 2>&1; then ollama="$(command -v ollama)"
  elif [[ -x /Applications/Ollama.app/Contents/Resources/ollama ]]; then ollama=/Applications/Ollama.app/Contents/Resources/ollama
  elif [[ -x "$HOME/Applications/Ollama.app/Contents/Resources/ollama" ]]; then ollama="$HOME/Applications/Ollama.app/Contents/Resources/ollama"; fi
  [[ -n "$ollama" ]] || pause_error "Instala Ollama desde https://ollama.com/download/mac, mueve la app a Aplicaciones y ábrela."
  export OLLAMA_HOST=127.0.0.1:11434
  if ! curl --noproxy '*' -fsS --max-time 2 http://127.0.0.1:11434/api/version >/dev/null 2>&1; then
    if [[ "$(uname -s)" == Darwin ]]; then open -a Ollama || true; fi
    for attempt in {1..20}; do
      if curl --noproxy '*' -fsS --max-time 2 http://127.0.0.1:11434/api/version >/dev/null 2>&1; then break; fi
      sleep 1
    done
  fi
  curl --noproxy '*' -fsS --max-time 2 http://127.0.0.1:11434/api/version >/dev/null 2>&1 || pause_error "Abre Ollama y completa su configuración inicial. Vuelve a ejecutar PREPARAR_APOLO_MAC.command."
  if ! "$ollama" show qwen2.5:3b >/dev/null 2>&1; then
    printf '\nDescargando el modelo local qwen2.5:3b. Se necesita internet y espacio libre.\n'
    "$ollama" pull qwen2.5:3b || pause_error "No se pudo descargar el modelo. Comprueba internet y espacio libre."
  fi
  export APOLO_MODEL=qwen2.5:3b
  printf '\nModelo preparado. Ya puedes usar el modo generativo.\n'
fi
printf '\nAPOLO LAW FIRM | http://127.0.0.1:8765\nNo cierres Terminal durante la revisión. Si Ollama no está disponible, utiliza el modo reglas (sin IA).\n\n'
if [[ "$no_browser" == 1 ]]; then exec "$python" servidor.py --no-browser; fi
"$python" servidor.py || pause_error "No se pudo iniciar APOLO. Comprueba que no hay otra instancia usando el puerto 8765."
