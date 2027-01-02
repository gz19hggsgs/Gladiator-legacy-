#!/bin/bash
# Gera mapas/gladiator-legacy-etapa-01-natural.rbxl com o relevo esculpido. O mapa antigo fica como esta. uso: mapa.sh [python] [lune]
set -e; cd "$(dirname "$0")"; PY=${1:-/opt/ferramentas/geo/bin/python}; LU=${2:-/opt/ferramentas/bin/lune}; D=$(mktemp -d); trap 'rm -rf "$D"' EXIT; mkdir "$D/b" "$D/r" "$D/s"
$PY - "$D" <<'P'
import sys, numpy as np; sys.path.insert(0, "../gerador"); from config import Y_MIN
D = sys.argv[1]; v = np.load("saida/voxel.npz"); q = lambda a: np.clip(np.round((a - Y_MIN) * 64), 1, 65535).astype("<u2"); h, a, M = q(np.clip(v["h"], -60, 758)), np.where(np.isnan(v["agua"]), 0, q(np.nan_to_num(v["agua"], nan=0))).astype("<u2"), v["M"]; H = np.pad(h, 1, mode="edge")
for z in range(4):
    for x in range(4): s = np.s_[z * 256:z * 256 + 256, x * 256:x * 256 + 256]; open(f"{D}/b/b_{x}_{z}.bin", "wb").write(H[z * 256:z * 256 + 258, x * 256:x * 256 + 258].tobytes() + a[s].tobytes() + M[s].astype("u1").tobytes())
P
$LU run ../studio/ruido.luau ../dados/mundo.json "$D/r" > /dev/null; $PY ../studio/terreno.py "$D/b" ../dados/mundo.json "$D/r" "$D/s" | tail -3
$LU run studio/mapa.luau "$D/s" ../../mapas/gladiator-legacy-etapa-01.rbxl ../../mapas/gladiator-legacy-etapa-01-natural.rbxl
