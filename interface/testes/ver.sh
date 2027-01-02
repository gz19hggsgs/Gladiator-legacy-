#!/bin/bash
# Uso: ver.sh aparelho:tela ...   Monta as fotos e pinta no modo de revisao.
cd "$(dirname "$0")"; rm -f fotos/*; for q in "$@"; do /opt/ferramentas/bin/lune run prova.luau ${q%%:*} ${q##*:} 2>&1 | grep -v '^ok$' | head -12 & done; wait; node desenha.js "${FONTE_JOGO:-/tmp/claude-0/s/438595172566/scratchpad/fontes/DenkOne-Regular.ttf}" --revisao
