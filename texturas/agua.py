"""Texturas da agua: queda (repete na vertical e na horizontal), espuma e nevoa."""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
SAI = sys.argv[1]; os.makedirs(SAI, exist_ok=True); R = np.random.default_rng(12)
def ruido(h, w, sy, sx):
    n = nd.gaussian_filter(R.standard_normal((h, w)), (sy, sx), mode="wrap"); n -= n.min(); return n / n.max()
def nivel(v, a, b): t = np.clip((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def salva(nome, rgb, a): Image.fromarray(np.dstack([np.clip(rgb, 0, 255), np.clip(a * 255, 0, 255)]).astype(np.uint8), "RGBA").save(os.path.join(SAI, nome), optimize=True)
# queda: fios verticais de varias larguras, com falhas e respingos
H, W = 512, 256
largo, fio, fino = ruido(H, W, 90, 9), ruido(H, W, 60, 3.2), ruido(H, W, 26, 1.1); bruma = ruido(H, W, 20, 14)
f = .42 * largo + .34 * fio + .24 * fino; f = (f - f.min()) / (f.max() - f.min())
branco = nivel(f, .46, .74); a = .30 + .62 * nivel(f + .12 * bruma, .34, .66)
salva("queda.png", np.array([150, 196, 202])[None, None] * (1 - branco[..., None]) + np.array([247, 252, 252])[None, None] * branco[..., None], a)
# espuma: celulas quebradas
n = 256; e = np.abs(ruido(n, n, 7, 7) - .5) * 2; e2 = np.abs(ruido(n, n, 3.5, 3.5) - .5) * 2
salva("espuma.png", np.full((n, n, 3), 248.), (1 - nivel(e, .05, .30)) * .85 + (1 - nivel(e2, .04, .2)) * .35)
# nevoa: um unico tufo macio
y, x = np.mgrid[0:128, 0:128] / 63.5 - 1; r = np.hypot(x, y); t = ruido(128, 128, 9, 9)
salva("nevoa.png", np.full((128, 128, 3), 250.), np.clip(1 - r, 0, 1) ** 1.5 * (.35 + .9 * t))
