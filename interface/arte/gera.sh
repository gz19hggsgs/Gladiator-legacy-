#!/bin/bash
# uso: interface/arte/gera.sh [--final] arsenal reliquias ...      fotografa os icones e junta a folha de conferencia
[ -f /opt/ferramentas/env.sh ] && . /opt/ferramentas/env.sh; cd "$(dirname "$0")"; M=--rascunho; [ "$1" = --final ] && { M=; shift; }
printf '%s\n' "$@" | xargs -P 2 -I{} bash -c "timeout 500 python3 \"\$FORJA\" rodar \$PWD/icones_{}.py --pasta \$PWD/saida/{} $M 2>&1 | grep -E 'FALHOU|linha|parou|icones,|AVISO' | cut -c1-360"
/opt/ferramentas/geo/bin/python - "$@" <<'P'
import sys, glob, os, math, numpy as np
from PIL import Image
sys.path.insert(0, "."); from folhas import acaba
for k in sys.argv[1:]:
    fs = sorted(glob.glob(f"saida/{k}/*.npy"), key=os.path.getmtime); n = len(fs)
    if not n: continue
    S = Image.new("RGB", (6 * 230, math.ceil(n / 6) * 230), (233, 220, 192))
    for i, f in enumerate(fs):
        im = acaba(np.load(f)).resize((222, 222), Image.LANCZOS); x, y = i % 6 * 230, i // 6 * 230
        if (i % 6 + i // 6) % 2: S.paste((58, 54, 80), (x, y, x + 230, y + 230))
        S.paste(im, (x + 4, y + 4), im)
    S.save(f"saida/{k}.png")
P
