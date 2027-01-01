"""Divide o mundo em 16 blocos binarios para o Rustudio: altura u16, agua u16, material u8, por coluna."""
import json, os, sys, numpy as np
from config import *
AQUI = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(AQUI, "..", "dados"); SAI = sys.argv[1]; os.makedirs(SAI, exist_ok=True)
d = np.load(os.path.join(D, "mundo.npz")); q = lambda v: np.clip(np.round((v - Y_MIN) * 64), 1, 65535).astype("<u2")
h, a = q(d["h"]), np.where(np.isnan(d["agua"]), 0, q(np.nan_to_num(d["agua"], nan=0))).astype("<u2"); T = 256
# borda de 1 celula para inclinacao continua entre blocos
H = np.pad(h, 1, mode="edge"); tot = 0
for tz in range(N // T):
    for tx in range(N // T):
        s = np.s_[tz * T:(tz + 1) * T, tx * T:(tx + 1) * T]; b = H[tz * T:(tz + 1) * T + 2, tx * T:(tx + 1) * T + 2].tobytes() + a[s].tobytes() + d["M"][s].tobytes()
        open(os.path.join(SAI, f"b_{tx}_{tz}.bin"), "wb").write(b); tot += len(b)
j = json.load(open(os.path.join(D, "mundo.json"))); json.dump(j, open(os.path.join(SAI, "mundo.json"), "w"), separators=(",", ":"))
print("blocos", (N // T) ** 2, "total KB", tot // 1024)
