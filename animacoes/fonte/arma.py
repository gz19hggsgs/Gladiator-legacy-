"""Le o equipamento de verdade (o .glb da biblioteca) e monta as unidades que as maos seguram."""
import os, sys, json, re, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(os.path.dirname(AQ)); sys.path[:0] = [os.path.join(RAIZ, "modelos"), os.path.join(RAIZ, "equipamentos")]
from lerglb import ler
from motor import *
import itens as IT
# relacao entre a mao e a arma: como a mao fica quando a arma esta em pe e virada para a frente
RH = {"besta": rx(90.), "escudo": np.array([[0., -1, 0], [0, 0, -1], [1, 0, 0]]), "livro": np.array([[0., 0, 1], [1, 0, 0], [0, 1, 0]])}
def _dados():
    f = os.path.join(AQ, ".dados.json")
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(RAIZ + "/equipamentos/studio/Dados.luau"):
        import subprocess; subprocess.run(["/opt/ferramentas/bin/lune", "run", os.path.join(AQ, "dados.luau"), RAIZ + "/equipamentos/studio/Dados", f], check=True)
    return json.load(open(f))
DADOS = _dados(); ITENS, PECAS = DADOS["ITENS"], DADOS["PECAS"]
def eix(p, X, Y, Z): return np.array(p, float), np.array([X, Y, Z], float).T
class Unid:
    """Um objeto na mao: pecas, ponto do punho, pontos da malha no eixo da arma (+Y lamina, -Z fio)."""
class Arma:
    def __init__(s, id):
        s.id = id; d = s.d = ITENS[id]; s.cat = int(d["c"][:2]); s.nome = d["nome"]; s.un = {}; s.uso = d["uso"]
        r, _, _ = ler(f"{RAIZ}/equipamentos/biblioteca/{d['c']}/{id}/{id}.glb"); s.malha = {q["nome"]: np.stack([-q["v"][:, 0], q["v"][:, 1], -q["v"][:, 2]], 1) for q in r}
        if s.uso != "segurar": return
        for peca, nome, *e in d["e"]:
            if nome not in ("PegadaDireita", "PegadaEsquerda"): continue
            m = "D" if nome == "PegadaDireita" else "E"; outra = next((u for u in s.un.values() if u.peca == peca), None); p, R = eix(*e[:4])
            if outra: outra.apoio = R0T(outra, p); continue
            u = Unid(); u.peca, u.mao, u.p, u.R, u.apoio = peca, m, p, R, None; u.B = np.eye(3)
            if s.cat == 14: u.B = T(GR) @ T(RH["besta"]) @ W0
            if s.cat == 20: u.R = np.eye(3); u.B = T(GR) @ T(RH["escudo"])
            if s.cat == 16: u.R = np.eye(3); u.B = T(GR) @ T(RH["livro"])
            s.un[m] = u
        for u in s.un.values():      # apoios que o modelo nao marca: no da corda, guarda-mao da besta, cabo do cajado
            if s.cat == 13: u.apoio = R0T(u, next(np.array(e[0], float) for a_, b_, *e in d["e"] if b_ == "Flecha")) * np.array([0, 1, 1])
            if s.cat == 14: u.apoio = np.array([0, 1.05, .1])
            if s.cat == 15: u.apoio = np.array([0, -1.2, 0])
        for u in s.un.values():
            u.pecas = [u.peca]
            for _ in range(8): u.pecas += [n for n in s.malha if PECAS[n].get("pai") in u.pecas and n not in u.pecas]
            u.pts = {n: R0T(u, ralo(s.malha[n])) for n in u.pecas}; todos = np.concatenate([R0T(u, s.malha[n]) for n in u.pecas]); u.lo, u.hi = todos.min(0), todos.max(0)
    def ponto(s, peca, nome):      # encaixe (posicao) no eixo da unidade
        for a, b, *e in s.d["e"]:
            if b == nome and (peca is None or a == peca): u = next(u for u in s.un.values() if a in u.pecas); return R0T(u, np.array(e[0], float))
def R0T(u, p): return (np.asarray(p, float) - u.p) @ u.R
def ralo(v, n=150):      # poucos pontos bem espalhados, sempre com os extremos
    lo, hi = v.min(0), v.max(0); c = max((hi - lo).max() / 22, .05)
    while True:
        k = np.unique(np.round((v - lo) / c).astype(int), axis=0, return_index=True)[1]
        if len(k) <= n: break
        c *= 1.15
    ext = [v[:, i].argmin() for i in range(3)] + [v[:, i].argmax() for i in range(3)]; return v[np.unique(np.concatenate([k, ext]))]
