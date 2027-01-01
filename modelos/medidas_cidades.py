"""Mostra a caixa de cada peca em studs, no referencial da peca (x direita, y fundo, z cima; frente = -y)."""
import sys, os, json
from lerglb import ler
A = os.path.dirname(os.path.abspath(__file__))
for f in sys.argv[1:]:
    c = f"{A}/saida/{f}/modelo.glb"
    if not os.path.exists(c): print(f, "sem glb"); continue
    for q in ler(c)[0]: l, h = q["lo"] - q["no"], q["hi"] - q["no"]; print(f"{q['nome']:28s} {q['tri']:5d}  x {l[0]:6.1f} {h[0]:6.1f}  y {-h[2]:6.1f} {-l[2]:6.1f}  z {l[1]:6.1f} {h[1]:6.1f}")
