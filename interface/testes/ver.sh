#!/bin/bash
# Uso: ver.sh aparelho:tela ... ou ver.sh aparelho-cena ...   Monta as fotos (4 por vez) e pinta no modo de revisao.
cd "$(dirname "$0")"; rm -f fotos/*; printf '%s\n' "$@" | xargs -P "$(nproc)" -I{} bash -c 'q={}; if [[ $q == *:* ]]; then /opt/ferramentas/bin/lune run prova.luau ${q%%:*} ${q##*:}; else /opt/ferramentas/bin/lune run cenas.luau $q; fi 2>&1 | grep -v "^ok$" | head -12'; node desenha.js "${FONTE_JOGO:-/tmp/claude-0/s/438595172566/scratchpad/fontes/DenkOne-Regular.ttf}" --revisao
