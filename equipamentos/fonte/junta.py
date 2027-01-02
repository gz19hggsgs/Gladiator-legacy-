"""Junta folhas de critica lado a lado. uso: junta.py saida.jpg colunas lado nome nome ..."""
import sys, os
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); s, c, L, N = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
im = Image.new("RGB", (c * L, -(-len(N) // c) * L))
for i, n in enumerate(N):
    f = f"{A}/saida/{n}/critica.jpg"
    if os.path.exists(f): im.paste(Image.open(f).resize((L, L), Image.LANCZOS), (i % c * L, i // c * L))
im.save(s, quality=88)
