"""Mede todos os clipes de varias armas em paralelo, sem fotos. python3 mede.py "Id1 Id2|todas" [clipes|-] [tudo]"""
import sys, time, multiprocessing as mp
from conjunto import *
def avisos(c):
    return [f"{t} {v:.2f} {q}" + (f"@{s:.2f}" if t == "ATRAV" else "") for t, v, _, q, s in falhas(c)], None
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
