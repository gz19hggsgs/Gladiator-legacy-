"""Mede todos os clipes de varias armas em paralelo, sem fotos. python3 mede.py "Id1 Id2|todas" [clipes|-] [tudo]"""
import sys, time, multiprocessing as mp
from conjunto import *
LIM = dict(atravessa=.13, chao=.06, mao=.05, pe=.03); GOLPE = dict(atravessa=.22, chao=.1, mao=.1, pe=.05)      # num golpe o quadro dura 1/60 s; parado, o defeito fica a vista
def avisos(c):
    m = c.medir(); av = []; LIM = globals()["LIM"] if c.ciclo or c.nome == "inspecionar" else GOLPE
    lim = LIM["atravessa"] + (.18 if "UpperArm" in m["quem"] and LIM is GOLPE else 0)      # no golpe o cabo passa debaixo do braco
    if m["atravessa"] > lim: av.append(f"ATRAV {m['atravessa']:.2f} {m['quem'].split('x')[-1]}@{m['t']:.2f}")
    if m["chao"] > LIM["chao"]: av.append(f"CHAO {m['chao']:.2f}")
    v = {k: round(x, 2) for k, x in c.erro.items() if x > LIM["mao"]}
    if v: av.append(f"MAO {v}")
    v = {k: round(x, 2) for k, x in c.rel.items() if x > LIM["pe"]}
    if v: av.append(f"PE {v}")
    return av, m
def um(a):
    id, so = a; t = time.time()
    try: arma, r = clipes(id, so)
    except Exception as e:
        import traceback; return id, 0, [(id, "ERRO", 0, [" | ".join(x.strip()[:150] for x in traceback.format_exc().strip().split("\n")[-3:])])], time.time() - t
    ruins = []
    for c in r:
        av, _ = avisos(c)
        if av: ruins.append((id, c.nome, c.dur, av))
    return id, len(r), ruins, time.time() - t
def todas(ids, so=None, n=4):
    with mp.Pool(n) as p: return p.map(um, [(i, so) for i in ids], chunksize=1)
if __name__ == "__main__":
    ids = list(FICHAS) if sys.argv[1] == "todas" else sys.argv[1].split(); so = sys.argv[2].split(",") if len(sys.argv) > 2 and sys.argv[2] != "-" else None; t = time.time(); tot = ruim = 0
    for id, n, r, s in todas(ids, so):
        tot += n; ruim += len(r); print(f"{id} {n} clipes, {len(r)} a corrigir ({s:.1f}s)")
        for _, nome, d, av in r: print(f"    {nome} {d:.2f}s", "; ".join(av))
    print(f"TOTAL {tot} clipes, {ruim} a corrigir, {time.time() - t:.0f}s")
