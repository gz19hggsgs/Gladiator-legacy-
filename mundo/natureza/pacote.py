"""Prepara o que vai para o Studio: modelos/materiais.glb (uma placa por textura, com cor, relevo e aspereza), studio/Malhas.luau e studio/Rios.luau.
uso: python pacote.py"""
import io, json, os, struct, numpy as np
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); T = f"{A}/texturas"; NOMES = ["relva", "folhas", "musgo", "terra", "lama", "rocha", "penhasco", "estrato", "pico", "areia", "seixo", "margem", "franja", "espuma", "correnteza", "redemoinho"]; ALFA = dict(franja="MASK", espuma="BLEND", correnteza="BLEND", redemoinho="BLEND")
def jpg(im, q=90): b = io.BytesIO(); im.convert("RGB").save(b, "JPEG", quality=q, subsampling=0); return b.getvalue(), "image/jpeg"
def png(im): b = io.BytesIO(); im.save(b, "PNG", optimize=True); return b.getvalue(), "image/png"
b, bv, ac, im, tx, mt, ms, no = bytearray(), [], [], [], [], [], [], []
def poe(d, **k):
    while len(b) % 4: b.append(0)
    bv.append(dict(buffer=0, byteOffset=len(b), byteLength=len(d), **k)); b.extend(d); return len(bv) - 1
def textura(d, mime): im.append(dict(bufferView=poe(d), mimeType=mime)); tx.append(dict(source=len(im) - 1)); return len(tx) - 1
q = .5; P = np.array([[-q, -q, 0], [q, -q, 0], [q, q, 0], [-q, q, 0], [-q, -q, -.05], [q, -q, -.05], [q, q, -.05], [-q, q, -.05]], "<f4"); I = np.array([0, 1, 2, 0, 2, 3, 5, 4, 7, 5, 7, 6], "<u2"); N = np.array([[0, 0, 1]] * 4 + [[0, 0, -1]] * 4, "<f4"); U = np.array([[0, 1], [1, 1], [1, 0], [0, 0]] * 2, "<f4")
ac += [dict(bufferView=poe(P.tobytes(), target=34962), componentType=5126, count=8, type="VEC3", min=P.min(0).tolist(), max=P.max(0).tolist()), dict(bufferView=poe(N.tobytes(), target=34962), componentType=5126, count=8, type="VEC3"), dict(bufferView=poe(U.tobytes(), target=34962), componentType=5126, count=8, type="VEC2"), dict(bufferView=poe(I.tobytes(), target=34963), componentType=5123, count=12, type="SCALAR")]
for k, n in enumerate(NOMES):
    c = Image.open(f"{T}/{n}_cor.png"); r = Image.open(f"{T}/{n}_aspero.png").convert("L").resize((512, 512), Image.LANCZOS); z = Image.new("L", r.size, 0); m = dict(name=f"Mat_{n}", pbrMetallicRoughness=dict(baseColorTexture=dict(index=textura(*(png(c) if n in ALFA else jpg(c)))), metallicFactor=0, roughnessFactor=1, metallicRoughnessTexture=dict(index=textura(*jpg(Image.merge("RGB", (z, r, z)))))), normalTexture=dict(index=textura(*jpg(Image.open(f"{T}/{n}_normal.png"), 92))))
    if n in ALFA: m.update(alphaMode=ALFA[n], doubleSided=True)
    mt.append(m); ms.append(dict(name=f"Mat_{n}", primitives=[dict(attributes=dict(POSITION=0, NORMAL=1, TEXCOORD_0=2), indices=3, material=k)])); no.append(dict(name=f"Mat_{n}", mesh=k, translation=[1.3 * (k % 8), 1.3 * (k // 8), 0]))
while len(b) % 4: b.append(0)
j = json.dumps(dict(asset=dict(version="2.0", generator="Gladiator Legacy"), scene=0, scenes=[dict(nodes=list(range(len(no))))], nodes=no, meshes=ms, materials=mt, textures=tx, images=im, accessors=ac, bufferViews=bv, buffers=[dict(byteLength=len(b))])).encode(); j += b" " * (-len(j) % 4)
open(f"{A}/modelos/materiais.glb", "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(j) + len(b)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(b), b"BIN\0") + bytes(b)); print("materiais.glb", len(NOMES), "materiais,", round(len(b) / 1e6, 1), "MB")
D = json.load(open(f"{A}/modelos/malhas.json")); f = lambda v: ",".join(f"{x:.2f}".rstrip("0").rstrip(".") for x in v)
open(f"{A}/studio/Malhas.luau", "w").write("--!nocheck\n-- Gerado por pacote.py: lugar, tamanho e material de cada malha do relevo\nreturn {\n" + "".join(f'\t["{n}"] = {{ "{d["a"]}", "{d["m"]}", {{{f(d["c"])}}}, {{{f(d["t"])}}} }},\n' for n, d in sorted(D.items())) + "}\n")
d = np.load(f"{A}/../dados/mundo.npz"); R = d["rios"]; J = json.load(open(f"{A}/../dados/mundo.json")); L = []
def linha(p): return '"' + ";".join(f"{x:.1f},{y:.1f},{z:.1f},{w:.1f}" for x, z, y, w in p[:, :4]) + '"'
for k in range(7):                                    # fitas de correnteza: trechos sem queda, um ponto a cada 30 studs
    p = R[R[:, 5] == k]; ok = np.r_[np.abs(np.diff(p[:, 2])) < .6, True]; ini = 0
    for i in range(1, len(p) + 1):
        if i == len(p) or not ok[i]:
            q = p[ini:i]
            if len(q) > 20:
                s = np.r_[0, np.cumsum(np.hypot(*np.diff(q[:, :2], axis=0).T))]; t = np.arange(0, s[-1], 30.)
                if len(t) > 1: L.append(np.stack([np.interp(t, s, q[:, c]) for c in range(4)], 1))
            ini = i + 1
c = R[(R[:, 5] == 0) & (R[:, 2] < 268) & (R[:, 2] > 191.9)][::12]; rg = np.random.default_rng(3); AN = []; V = np.load(f"{A}/saida/relevo.npz"); s, w = V["s"], V["w"]; niveis = [round(v, 1) for v in J["lagos"].values()]; iz, ix = np.nonzero((s < -16) & np.isin(np.round(w, 1), niveis)); o = rg.permutation(len(iz))
for i in o:
    x, z = ix[i] * 2 - 2048, iz[i] * 2 - 2048
    if all(np.hypot(x - a[0], z - a[2]) > 62 for a in AN): AN.append((x, float(w[iz[i], ix[i]]) + .28, z, rg.uniform(22, 38)))
    if len(AN) >= 60: break
open(f"{A}/studio/Rios.luau", "w").write("--!nocheck\n-- Gerado por pacote.py. Pontos: x, y, z, meia largura\nreturn {\n\tcorrentes = {\n" + "".join(f"\t\t{linha(q)},\n" for q in L) + f"\t}},\n\tcorredeira = {linha(c)},\n\taneis = \"" + ";".join(",".join(f"{v:.1f}" for v in a) for a in AN) + "\",\n}\n"); print("rios:", len(L), "trechos,", sum(map(len, L)), "pontos; aneis de lago:", len(AN))
import sys; sys.path.insert(0, f"{A}/../../modelos"); from lerglb import ler
G = {q["nome"]: (q["hi"] - q["lo"], q["no"] - (q["hi"] + q["lo"]) / 2, q["tri"]) for q in ler(f"{A}/modelos/gramados/Gramados.glb")[0]}; f3 = lambda v: "{" + ",".join(f"{x:.3f}" for x in v) + "}"
open(f"{A}/studio/Gramados.luau", "w").write("--!nocheck\n-- Gerado por pacote.py: tamanho e pivo (no chao) de cada tapete\nreturn {\n" + "".join(f"\t{n} = {{ t = {f3(t)}, o = {f3(o)} }},\n" for n, (t, o, _) in sorted(G.items())) + "}\n"); print("gramados:", {n: t[2] for n, t in G.items()})
