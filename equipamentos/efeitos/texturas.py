"""Pinta as texturas de particula dos equipamentos (branco com transparencia; a cor vem do Roblox) e junta tudo em EfeitosImagens.glb.
As que ja existiam em efeitos/texturas (ponto, fagulha, gota, bruma, runa, espirito, anel, folha) sao reaproveitadas."""
import os, io, json, struct, numpy as np
from PIL import Image, ImageFilter
A = os.path.dirname(os.path.abspath(__file__)); T = f"{A}/texturas"; V = f"{A}/../../efeitos/texturas"; N = 256; M = N * 3
y, x = (np.mgrid[0:M, 0:M] + .5) / (M / 2) - 1; r = np.hypot(x, y); g = np.arctan2(y, x)
def S(a, b, v): t = np.clip((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def salva(n, a, l=None, tam=(N, N)):
    l = np.ones_like(a) if l is None else l; im = np.dstack([np.clip(l, 0, 1)] * 3 + [np.clip(a, 0, 1)]); Image.fromarray((im * 255).astype(np.uint8), "RGBA").resize(tam, Image.LANCZOS).save(f"{T}/{n}.png", optimize=True)
def dist(P):          # distancia ate uma linha quebrada, e quanto ja andou nela (0 a 1)
    d, q, L = np.full_like(x, 9.), np.zeros_like(x), sum(np.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(P, P[1:])); s = 0
    for a, b in zip(P, P[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]; c = np.hypot(dx, dy); h = np.clip(((x - a[0]) * dx + (y - a[1]) * dy) / c ** 2, 0, 1); e = np.hypot(x - a[0] - h * dx, y - a[1] - h * dy); k = e < d; d = np.where(k, e, d); q = np.where(k, (s + h * c) / L, q); s += c
    return d, q
# estrela de quatro pontas: raios finos que afinam, com miolo redondo
f = lambda u, w, c: np.clip(1 - np.abs(w) / (.085 * np.clip(1 - np.abs(u) / c, 0, 1) ** 1.4 + 1e-5), 0, 1) ** .8 * (np.abs(u) < c)
salva("estrela", np.maximum.reduce([f(x, y, .92), f(y, x, .92), .55 * f((x + y) * .7071, (x - y) * .7071, .46), .55 * f((x - y) * .7071, (x + y) * .7071, .46), np.exp(-(r / .12) ** 2)]) + .16 * np.exp(-(r / .34) ** 2))
# petala dobrada: metade clara, metade na sombra, com entalhe na ponta
t = (y + .82) / 1.64; w = .56 * np.sin(np.pi * np.clip(t, 0, 1) ** .72) ** .85; u = x + .16 * np.sin(t * 3.0) - .05; corte = np.clip(1 - np.hypot(u / .16, (y + .84) / .30), 0, 1) > 0; salva("petala", S(0, .035, w - np.abs(u)) * ((t > 0) & (t < 1)) * ~corte, np.where(u < 0, 1., .74) - .14 * (np.abs(u) < .02))
# pena: haste curva, barbas com dois rasgos
t = (y + .90) / 1.80; eixo = .22 * (t - .5) ** 2 * 2 - .1; u = x - eixo; w = np.where(t < .78, .30 * S(0, .22, t), .30 * (1 - S(.78, .84, t))); ras = ((u > .05) & (np.abs(t - .42 - u * .6) < .022)) | ((u < -.05) & (np.abs(t - .60 + u * .6) < .022)); corpo = S(0, .03, w - np.abs(u) + .035 * np.sin(t * 60 + np.abs(u) * 18)) * ~ras * (t > 0); haste = S(.024, .012, np.abs(u)) * (t > .02) * (t < 1); salva("pena", np.maximum(corpo, haste), np.where(u < 0, 1., .78) - .22 * haste)
# raio: dois galhos quebrados com halo
P = [(-.16, -.90), (.14, -.48), (-.20, -.20), (.18, .18), (-.06, .46), (.10, .92)]; d, q = dist(P); d2, q2 = dist([(.18, .18), (.44, .30), (.40, .52), (.62, .70)]); nucleo = np.maximum(S(.055, .025, d / (1.15 - .75 * q)), S(.040, .018, d2 / (1.1 - .9 * q2))); salva("raio", np.maximum(nucleo, .42 * np.exp(-(np.minimum(d, d2 * 1.3) / .10) ** 2)))
# papel dobrado: losango com tres dobras, cada face em um tom
a_, b_, c_ = np.abs(x) * 1.15 + np.abs(y + .1) * .92, x + y * .4, x - y * .7; salva("papel", S(.78, .75, a_), np.select([(b_ < 0) & (c_ < 0), b_ < 0, c_ < 0], [1., .80, .90], .68))
# chama em lingua, oca no meio, para brasa grande e forja
t = (.86 - y) / 1.72; on = .17 * np.sin(t * 5.2 + .6) * t; w = .44 * np.clip(t * 5, 0, 1) ** .6 * np.clip(1 - t, 0, 1) ** .85; u = x - on; fora = S(0, .07, w - np.abs(u)) * ((t > 0) & (t < 1)); dentro = S(0, .10, w * .52 - np.abs(u)) * (t < .55) * (t > .04); salva("chama", fora * (.92 - .30 * dentro), .78 + .22 * dentro)
# rastro de golpe: fio claro em cima, riscos no meio e a borda de baixo se desfazendo (o comprimento corre em X)
rng = np.random.default_rng(7); ru = np.asarray(Image.fromarray((rng.random((26, 5)) * 255).astype(np.uint8)).resize((M, M), Image.BICUBIC)) / 255; v = (y + 1) / 2; L = np.clip((x + 1) / 2, 0, 1)
salva("rastro", (np.exp(-((v - .07) / .035) ** 2) + S(1, .05, v) ** 1.5 * (.35 + .55 * ru)) * S(0, .04, v) * S(0, .05, 1 - v) * (.55 + .45 * L), .80 + .20 * np.exp(-((v - .07) / .06) ** 2), (256, 128))
NOMES = ["estrela", "petala", "pena", "raio", "papel", "chama", "rastro"]; VELHAS = ["ponto", "fagulha", "gota", "bruma", "runa", "espirito", "anel", "folha"]
# folha de conferencia: fundo escuro e fundo claro
F = Image.new("RGB", (len(NOMES + VELHAS) * 150, 300), (44, 48, 68)); F.paste((196, 200, 214), (0, 150, F.width, 300))
for i, n in enumerate(NOMES + VELHAS):
    im = Image.open(f"{T if n in NOMES else V}/{n}.png").convert("RGBA").resize((136, 136)); F.paste(im, (i * 150 + 7, 7), im); z = Image.new("RGBA", im.size, (70, 60, 110, 255)); z.putalpha(im.getchannel("A")); F.paste(z, (i * 150 + 7, 157), z)
F.save(f"{A}/texturas.jpg", quality=90)
# placas FX_<nome>: o instalador le a imagem de cada uma e liga nos emissores
b, bv, ac, im, tx, mt, ms, no = bytearray(), [], [], [], [], [], [], []
def poe(d, **k):
    while len(b) % 4: b.append(0)
    bv.append(dict(buffer=0, byteOffset=len(b), byteLength=len(d), **k)); b.extend(d); return len(bv) - 1
q = .5; P = np.array([[-q, -q, 0], [q, -q, 0], [q, q, 0], [-q, q, 0], [-q, -q, -.05], [q, -q, -.05], [q, q, -.05], [-q, q, -.05]], "<f4"); I = np.array([0, 1, 2, 0, 2, 3, 5, 4, 7, 5, 7, 6], "<u2"); Nn = np.array([[0, 0, 1]] * 4 + [[0, 0, -1]] * 4, "<f4"); U = np.array([[0, 1], [1, 1], [1, 0], [0, 0]] * 2, "<f4")
ac += [dict(bufferView=poe(P.tobytes(), target=34962), componentType=5126, count=8, type="VEC3", min=P.min(0).tolist(), max=P.max(0).tolist()), dict(bufferView=poe(Nn.tobytes(), target=34962), componentType=5126, count=8, type="VEC3"), dict(bufferView=poe(U.tobytes(), target=34962), componentType=5126, count=8, type="VEC2"), dict(bufferView=poe(I.tobytes(), target=34963), componentType=5123, count=12, type="SCALAR")]
for k, n in enumerate(NOMES + VELHAS):
    im.append(dict(bufferView=poe(open(f"{T if n in NOMES else V}/{n}.png", "rb").read()), mimeType="image/png")); tx.append(dict(source=k)); mt.append(dict(name=f"FX_{n}", pbrMetallicRoughness=dict(baseColorTexture=dict(index=k), metallicFactor=0, roughnessFactor=1), alphaMode="BLEND", doubleSided=True))
    ms.append(dict(name=f"FX_{n}", primitives=[dict(attributes=dict(POSITION=0, NORMAL=1, TEXCOORD_0=2), indices=3, material=k)])); no.append(dict(name=f"FX_{n}", mesh=k, translation=[1.3 * (k % 5), 1.3 * (k // 5), 0]))
while len(b) % 4: b.append(0)
j = json.dumps(dict(asset=dict(version="2.0", generator="Gladiator Legacy"), scene=0, scenes=[dict(nodes=list(range(len(no))))], nodes=no, meshes=ms, materials=mt, textures=tx, images=im, accessors=ac, bufferViews=bv, buffers=[dict(byteLength=len(b))])).encode(); j += b" " * (-len(j) % 4)
open(f"{A}/EfeitosImagens.glb", "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(j) + len(b)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(b), b"BIN\0") + bytes(b)); print("EfeitosImagens.glb:", len(NOMES + VELHAS), "imagens,", round(len(b) / 1e3), "KB")
