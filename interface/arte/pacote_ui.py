"""Junta as 14 folhas de imagem em interface/InterfaceImagens.glb (uma placa por folha), para importar tudo de uma vez no Studio. Uso: python pacote_ui.py"""
import json, os, struct, numpy as np
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); I = f"{A}/../imagens"; NOMES = ["molduras", "pedra", "pergaminho", "arsenal", "reliquias", "espiritos", "categorias", "mapa", "logo", "couro", "realeza", "arsenal2", "arsenal3", "arsenal4"]
b, bv, im, mt, ms, no = bytearray(), [], [], [], [], []
def poe(d, **k):
    while len(b) % 4: b.append(0)
    bv.append(dict(buffer=0, byteOffset=len(b), byteLength=len(d), **k)); b.extend(d); return len(bv) - 1
P = np.array([[-.5, -.5, 0], [.5, -.5, 0], [.5, .5, 0], [-.5, .5, 0], [-.5, -.5, -.05], [.5, -.5, -.05], [.5, .5, -.05], [-.5, .5, -.05]], "<f4"); N = np.array([[0, 0, 1]] * 4 + [[0, 0, -1]] * 4, "<f4"); U = np.array([[0, 1], [1, 1], [1, 0], [0, 0]] * 2, "<f4"); T = np.array([0, 1, 2, 0, 2, 3, 5, 4, 7, 5, 7, 6], "<u2")
ac = [dict(bufferView=poe(P.tobytes(), target=34962), componentType=5126, count=8, type="VEC3", min=P.min(0).tolist(), max=P.max(0).tolist()), dict(bufferView=poe(N.tobytes(), target=34962), componentType=5126, count=8, type="VEC3"), dict(bufferView=poe(U.tobytes(), target=34962), componentType=5126, count=8, type="VEC2"), dict(bufferView=poe(T.tobytes(), target=34963), componentType=5123, count=12, type="SCALAR")]
for k, n in enumerate(NOMES):
    d = open(f"{I}/{n}.png", "rb").read(); alfa = Image.open(f"{I}/{n}.png").mode == "RGBA"; im.append(dict(name=f"UI_{n}", bufferView=poe(d), mimeType="image/png"))
    m = dict(name=f"UI_{n}", pbrMetallicRoughness=dict(baseColorTexture=dict(index=k), metallicFactor=0, roughnessFactor=1)); m.update(dict(alphaMode="BLEND", doubleSided=True) if alfa else {}); mt.append(m)
    ms.append(dict(name=f"UI_{n}", primitives=[dict(attributes=dict(POSITION=0, NORMAL=1, TEXCOORD_0=2), indices=3, material=k)])); no.append(dict(name=f"UI_{n}", mesh=k, translation=[1.2 * (k % 3), 1.2 * (k // 3), 0]))
while len(b) % 4: b.append(0)
j = json.dumps(dict(asset=dict(version="2.0", generator="Gladiator Legacy"), scene=0, scenes=[dict(nodes=list(range(len(no))))], nodes=no, meshes=ms, materials=mt, textures=[dict(source=k) for k in range(len(im))], images=im, accessors=ac, bufferViews=bv, buffers=[dict(byteLength=len(b))])).encode(); j += b" " * (-len(j) % 4)
open(f"{A}/../InterfaceImagens.glb", "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(j) + len(b)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(b), b"BIN\0") + bytes(b)); print("InterfaceImagens.glb", len(NOMES), "folhas,", round(len(b) / 1e6, 1), "MB")
