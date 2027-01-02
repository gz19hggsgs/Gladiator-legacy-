#!/bin/bash
# roda as partes pedidas da bateria em paralelo (2 a 2 processos por nucleo nao ajuda: o resto espera)
cd "$(dirname "$0")"; T=$(mktemp -d); N=$(nproc); printf '%s\n' "$@" | xargs -P "$N" -I{} bash -c "timeout 900 /opt/ferramentas/bin/lune run rodar.luau {} > $T/{} 2>&1 || true"; for p in "$@"; do cut -c1-${LARGURA:-420} "$T/$p" | head -${LINHAS:-25}; done; rm -r "$T"
