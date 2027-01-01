"""Confere os GLB das cidades e monta modelos/cidades/<Cidade>/<Familia>, com catalogo e o script montar-cidades.luau.
uso: python organizar_cidades.py            (so confere)        python organizar_cidades.py --mover   (confere e organiza)
Procura: textura, UV, normais, vertices invalidos, triangulos sem area, peso, base no chao e faces sobrepostas no mesmo plano (piscam no jogo)."""
import os, sys, json, shutil, re, numpy as np
from concurrent.futures import ProcessPoolExecutor
from lerglb import ler
from montagens import M
A = os.path.dirname(os.path.abspath(__file__)); B = f"{A}/cidades"
CID = ("Valdora", "Ironhold", "Silverbrook", "Stonehaven", "Eldoria", "Ravenwood")
F = {f"{c.lower()}_{t}": (c, c + n) for c in CID for t, n in (("casas", "Casas"), ("urbano", "Urbano"))} | {"comum_carga": ("Comum", "ComumCarga"), "comum_praca": ("Comum", "ComumPraca"), "comum_caminho": ("Comum", "ComumCaminho")}
NEON = dict(Valdora="#ffc978", Ironhold="#ff8f3c", Silverbrook="#ffdca0", Stonehaven="#ffb04a", Eldoria="#7fe6e0", Ravenwood="#c9a8ff", Comum="#ffb65a")
# colisao: caixa | casco | precisa (vao por onde se passa) | poste (coluna fina no pivo) | nenhuma
REGRA = ((r"Placa$|Amuletos|Escudos|Varal|Pinaculo", "nenhuma"), (r"Poste$|Estandarte|PlacaDirecao|LanternaPedra|Braseiro|VasoArvore", "poste"), (r"Portao$|Oficina|Arcada|Ponte$|Telheiro|Portico|Varanda|ArcoFlorido|Sacada|Circulo|Barraca|Canal|Pulpito|Santuario|Arcobotante|Guindaste|CaminhoCurva|Cercado|Fornalha", "precisa"), (r"Terreo|Andar|Muralha$|Cerca$|Caixote$|CaixoteFruta|FenoFardo|PortaoFolha|PortaoGrade|CaminhoReto|Cocho|Canteiro|QuadroAvisos|MesaTaverna|Lenha", "caixa"))
LUZ = r"Poste|Fogueira|Braseiro|Fornalha|Oficina|Cadinho|LanternaPedra|Santuario|Altar|Obelisco|EstatuaHeroi|Portao$|EldoriaFonte|MuralhaTorre"
# efeito por peca: (regex, efeito, onde) onde = topo | luz | centro
EFE = ((r"(Valdora|Silverbrook|Stonehaven)Chamine$", "FumacaChamine", "topo"), (r"IronholdChamine$", "FumacaDeForja", "topo"), (r"RavenwoodRespiro$", "FumacaLilas", "topo"), (r"IronholdFornalha$|IronholdCadinho$|IronholdOficina$", "FagulhasDeForja", "luz"), (r"Fogueira$|Braseiro$", "FogoVivo", "luz"), (r"(Eldoria)(Fonte|Obelisco|Altar|Torre|Poste)$", "PoArcano", "luz"), (r"Ravenwood(Poste|LanternaPedra|Santuario|Fonte)$", "LuzDeEspirito", "luz"), (r"(Valdora|Silverbrook)Fonte$", "RespingoDeFonte", "centro"))
LIM = 9500
def col(n): return next((k for r, k in REGRA if re.search(r, n)), "casco")
def pisca(v, i, tampa=False, eps=.012, minimo=.8):
    """Area de faces quase no mesmo plano, mesma direcao e sobrepostas, que aparecem por fora (studs2)."""
    a, b, c = (v[i[:, k]] for k in range(3)); n = np.cross(b - a, c - a); ar = np.linalg.norm(n, axis=1); ok = ar > .08; T = np.stack([a, b, c], 1)[ok]; n = n[ok] / ar[ok, None]; d = (n * T[:, 0]).sum(1); q = np.round(n * 40).astype(int); o = np.lexsort((d, q[:, 2], q[:, 1], q[:, 0])); q, d, T, n = q[o], d[o], T[o], n[o]; achou = []
    for s in range(1, 60):
        m = (q[s:] == q[:-s]).all(1) & (np.abs(d[s:] - d[:-s]) < eps); I = np.where(m)[0]
        if not len(I): break
        for x in I:
            P, Q = T[x], T[x + s]
            if (P.max(0) < Q.min(0) - 1e-4).any() or (Q.max(0) < P.min(0) - 1e-4).any(): continue
            e = np.abs(n[x]).argmax(); ax = [k for k in range(3) if k != e]; S = [tuple(p) for p in P[:, ax]]; C = Q[:, ax]; C = C if (C[1][0] - C[0][0]) * (C[2][1] - C[0][1]) - (C[1][1] - C[0][1]) * (C[2][0] - C[0][0]) > 0 else C[::-1]
            for k in range(3):        # recorta P por Q
                p0, p1 = C[k], C[(k + 1) % 3]; L = lambda p: (p1[0] - p0[0]) * (p[1] - p0[1]) - (p1[1] - p0[1]) * (p[0] - p0[0]); N = []
                for u, w in zip(S, S[1:] + S[:1]):
                    lu, lw = L(u), L(w)
                    if lu >= 0: N.append(u)
                    if lu * lw < 0: t = lu / (lu - lw); N.append((u[0] + (w[0] - u[0]) * t, u[1] + (w[1] - u[1]) * t))
                S = N
                if len(S) < 3: break
            if len(S) < 3: continue
            z = np.array(S); area = abs(np.dot(z[:, 0], np.roll(z[:, 1], -1)) - np.dot(z[:, 1], np.roll(z[:, 0], -1))) / 2 / max(abs(n[x][e]), .1)
            if area > .04: ce = np.zeros(3); ce[ax] = z.mean(0); ce[e] = (d[x] - (n[x][ax] * ce[ax]).sum()) / n[x][e]; achou.append((area, ce, n[x]))
    if not achou: return 0, None
    A0, E1, E2 = T[:, 0], T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]; tot, onde = 0, {}
    for area, ce, no in sorted(achou, key=lambda t: -t[0])[:160]:      # so conta o que se ve: raio para fora
        if no[1] < -.9 and ce[1] < .1 or tampa and no[1] > .9 and ce[1] > v[:, 1].max() - .9: continue      # apoiado no chao ou coberto pela peca de cima
        o_ = ce - no * .02; h = np.cross(no, E2); de = (E1 * h).sum(1); k = np.abs(de) > 1e-9; f = np.where(k, 1 / np.where(k, de, 1), 0); s_ = o_ - A0; u = f * (s_ * h).sum(1); q_ = np.cross(s_, E1); w = f * (q_ @ no); t = f * (E2 * q_).sum(1)
        if (k & (u > 0) & (w > 0) & (u + w < 1) & (t > 0) & (t < .5) & (n @ no < -.1)).any(): continue
        tot += area; onde[tuple(round(float(k), 1) for k in (ce[0], -ce[2], ce[1]))] = round(float(area), 2)
    return (round(float(tot), 2), sorted(onde.items(), key=lambda t: -t[1])[:4]) if tot > minimo else (0, None)
def familia(m):
    c_, nome = F[m]; d = f"{A}/saida/{m}"; D = f"{B}/{c_}/{nome}"; d = d if os.path.exists(f"{d}/modelo.glb") else None; g = f"{d}/modelo.glb" if d else f"{D}/{nome}.glb"
    if not os.path.exists(g): return m, None, [], []
    r, im, j = ler(g); P, ruim, pis = {}, [], []; L = {q["nome"]: q for q in r}
    if len(im) < 2: ruim.append(f"{m}: so {len(im)} textura(s)")
    for q in r:
        n, t, ce = q["nome"], q["hi"] - q["lo"], (q["hi"] + q["lo"]) / 2; luz = n.endswith("Luz"); cid = next((c for c in CID if n.startswith(c)), "Comum")
        for bom, msg in ((q["uv"], "sem UV"), (q["normal"], "sem normal"), (q["finito"], "vertice invalido"), (q["tri"] <= LIM, f"{q['tri']} triangulos"), (q["degenerado"] <= q["tri"] * .01, f"{q['degenerado']} triangulos sem area"), (q["rot"] in (None, [0, 0, 0, 1]), "no girado"), (max(t) < 200, "grande demais")):
            if not bom: ruim.append(f"{n}: {msg}")
        p = dict(f=nome, c=cid, t=t, o=q["no"] - ce, ce=ce, tri=q["tri"], k="nenhuma" if luz else col(n))
        if luz: p["neon"] = NEON[cid]
        else:
            a, onde = pisca(q["v"] - q["no"], q["i"], bool(re.search("Terreo|Andar|Oficina|Arcada", n))); pis += [(a, n, onde)] if a else []; l, h = q["lo"] - q["no"], q["hi"] - q["no"]; lz = L.get(n + "Luz"); foco = ((lz["lo"] + lz["hi"]) / 2 - q["no"]) if lz is not None else None
            if lz is not None and re.search(LUZ, n): p["luz"] = foco
            e = next(((ef, on) for rg, ef, on in EFE if re.search(rg, n)), None)
            if e and not (e[1] == "luz" and foco is None): p["ef"] = (e[0], np.array([(l[0] + h[0]) / 2, h[1] - .2, (l[2] + h[2]) / 2]) if e[1] == "topo" else foco if e[1] == "luz" else np.array([0, h[1] * .42, 0]))
        P[n] = p
    if "--mover" in sys.argv and d:
        os.makedirs(D, exist_ok=True); shutil.rmtree(f"{D}/texturas", ignore_errors=True); shutil.copytree(f"{d}/texturas", f"{D}/texturas")
        for x in ("glb", "fbx", "blend"):
            if os.path.exists(f"{d}/modelo.{x}"): shutil.copy(f"{d}/modelo.{x}", f"{D}/{nome}.{x}")
            else: ruim.append(f"{m}: falta modelo.{x}")
        for x in ("relatorio.json", "variacoes.jpg"): shutil.copy(f"{d}/{x}", D)
    return m, P, ruim, pis
if __name__ == "__main__":
    so = [a for a in sys.argv[1:] if not a.startswith("--")] or list(F); dados, ruim, pis, falta = {}, [], [], []
    with ProcessPoolExecutor(4) as ex:
        for m, P, r, z in ex.map(familia, so): dados.update(P or {}); ruim += r; pis += z; falta += [] if P else [m]
    pecas = {n: p for n, p in dados.items() if not n.endswith("Luz")}
    if len(so) == len(F): ruim += [f"montagem {k}: nao existe {x[0]}" for k, v in M.items() for x in v if x[0] not in pecas]
    print(f"{len(so) - len(falta)} familias, {len(pecas)} pecas, {sum(p['tri'] for p in dados.values())} triangulos somados, {len(M)} montagens; faltam: {falta or 'nenhuma'}"); print("problemas:", *(ruim or ["nenhum"]), sep="\n  ")
    print("faces que piscam (studs2, peca, onde x y z):", *([f"{a:7.2f} {n} {o}" for a, n, o in sorted(pis, reverse=True, key=lambda t: t[0])[:45]] or ["nenhuma"]), sep="\n  ")
    if "--mover" in sys.argv and len(so) == len(F) and not falta:
        V = lambda a: "{" + ",".join(f"{x:.3f}".rstrip("0").rstrip(".") if abs(x) > .0005 else "0" for x in a) + "}"
        L = "\n".join(f'\t{n} = {{ f = "{p["f"]}", c = "{p["c"]}", t = {V(p["t"])}, o = {V(p["o"])}, m = {V(p["ce"])}, k = "{p["k"]}"' + (f', neon = "{p["neon"]}"' if "neon" in p else "") + (f', luz = {V(p["luz"])}' if "luz" in p else "") + (f', ef = {{"{p["ef"][0]}", {V(p["ef"][1])}}}' if "ef" in p else "") + " }," for n, p in sorted(dados.items()))
        K = "\n".join(f'\t{n} = {{ ' + ", ".join(f'{{"{x[0]}",{",".join(f"{y:g}" for y in x[1:])}}}' for x in v) + " }," for n, v in M.items())
        open(f"{B}/montar-cidades.luau", "w").write(open(f"{A}/montar-cidades.modelo.luau").read().replace("--DADOS--", L).replace("--MONTAGENS--", K))
        cat = {n: dict(cidade=p["c"], familia=p["f"], triangulos=p["tri"] + dados.get(n + "Luz", {}).get("tri", 0), studs=[round(float(x), 1) for x in p["t"]], colisao=p["k"], brilho=n + "Luz" in dados, **({"efeito": p["ef"][0]} if "ef" in p else {})) for n, p in sorted(pecas.items())}
        json.dump(dict(pecas=cat, montagens={k: dict(pecas=[list(x) for x in v], triangulos=sum(cat[x[0]]["triangulos"] for x in v)) for k, v in M.items()}), open(f"{B}/catalogo.json", "w"), indent=1, ensure_ascii=False); print("organizado em", B)
