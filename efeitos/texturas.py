"""Desenha as texturas de particula (PNG branco com transparencia; a cor vem do Roblox)."""
import numpy as np, os
from PIL import Image, ImageFilter
N = 256; A = os.path.join(os.path.dirname(os.path.abspath(__file__)), "texturas"); y, x = (np.mgrid[0:N * 2, 0:N * 2] + .5) / N - 1; r = np.hypot(x, y); S = lambda a, b, v: np.clip((v - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((v - a) / (b - a), 0, 1))
def salva(n, a, l=None):
    l = np.ones_like(a) if l is None else l; im = np.dstack([np.clip(l, 0, 1)] * 3 + [np.clip(a, 0, 1)]); Image.fromarray((im * 255).astype(np.uint8), "RGBA").resize((N, N), Image.LANCZOS).save(f"{A}/{n}.png", optimize=True)
salva("ponto", np.exp(-(r / .16) ** 2) + .38 * np.exp(-(r / .42) ** 2) * (1 - S(.7, 1, r)))
# folha talhada: losango com nervura, metade clara e metade escura, como as folhas dos modelos
t = (y + .85) / 1.7; w = np.where(t < .46, .46 * np.clip(t / .46, 0, 1), .46 * np.clip((1 - t) / .54, 0, 1)) * ((t > 0) & (t < 1)); salva("folha", S(0, .03, w - np.abs(x)) * (w > 0), np.where(x < 0, 1.0, .72) - .18 * (np.abs(x) < .018))
d = np.hypot(x / .30, (y - .28) / .34); ponta = np.clip(1 - np.abs(x) / (.30 * np.clip((y + .75) / 1.0, 0, 1) + 1e-6), 0, 1) * (y > -.75) * (y < .30); salva("gota", np.maximum(S(1, .82, d), S(0, .25, ponta)) * .9, .78 + .22 * S(.35, .0, np.hypot(x + .09, y - .2)))
a = np.exp(-((r - .74) / .045) ** 2) + .45 * np.exp(-((r - .48) / .035) ** 2); salva("anel", a * (.72 + .28 * np.sin(np.arctan2(y, x) * 5 + 1)))
g = np.arctan2(y, x); raio = np.abs(np.sin(g * 9)) ** 26 * S(.05, .12, r) * S(.84, .55, r); tufo = sum(np.exp(-(((x - .78 * np.cos(k * np.pi / 9)) ** 2 + (y - .78 * np.sin(k * np.pi / 9)) ** 2) / .0042)) for k in range(18)); salva("semente", np.exp(-(r / .085) ** 2) + raio * .55 + tufo * .6)
rng = np.random.default_rng(4); q = np.zeros_like(r)
for o, f in ((4, .5), (8, .3), (16, .2)): q += np.asarray(Image.fromarray((rng.random((o + 2, o + 2)) * 255).astype(np.uint8)).resize((N * 2, N * 2), Image.BICUBIC)) / 255 * f
salva("bruma", S(1, .15, r + (q - .5) * .7) * (.45 + .55 * q) * S(1, .8, r))
F = Image.new("RGB", (6 * 200, 200), (52, 64, 88))
for i, n in enumerate(("ponto", "folha", "gota", "anel", "semente", "bruma")): im = Image.open(f"{A}/{n}.png").resize((180, 180)); F.paste(im, (i * 200 + 10, 10), im)
F.save(f"{A}/../texturas.jpg", quality=90)
