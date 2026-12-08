#!/bin/bash
# Primera ejecución: prepara el modelo local y abre APOLO.
set -euo pipefail
cd "$(dirname "$0")"
exec /bin/bash ./INICIAR_APOLO_MAC.command --prepare "$@"
