"""Confere os GLB exportados e monta modelos/biblioteca por categoria, com catalogo e o script preparar.luau.
uso: python organizar.py            (so confere)        python organizar.py --mover   (confere e organiza)"""
import os, sys, json, shutil, math, numpy as np
from lerglb import ler
A = os.path.dirname(os.path.abspath(__file__)); B = f"{A}/biblioteca"
# familia: (pasta, nome, escala no jogo, colisao, limite de triangulos por peca)
F = {"carvalho": ("01-arvores", "Carvalhos", 2.2, "tronco", 2500), "pinheiro": ("01-arvores", "Pinheiros", 2.6, "tronco", 2500), "betula": ("01-arvores", "Betulas", 2.4, "tronco", 2500), "salgueiro": ("01-arvores", "Salgueiros", 2.4, "tronco", 2600), "bordo": ("01-arvores", "Bordos", 2.1, "tronco", 2500), "lunaria": ("01-arvores", "Lunarias", 2.2, "tronco", 2600), "seca": ("01-arvores", "ArvoresSecas", 2.3, "tronco", 2500),
     "arbusto": ("02-arbustos-e-flores", "Arbustos", 1.6, "nenhuma", 1100), "relva": ("02-arbustos-e-flores", "Relvas", 1.3, "nenhuma", 450), "flor": ("02-arbustos-e-flores", "Flores", 1.3, "nenhuma", 500), "samambaia": ("02-arbustos-e-flores", "Samambaias", 1.5, "nenhuma", 1400),
     "cogumelo": ("03-cogumelos-e-fantasia", "Cogumelos", 1.5, "nenhuma", 1100), "fantasia": ("03-cogumelos-e-fantasia", "PlantasFantasia", 1.5, "nenhuma", 1000), "luminosa": ("04-luminosas", "PlantasLuminosas", 1.3, "nenhuma", 1100), "rocha": ("05-rochas", "Rochas", 1.8, "solida", 800), "penhasco": ("05-rochas", "Penhascos", 1.6, "solida", 1800),
     "tronco": ("06-troncos-e-raizes", "Troncos", 2.0, "solida", 1100), "raiz": ("06-troncos-e-raizes", "RaizesExpostas", 1.8, "solida", 1700), "aquatica": ("07-agua-e-margem", "PlantasAquaticas", 1.6, "nenhuma", 700), "caverna": ("08-cavernas", "Cavernas", 1.8, "solida", 1500), "cachoeira": ("09-cachoeiras", "PedrasDeCachoeira", 1.8, "solida", 1900)}
NEON = {"FlorLuaLuz": "#c3a8ff", "TapeteDeEstrelasLuz": "#c3a8ff", "CristalLilasLuz": "#c3a8ff"}
SOLTA = {"CogumeloGigante": "solida", "FetoArvore": "tronco", "PedrasDeMargem": "solida", "RaizPendente": "nenhuma", "GalhosA": "nenhuma", "GalhosB": "nenhuma", "CristalCiano": "solida"}
dados, ruim, faltam, tot = {}, [], [], 0
for m, (cat, nome, esc, col, lim) in F.items():
    d = f"{A}/saida/{m}"; d = d if os.path.exists(f"{d}/modelo.glb") else None; c = f"{d}/modelo.glb" if d else f"{B}/{cat}/{nome}/{nome}.glb"
    if not os.path.exists(c): faltam.append(m); continue
    r, im, j = ler(c); rel = json.load(open(f"{d}/relatorio.json" if d else f"{B}/{cat}/{nome}/relatorio.json")); P = {}
    if len(im) < 2: ruim.append(f"{m}: so {len(im)} textura(s)")
    if len(j["materials"]) > 1 + sum(1 for q in r if q["nome"].endswith("Luz")): ruim.append(f"{m}: materiais demais {len(j['materials'])}")
    for q in r:
        v, n = q["v"], q["nome"]; t = q["hi"] - q["lo"]; ce = (q["hi"] + q["lo"]) / 2; tot += q["tri"]
        for bom, msg in ((q["uv"], "sem UV"), (q["normal"], "sem normal"), (q["finito"], "vertice invalido"), (q["tri"] <= lim, f"{q['tri']} triangulos, limite {lim}"), (max(t) * esc < 2048, "maior que 2048 studs"), (q["degenerado"] <= q["tri"] * .01, f"{q['degenerado']} triangulos sem area"), (q["rot"] in (None, [0, 0, 0, 1]), "no girado")):
            if not bom: ruim.append(f"{n}: {msg}")
        k = SOLTA.get(n, col); p = dict(f=nome, c=cat, t=t, o=q["no"] - ce, tri=q["tri"], e=esc, k=k)
        if n.endswith("Luz"): p["neon"] = NEON.get(n, "#7fe6e0"); p["k"] = "nenhuma"
        elif k == "tronco":
            h = v[:, 1] - q["no"][1]; H = h.max(); w = v[(h > .075 * H) & (h < .19 * H)][:, [0, 2]]; w = w[np.linalg.norm(w - q["no"][[0, 2]], axis=1) < .22 * H]; z = np.median(w, 0) if len(w) else q["no"][[0, 2]]; p["col"] = (*(z - ce[[0, 2]]), float(min(np.percentile(np.linalg.norm(w - z, axis=1), 35), .065 * H)) if len(w) else .5, min(.42 * H, 6.))
        P[n] = p
    dados.update(P)
    if "--mover" in sys.argv and d:
        D = f"{B}/{cat}/{nome}"; os.makedirs(D, exist_ok=True); shutil.rmtree(f"{D}/texturas", ignore_errors=True); shutil.copytree(f"{d}/texturas", f"{D}/texturas")
        for x in ("glb", "fbx", "blend"): shutil.copy(f"{d}/modelo.{x}", f"{D}/{nome}.{x}")
        for x in ("montar.luau", "relatorio.json", "variacoes.jpg"): shutil.copy(f"{d}/{x}", D)
pecas = {n: p for n, p in dados.items() if not n.endswith("Luz")}
print(f"{len(F) - len(faltam)} familias, {len(pecas)} pecas, {tot} triangulos somados; faltam: {faltam or 'nenhuma'}"); print("problemas:", *(ruim or ["nenhum"]), sep="\n  ")
if "--mover" in sys.argv:
    V = lambda a: "{" + ",".join(f"{x:.3f}".rstrip("0").rstrip(".") for x in a) + "}"
    L = "\n".join(f'\t{n} = {{ f = "{p["f"]}", c = "{p["c"]}", e = {p["e"]}, t = {V(p["t"])}, o = {V(p["o"])}, k = "{p["k"]}"' + (f', neon = "{p["neon"]}"' if "neon" in p else "") + (f', col = {V(p["col"])}' if "col" in p else "") + " }," for n, p in sorted(dados.items()))
    open(f"{B}/preparar.luau", "w").write(open(f"{A}/preparar.modelo.luau").read().replace("--DADOS--", L)); json.dump({n: dict(familia=p["f"], categoria=p["c"], triangulos=p["tri"] + dados.get(n + "Luz", {}).get("tri", 0), escala=p["e"], studs_no_jogo=[round(float(x) * p["e"], 1) for x in p["t"]], colisao=p["k"], brilho=n + "Luz" in dados) for n, p in sorted(pecas.items())}, open(f"{B}/catalogo.json", "w"), indent=1, ensure_ascii=False)
