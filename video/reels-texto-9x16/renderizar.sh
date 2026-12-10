#!/usr/bin/env bash
# Renderiza e finaliza os Reels só com texto e música.
# Uso (na raiz do repositório): source video/ambiente.sh && bash video/reels-texto-9x16/renderizar.sh [sinais checklist link]
# Saída: video/reels-texto-9x16/<nome>/renders/nortiq-reels-<nome>.mp4 (-16 LUFS)
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd)"
NOMES="${*:-sinais checklist link}"
python3 "$AQUI/montar.py" $NOMES
for NOME in $NOMES; do
  PASTA="$AQUI/$NOME"
  (cd "$PASTA" && $HF check && $HF render -o "$PASTA/renders/bruto.mp4")
  bash "$AQUI/../finalizar.sh" "$PASTA/renders/bruto.mp4" "$PASTA/renders/nortiq-reels-$NOME.mp4"
  rm -f "$PASTA/renders/bruto.mp4"
done
