"""Todos os clipes de um equipamento."""
import os, json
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
LIM = dict(atravessa=.13, chao=.06, mao=.05, pe=.03); GOLPE = dict(atravessa=.22, chao=.1, mao=.1, pe=.05)      # num golpe o quadro dura 1/60 s; parado, o defeito fica a vista
def falhas(c):
    """O que passou do limite: [(tipo, valor, limite, quem, tempo)]."""
    m = c.medir(); L = LIM if c.ciclo or c.nome in ("inspecionar", "exibir") else GOLPE; r = []
    lim = L["atravessa"] + (.18 if "UpperArm" in m["quem"] and L is GOLPE else 0)      # no golpe o cabo passa debaixo do braco
    if m["atravessa"] > lim: r.append(("ATRAV", m["atravessa"], lim, m["quem"].split("x")[-1], m["t"]))
    if m["chao"] > L["chao"]: r.append(("CHAO", m["chao"], L["chao"], "", 0))
    r += [("MAO", x, L["mao"], q, 0) for q, x in c.erro.items() if x > L["mao"]] + [("PE", x, L["pe"], q, 0) for q, x in c.rel.items() if x > L["pe"]]; return r
TENTA = [dict(liga=2.2), dict(folga=.1), dict(liga=1.5), dict(arranca=(0, 0, .45)), dict(arranca=(.45, 0, .2)), dict(arranca=(0, .45, .15)), dict(arranca=(-.45, .1, .3)), dict(arranca=(0, -.45, .3)), dict(liga=2.2, firme=.25), dict(liga=2.2, arranca=(.6, .3, .2)), dict(liga=2.2, arranca=(.2, 0, .8)), dict(liga=1.5, firme=.2, folga=.1), dict(liga=5., folga=.08), dict(liga=2.2, arranca=(-.6, 0, .6)), dict(liga=2.2, arranca=(.8, -.3, 0)), dict(voltas=80, liga=1.5, arranca=(0, .6, .6))]
AJ = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".ajustes"); os.makedirs(AJ, exist_ok=True)
def faz(c):
    if getattr(c, "chao", None) and "D" in c.a.un and c.a.cat != 19: no_chao(c)
    else: c.resolve()
    if getattr(c, "depois", None): c.depois(c)
def nota(f): return sum((v / l - 1) + .15 for _, v, l, _, _ in f)
def pronto(r):
    """Resolve cada clipe; quem passa do limite tenta outras saidas e fica com a melhor."""
    if not r: return r
    arq = os.path.join(AJ, r[0].a.id + ".json"); guarda = json.load(open(arq)) if os.path.exists(arq) else {}; mudou = False
    for c in r:
        if not c.a.un or c.a.uso == "vestir": faz(c); continue
        op0 = dict(c.op); ch0 = {k: list(v) for k, v in c.ch.items()}; ev0 = list(c.ev); melhor = (9e9, None); v = guarda.get(c.nome)
        for i in ([v] if v is not None else []) + [None] + [i for i in range(len(TENTA)) if i != v]:
            c.op = dict(op0, **(TENTA[i] if i is not None else {})); c.ch = {k: list(x) for k, x in ch0.items()}; c.ev = list(ev0); faz(c); n = nota(falhas(c))
            if n < melhor[0]: melhor = (n, i)
            if n == 0: break
        if melhor[0] > 0: i = melhor[1]; c.op = dict(op0, **(TENTA[i] if i is not None else {})); c.ch = {k: list(x) for k, x in ch0.items()}; c.ev = list(ev0); faz(c)
        if melhor[1] != v: guarda[c.nome] = melhor[1]; mudou = True
    for c in r:
        if c.a.un: c.amacia()
    if mudou: json.dump({k: v for k, v in guarda.items() if v is not None}, open(arq, "w"))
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
