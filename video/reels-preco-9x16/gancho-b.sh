#!/usr/bin/env bash
# Monta a versão com o gancho B ("Todo cliente que some achou caro?") numa cópia desta pasta, sem mexer na versão A:
# a voz e as legendas do gancho B, os títulos da versão B (no index.html) e os efeitos e a trilha andando junto com
# a voz. Uso: bash video/reels-preco-9x16/gancho-b.sh <gravação roteiro-5.m4a>
# Com SNAPS="t1,t2,..." também tira fotos desses segundos em reels-preco-9x16/snapshots-b/, para conferir.
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd)"
GRAVACAO="$(readlink -f "$1")"
TEMP="$(mktemp -d)"
COPIA="$TEMP/reels-preco-b"
mkdir -p "$COPIA" && cp -r "$AQUI/." "$COPIA/"
rm -rf "$COPIA/renders" "$COPIA/snapshots" "$COPIA/snapshots-b"
python3 "$COPIA/voz.py" "$GRAVACAO" B
read -r ANDA DUR < <(python3 "$AQUI/../gancho_b.py" "$COPIA" "$AQUI/assets/legendas.js" sfx-duvida=será:-0.12)
echo "o vídeo andou $ANDA s; duração $DUR s"
# a batida da trilha entra no corte para o Nortiq ("motivo"), que andou junto com a voz
CORTE=$(python3 -c 'import json, re, sys; c = json.loads(re.search(r"window\.CENAS = (.*);", open(sys.argv[1]).read()).group(1)); print(next(x["ini"] for x in c if x["cena"] == sys.argv[2]))' "$COPIA/assets/legendas.js" motivo)
python3 "$AQUI/../trilha/trilha_reels.py" "$CORTE" "$DUR" "$COPIA/assets/trilha.wav"
source "$AQUI/../ambiente.sh"
cd "$COPIA"
$HF check
if [ -n "${SNAPS:-}" ]; then $HF snapshot -o "$AQUI/snapshots-b" --no-end --at "$SNAPS"; fi
$HF render -o "$COPIA/bruto.mp4"
mkdir -p "$AQUI/renders"
bash "$AQUI/../finalizar.sh" "$COPIA/bruto.mp4" "$AQUI/renders/nortiq-reels-preco-gancho-b.mp4"
cd "$AQUI"
rm -rf "$TEMP"
