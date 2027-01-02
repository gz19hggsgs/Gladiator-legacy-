"""Todos os clipes de um equipamento."""
from fichas import *; import especiais; from arma import Arma
def clipes(id, so=None):
    a = Arma(id); F = FICHAS[id](a)
    if F.get("proprio"): a.coldre = F.get("coldre"); a.ficha = F; return a, pronto([c for c in F["proprio"](a, F) if so is None or c.nome in so or any(c.nome.startswith(x) for x in so if len(x) > 3)])
    a.coldre = F.get("coldre"); a.ficha = F; r = []; lib = getattr(GO, F.get("lib", "UMA")) if isinstance(F.get("lib", "UMA"), str) else F["lib"]; G, D, peso, rit = F["guarda"], F["descanso"], F["peso"], F.get("ritmo", 1); op = F.get("op", {})
    def quer(n): return so is None or n in so or any(n.startswith(x) for x in so if len(x) > 3)
    def gol(x): return com(lib[x]) if isinstance(x, str) else x
    if quer("equipar"): r.append(equipar(a, F, G))
    if quer("guardar"): r.append(equipar(a, F, G, True))
    if quer("descanso"): r.append(respira(a, "descanso", D, 3.2 + .1 * peso, .05, F.get("extra"), **op))
    if quer("guarda"): r.append(respira(a, "guarda", G, 1.5 + .12 * peso, .07, F.get("extra_guarda"), **op))
    if quer("andar"): r.append(anda(a, "andar", F["andar"], "andar", F.get("balanca", 1), peso, op))
    if quer("correr"): r.append(anda(a, "correr", F["correr"], "correr", F.get("balanca", 1), peso, op))
    if quer("saltar") or quer("cair") or quer("pousar"): r += [c for c in salto(a, F.get("salto", F["correr"]), peso, op) if quer(c.nome)]
    ini = None
    for i, x in enumerate(F["combo"]):
        c = golpe(a, f"leve{i + 1}", gol(x), F, G, peso, ini, rit * F.get("ritmos", [1] * 9)[i], op=op); c.golpe = x if isinstance(x, str) else ""; ini = c.passa
        if quer(c.nome): r.append(c)
    if quer("pesado"): r.append(golpe(a, "pesado", gol(F["pesado"]), F, G, peso, None, F.get("ritmo_pesado", 1), pesado=True, op=op))
    if quer("defesa"): r.append(respira(a, "defesa", F["defesa"], 1.3, .04, **F.get("op_defesa", op)))
    if quer("bloqueio"): r.append(bloqueio(a, F, F["defesa"]))
    if quer("contra"): r.append(golpe(a, "contra", com(gol(F["contra"]), fundo=gol(F["contra"]).get("fundo", 0) + .25), F, G, max(1, peso - .5), F["defesa"], .9 * rit, op=op))
    if quer("inspecionar"): r.append(inspecionar(a, F, F["inspecionar"]))
    for f in F.get("extras", []): r += [c for c in f(a, F) if quer(c.nome)]
    if F.get("depois"): [setattr(c, "depois", F["depois"]) for c in r if not hasattr(c, "depois")]
    return a, pronto(r)
def pronto(r):
    for c in r:
        if getattr(c, "chao", None) and "D" in c.a.un and c.a.cat != 19: no_chao(c)
        else: c.resolve()
        if getattr(c, "depois", None): c.depois(c)
    return r
if __name__ == "__main__":
    import sys, time, previa as PV
    for id in sys.argv[1].split(","):
        t = time.time(); so = sys.argv[2].split(",") if len(sys.argv) > 2 and sys.argv[2] != "-" else None; a, r = clipes(id, so); t2 = time.time()
        for c in r:
            m = c.medir(); av = []
            if m["atravessa"] > .12: av.append(f"ATRAVESSA {m['atravessa']:.2f} {m['quem']} em {m['t']:.2f}")
            if m["chao"] > .06: av.append(f"CHAO {m['chao']:.2f}")
            if max(c.erro.values(), default=0) > .03: av.append(f"MAO {({k: round(v, 2) for k, v in c.erro.items()})}")
            if max(c.ang.values()) > 105: av.append(f"punho {({k: round(v) for k, v in c.ang.items()})}")
            if max(c.rel.values()) > .03: av.append(f"pe {({k: round(v, 2) for k, v in c.rel.items()})}")
            if av: print(" ", id, c.nome, f"{c.dur:.2f}s", "; ".join(av))
        v = ((-38, 10, 13.5, (0, 2.6, 0)),) if "2" not in sys.argv[3:4] else ((-38, 10, 13.5, (0, 2.6, 0)), (150, 12, 13.5, (0, 2.6, 0)))
        PV.roda(dict(w=200, h=190, cols=10, vistas=[], folhas=[PV.folha(id, [c for c in r if so or c.nome not in ("guardar", "saltar", "cair", "pousar", "bloqueio", "mirar", "andar", "correr", "guarda", "descanso", "defesa") or (so is None and c.nome in ("correr", "descanso", "defesa"))], f"{PV.S}/ver/{id}.jpg", 10, v)]), id); print(id, len(r), "clipes", round(t2 - t, 1), "s", round(time.time() - t2, 1), "s fotos")
