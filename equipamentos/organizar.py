"""Confere os modelos finais (fonte/saida/<Id>), monta biblioteca/NN-categoria/<Id>/, os pacotes .glb de importacao, studio/Dados.luau e biblioteca/catalogo.json.
uso: python organizar.py            so confere        python organizar.py --mover   confere e grava"""
import sys, os, io, re, json, struct, shutil, math, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f"{A}/../modelos"); sys.path.insert(0, A)
from lerglb import ler; from itens import *
S, B = f"{A}/fonte/saida", f"{A}/biblioteca"; LIM = 8200; cat = {k + 1: c for k, c in enumerate(CATS)}
def abre(c): b = open(c, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; return json.loads(b[20:20 + n]), b[28 + n:]
def fecha_glb(j, b):
    while len(b) % 4: b.append(0)
    j["buffers"] = [dict(byteLength=len(b))]; t = json.dumps(j, separators=(",", ":")).encode(); t += b" " * (-len(t) % 4); return struct.pack("<4sII", b"glTF", 2, 28 + len(t) + len(b)) + struct.pack("<I4s", len(t), b"JSON") + t + struct.pack("<I4s", len(b), b"BIN\0") + bytes(b)
def enxuga(c):
    """Regrava o GLB com as imagens em JPEG (as texturas nao tem transparencia): mesmo desenho, arquivo bem menor."""
    j, B_ = abre(c); b, bv = bytearray(), []; im = {i["bufferView"] for i in j.get("images", [])}
    for k, v in enumerate(j["bufferViews"]):
        d = B_[v.get("byteOffset", 0):v.get("byteOffset", 0) + v["byteLength"]]
        if k in im: s = io.BytesIO(); Image.open(io.BytesIO(d)).convert("RGB").save(s, "JPEG", quality=93, subsampling=0); d = s.getvalue()
        while len(b) % 4: b.append(0)
        v = dict(v, byteOffset=len(b), byteLength=len(d)); b.extend(d); bv.append(v)
    j["bufferViews"] = bv
    for i in j.get("images", []): i["mimeType"] = "image/jpeg"
    return j, b
def junta(L):
    """L = [(json, bin, deslocamento)] -> um GLB so."""
    J = dict(asset=dict(version="2.0", generator="Gladiator Legacy"), scene=0, scenes=[dict(nodes=[])], nodes=[], meshes=[], materials=[], textures=[], images=[], samplers=[], accessors=[], bufferViews=[]); b = bytearray()
    for j, d, o in L:
        while len(b) % 4: b.append(0)
        base = {k: len(J[k]) for k in ("nodes", "meshes", "materials", "textures", "images", "samplers", "accessors", "bufferViews")}; of = len(b); b.extend(d)
        J["bufferViews"] += [dict(v, byteOffset=v.get("byteOffset", 0) + of) for v in j["bufferViews"]]; J["accessors"] += [dict(a, bufferView=a["bufferView"] + base["bufferViews"]) for a in j["accessors"]]; J["images"] += [dict(i, bufferView=i["bufferView"] + base["bufferViews"]) for i in j.get("images", [])]; J["samplers"] += j.get("samplers", [])
        J["textures"] += [dict(t, source=t["source"] + base["images"], **({"sampler": t["sampler"] + base["samplers"]} if "sampler" in t else {})) for t in j.get("textures", [])]
        m = json.loads(json.dumps(j.get("materials", [])))
        for x in m:
            for q in (x.get("pbrMetallicRoughness", {}).get("baseColorTexture"), x.get("pbrMetallicRoughness", {}).get("metallicRoughnessTexture"), x.get("emissiveTexture"), x.get("normalTexture"), x.get("occlusionTexture")):
                if q: q["index"] += base["textures"]
        J["materials"] += m
        for x in j["meshes"]: J["meshes"].append(dict(x, primitives=[dict(p, attributes={k: v + base["accessors"] for k, v in p["attributes"].items()}, indices=p["indices"] + base["accessors"], **({"material": p["material"] + base["materials"]} if "material" in p else {})) for p in x["primitives"]]))
        for x in j["nodes"]:
            if "mesh" in x: t = x.get("translation", [0, 0, 0]); J["scenes"][0]["nodes"].append(len(J["nodes"])); J["nodes"].append(dict(name=x["name"], mesh=x["mesh"] + base["meshes"], translation=[t[0] + o[0], t[1] + o[1], t[2] + o[2]]))
    return fecha_glb({k: v for k, v in J.items() if v}, b)
def item(id):
    d, c = f"{S}/{id}", I[id]; ruim = []
    if not os.path.exists(f"{d}/modelo.glb"): return id, None, ["ainda nao exportado"]
    r, im, j = ler(f"{d}/modelo.glb"); f = json.load(open(f"{d}/ficha.json")); P = f["pecas"]; tri = sum(q["tri"] for q in r); nomes = [q["nome"] for q in r]
    if tri > LIM: ruim.append(f"{tri} triangulos, limite {LIM}")
    if len(im) < 2: ruim.append(f"so {len(im)} imagens")
    for q in r:
        n = q["nome"]; t = q["hi"] - q["lo"]; ce = (q["hi"] + q["lo"]) / 2
        for bom, msg in ((n in P, "fora da ficha"), (q["uv"], "sem UV"), (q["normal"], "sem normal"), (q["finito"], "vertice invalido"), (q["degenerado"] <= q["tri"] * .015, f"{q['degenerado']} triangulos sem area"), (q["rot"] in (None, [0, 0, 0, 1]), "no girado")):
            if not bom: ruim.append(f"{n}: {msg}")
        if n in P:
            a = P[n]
            if np.abs(np.array(a["tamanho"]) - t).max() > .01: ruim.append(f"{n}: tamanho da ficha nao bate {a['tamanho']} {t.round(3)}")
            if np.abs(np.array(a["centro"]) - ce * [-1, 1, -1]).max() > .01: ruim.append(f"{n}: centro da ficha nao bate")
            a["glb"] = ce
    if set(P) != set(nomes): ruim.append(f"pecas diferentes: {set(P) ^ set(nomes)}")
    vest = c[0] in VESTIR; enc = []; pegas = set()
    for e in f["encaixes"]:
        if e["peca"] not in P: ruim.append(f"encaixe {e['nome']} em peca que nao existe: {e['peca']}"); continue
        M = np.array(e["eixos"])
        if np.abs(M @ M.T - np.eye(3)).max() > .01 or np.linalg.det(M) < .9: ruim.append(f"encaixe {e['nome']} torto")
        parte = e["peca"][len(id) + 1:].replace("Luz", "") if e["nome"] == "Corpo" else None; enc.append((e["peca"], e["nome"], e["pos"], *e["eixos"], parte)); pegas.add(e["nome"])
        if e["nome"].startswith("Pegada") and c[0] in (14, 20):      # segundo encaixe, para o braco levantado a frente: besta mira para a frente, escudo fica em pe
            enc.append((e["peca"], "Pronto" + e["nome"][6:], e["pos"], *(([0, 0, -1], [0, 1, 0], [1, 0, 0]) if c[0] == 14 else ([1, 0, 0], [0, 1, 0], [0, 0, 1])), None))
        if e["nome"].startswith("Pegada"):      # a mao tem de estar perto do cabo
            a = P[e["peca"]]; fora = (np.abs(np.array(e["pos"]) - a["centro"]) - np.array(a["tamanho"]) / 2).max()
            if fora > .12: ruim.append(f"{e['nome']} a {fora:.2f} studs da arma")
    if vest and "Corpo" not in pegas or not vest and not any(p.startswith("Pegada") for p in pegas): ruim.append("sem encaixe de corpo ou de mao")
    solta = set(P) - {e[0] for e in enc if e[1] == "Corpo"} if vest else set()
    if solta: ruim.append(f"peca de vestir sem encaixe no corpo: {solta}")
    ordem = sorted(P, key=lambda n: (n != id, "Luz" in n, n)); ppl = ordem[0]; cordas = sorted(n for n in P if re.fullmatch(id + r"Corda\d", n)); Q = {}
    for n in ordem:
        a = P[n]; br = a["brilho"]; g = lambda k, x=br: (re.search(k, x) or [None, None])[1]; luz = "Luz" in n; pai = None
        if not vest and n != ppl:
            k = re.fullmatch(id + r"(Corda|Luz)(\d)", n)
            if n in PAI: pai = PAI[n]
            elif k and k[1] == "Luz": pai = f"{id}Corda{k[2]}"
            elif k: pai = f"{id}Corda{int(k[2]) - 1}" if int(k[2]) > 1 else id
            elif cordas and n[len(id):] in ("Boca", "Ponta"): pai = cordas[-1]
            elif n.endswith("Luz") and n[:-3] in P: pai = n[:-3]
            elif n.startswith(id + "Esquerda") or n.startswith(id + "Direita"): pai = None
            else: pai = id
            if pai and pai not in P: ruim.append(f"{n}: pai {pai} nao existe")
        Q[n] = dict(t=a["tamanho"], g=a["glb"], c=a["centro"], pv=a["pivo"], tri=a["tri"], pai=pai, luz=luz, neon=g(r'fromHex\("(#\w+)"\)'), forca=g(r"forca = ([\d.]+)"), reserva=g(r"reserva = ([\d.]+)"))
    return id, dict(cat=c[0], nome=c[1], estilo=c[2], frase=c[3], tri=tri, tamanho=f["tamanho"], uso="vestir" if vest else "segurar", pecas=Q, ordem=ordem, enc=enc, modo=f["modo"]), ruim
def grava(a):
    id, c_ = a; D = f"{B}/{cat[c_][0]}/{id}"; d = f"{S}/{id}"; os.makedirs(D, exist_ok=True); j, b = enxuga(f"{d}/modelo.glb"); open(f"{D}/{id}.glb", "wb").write(fecha_glb(j, bytearray(b))); shutil.copy(f"{d}/modelo.fbx", f"{D}/{id}.fbx"); shutil.copy(f"{d}/relatorio.json", D); os.makedirs(f"{D}/texturas", exist_ok=True)
    for x in os.listdir(f"{d}/texturas"):
        im = Image.open(f"{d}/texturas/{x}").convert("RGB")
        if max(hi for lo, hi in im.getextrema()) > 3: im.save(f"{D}/texturas/{x[:-4]}.jpg", quality=92, subsampling=0)
    return id, j, bytes(b)
if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex:
        R = list(ex.map(item, I)); T = {id: d for id, d, _ in R if d}; ruim = [f"{id}: {x}" for id, _, L in R for x in L]; print(len(T), "de", len(I), "itens;", sum(d["tri"] for d in T.values()), "triangulos; maior", max((d["tri"], i) for i, d in T.items())); print("problemas:", *(ruim or ["nenhum"]), sep="\n  ")
        if "--mover" not in sys.argv or len(T) < len(I): sys.exit(0 if not ruim else 1)
        G = {id: (j, b) for id, j, b in ex.map(grava, [(i, d["cat"]) for i, d in T.items()])}
    os.makedirs(f"{A}/pacotes", exist_ok=True); tam = {}
    for k, (nome, cs) in enumerate(PACOTES.items()):      # grade torta de proposito: a distancia entre as pecas conta ao instalador para que lado o arquivo chegou
        L = []; ids = [i for i in I if I[i][0] in cs]
        for q, i in enumerate(ids):
            o = (round(7.2 * (q % 4) + .6 * (q // 4), 3), 0., round(6.5 * (q // 4) + .35 * (q % 4), 3)); L.append((*G[i], o))
            for p in T[i]["pecas"].values(): p["g"] = np.array(p["g"]) + o; p["k"] = k + 1
        b = junta(L); open(f"{A}/pacotes/{k + 1}-{nome}.glb", "wb").write(b); tam[nome] = round(len(b) / 1e6, 1)
    print("pacotes (MB):", tam); n = lambda a: "{" + ",".join(f"{x:.4f}".rstrip("0").rstrip(".") if abs(x) > 5e-5 else "0" for x in a) + "}"; s = lambda x: json.dumps(x, ensure_ascii=False); L = ["--!nocheck", "-- Gerado por organizar.py: medidas, lugar, brilho e encaixes de cada peca. Nao edite a mao.", "return { PECAS = {"]
    for i, d in T.items():
        for m, p in d["pecas"].items(): L.append(f'\t{m} = {{ i = "{i}", k = {p["k"]}, t = {n(p["t"])}, g = {n(p["g"])}, c = {n(p["c"])}, pv = {n(p["pv"])}' + (f', pai = "{p["pai"]}"' if p["pai"] else "") + (", luz = true" if p["luz"] else "") + (f', neon = "{p["neon"]}"' if p["neon"] else "") + (f', forca = {p["forca"]}' if p["forca"] else "") + (f', reserva = {p["reserva"]}' if p["reserva"] else "") + " },")
    L.append("}, ITENS = {")
    for i, d in T.items(): L.append(f'\t{i} = {{ nome = {s(d["nome"])}, c = "{cat[d["cat"]][0]}", cat = {s(cat[d["cat"]][1])}, uso = "{d["uso"]}", estilo = {s(d["estilo"])}, frase = {s(d["frase"])}, tri = {d["tri"]}, p = {{ ' + ", ".join(f'"{m}"' for m in d["ordem"]) + " }, e = { " + ", ".join(f'{{ "{e[0]}", "{e[1]}", {n(e[2])}, {n(e[3])}, {n(e[4])}, {n(e[5])}' + (f', "{e[6]}"' if e[6] else "") + " }" for e in d["enc"]) + " } },")
    open(f"{A}/studio/Dados.luau", "w").write("\n".join(L) + "\n} }\n")
    json.dump({i: dict(nome=d["nome"], categoria=cat[d["cat"]][1], pasta=cat[d["cat"]][0], estilo=d["estilo"], frase=d["frase"], uso=d["uso"], triangulos=d["tri"], studs=[round(x, 2) for x in d["tamanho"]], pecas=d["ordem"], encaixes=sorted({e[1] for e in d["enc"]})) for i, d in T.items()}, open(f"{B}/catalogo.json", "w"), indent=1, ensure_ascii=False); print("gravado em", B)
