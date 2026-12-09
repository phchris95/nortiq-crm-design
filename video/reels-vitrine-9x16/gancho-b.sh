#!/usr/bin/env bash
# Monta a versão com o gancho B ("Postou promoção no status e ninguém marcou?") para o Reels de teste,
# numa cópia desta pasta, sem mexer na versão A. Uso: bash video/reels-vitrine-9x16/gancho-b.sh <gravação roteiro-2.m4a>
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd)"
GRAVACAO="$(readlink -f "$1")"
COPIA="$(mktemp -d)/reels-vitrine-b"
mkdir -p "$COPIA" && cp -r "$AQUI/." "$COPIA/" && rm -rf "$COPIA/renders" "$COPIA/snapshots"
python3 "$COPIA/voz.py" "$GRAVACAO" B
# o "pop" do cartão "Clientes novos: 0" acompanha o "ninguém marcou?"
sed -i 's/id="sfx-novos" src="assets\/sfx\/pop.mp3" data-start="4.3"/id="sfx-novos" src="assets\/sfx\/pop.mp3" data-start="1.6"/' "$COPIA/index.html"
grep -q 'id="sfx-novos" src="assets/sfx/pop.mp3" data-start="1.6"' "$COPIA/index.html"
source "$AQUI/../ambiente.sh"
(cd "$COPIA" && $HF check && $HF render -o "$COPIA/bruto.mp4")
mkdir -p "$AQUI/renders"
bash "$AQUI/../finalizar.sh" "$COPIA/bruto.mp4" "$AQUI/renders/nortiq-reels-vitrine-gancho-b.mp4"
rm -rf "$(dirname "$COPIA")"
