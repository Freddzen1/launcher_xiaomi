#!/bin/bash
# Firma un APK con una llave nueva y le adjunta el permiso de la vieja: Android lo deja entrar
# encima de lo instalado sin borrar nada, y desde ahí ya solo acepta la nueva.
# Uso: firmar.sh <entra.apk> <sale.apk>
# Las llaves llegan por el ambiente: VIEJA y NUEVA (archivos), VIEJA_CLAVE y NUEVA_CLAVE.
set -euo pipefail
: "${VIEJA:?}" "${VIEJA_CLAVE:?}" "${NUEVA:?}" "${NUEVA_CLAVE:?}"
export VIEJA_CLAVE NUEVA_CLAVE
FIRMA=$(ls -d "$ANDROID_HOME"/build-tools/* | sort -V | tail -1)/apksigner
T=$(mktemp -d); trap 'rm -rf -- "${T:?}"' EXIT
"$FIRMA" rotate --out "$T/permiso" \
  --old-signer --ks "$VIEJA" --ks-pass env:VIEJA_CLAVE \
  --new-signer --ks "$NUEVA" --ks-pass env:NUEVA_CLAVE
"$FIRMA" sign --lineage "$T/permiso" --rotation-min-sdk-version 28 \
  --ks "$VIEJA" --ks-pass env:VIEJA_CLAVE \
  --next-signer --ks "$NUEVA" --ks-pass env:NUEVA_CLAVE \
  --out "$2" "$1"
"$FIRMA" verify --min-sdk-version 28 --print-certs "$2" | grep -i 'SHA-256' | head -4
