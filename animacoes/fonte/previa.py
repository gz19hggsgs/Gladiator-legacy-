"""Folhas de quadros e videos das animacoes, com os modelos reais. previa.py so junta o trabalho; quem desenha e previa/folha.mjs (three.js no Chromium)."""
import os, json, subprocess, numpy as np, tempfile
from motor import *; from arma import *
def quadro(c, i, rot=None):
    i = int(np.clip(i, 0, c.N - 1)); q = {"corpo": [np.round(np.concatenate([c.CF[n][1][i].ravel(), c.CF[n][0][i]]), 4).tolist() for n in NOMES_JS], "pecas": {}}
    if rot: q["rotulo"] = rot
    M = mundo(c, i); q["pecas"] = {n: np.round(np.concatenate([R.ravel(), p]), 4).tolist() for n, (p, R) in M.items()}; some = []
    if c.a and c.a.cat == 13 and c.a.un: u = c.a.un["E"]; P, A = c.arma["E"][0][i], c.arma["E"][1][i]; co = c.a.id + "Corda"; v = R0T(u, c.a.malha[co]); a, b = v[v[:, 1].argmax()], v[v[:, 1].argmin()]; nk = (a + b) / 2 + np.array([0, u.apoio[1] - (a + b)[1] / 2, c.puxa[i] * PUXA]); 
    if c.a and c.a.cat == 13 and c.puxa[i] > .02: q["fio"] = [np.round(P + A @ x, 3).tolist() for x in (a, b, nk)]; some.append(co)
    if c.a and c.a.cat == 13 and c.some is not None and c.some[i] > .5: some.append(c.a.id + "Flecha")
    q["some"] = some; return q
PUXA = 1.0
NOMES_JS = ["LowerTorso", "UpperTorso", "Head", "LeftUpperArm", "LeftLowerArm", "LeftHand", "LeftUpperLeg", "LeftLowerLeg", "LeftFoot", "RightUpperArm", "RightLowerArm", "RightHand", "RightUpperLeg", "RightLowerLeg", "RightFoot"]
def mundo(c, i):
    """Lugar de cada peca do equipamento no quadro i: {peca: (origem do modelo, giro)}."""
    r = {}
    if not c.a: return r
    if c.a.uso == "vestir":
        for peca, nome, *e in c.a.d["e"]:
            if nome != "Corpo": continue
            p, R = eix(*e[:4]); C, M = c.CF[e[4]]; Q = M[i] @ R.T; r[peca] = (C[i] - Q @ p, Q)
        for _ in range(4):
            for n in c.a.malha:
                if n not in r and PECAS[n].get("pai") in r: r[n] = r[PECAS[n]["pai"]]
        return r
    for m, u in c.a.un.items():
        P, A = c.arma[m][0][i], c.arma[m][1][i]; Q = A @ u.R.T; r[u.peca] = (P - Q @ u.p, Q)
        for n in u.pecas[1:]:
            o, R = r[PECAS[n]["pai"]] if PECAS[n]["pai"] in r else r[u.peca]; v = c.pecas.get(n)
            if v is not None: pv = np.array(PECAS[n]["pv"]); G = rx(v[i, 3]) @ ry(v[i, 4]) @ rz(v[i, 5]); R2 = R @ G; o = o + R @ (pv + v[i, :3]) - R2 @ pv; R = R2
            r[n] = (o, R)
    return r
def glb(id): return f"/r/equipamentos/biblioteca/{ITENS[id]['c']}/{id}/{id}.glb"
def neon(id): return {n: p["neon"] for n, p in PECAS.items() if p["i"] == id and p.get("neon")}
S = os.environ.get("S", "/tmp/claude-0/s/438595172566/scratchpad")
def roda(trab, nome="trab"):
    f = f"{S}/ver/{nome}_{os.getpid()}.json"; json.dump(trab, open(f, "w")); r = subprocess.run(["node", os.path.join(RAIZ, "animacoes/previa/folha.mjs"), f], env=dict(os.environ, MIN_JS=f"{S}/ver/folha.js"), capture_output=True, text=True, timeout=600); os.remove(f); print(r.stderr[-1500:], end="") if r.stderr else None
def tempos(c, n):      # os momentos que contam (chaves da arma e do peito) e mais alguns para completar
    e = sorted({round(t, 3) for k in ("p", "mD", "mE", "aD", "aE") for t, _ in c.ch.get(k, [])} | {t for _, t in c.ev}); r = []
    for t in e:
        if not r or t - r[-1] > c.dur / (n * 2.2): r.append(t)
    while len(r) > n: j = int(np.argmin(np.diff(r)[:-1])) + 1; r.pop(j)
    while len(r) < n: j = int(np.argmax(np.diff(r + [c.dur] if r[-1] < c.dur - .01 else r))); r.insert(j + 1, (r[j] + (r[j + 1] if j + 1 < len(r) else c.dur)) / 2)
    return r
def folha(id, clipes, arq, n=8, vistas=((-38, 10, 12.5, (0, 2.5, 0)),), w=230, h=250):
    """Uma linha por clipe."""
    qs = []
    for c in clipes: qs += [quadro(c, round(t * FPS), f"{c.nome} {t:.2f}" if j == 0 else f"{t:.2f}") for j, t in enumerate(tempos(c, n))]
    return dict(id=id, glb=glb(id), neon=neon(id), arq=arq, quadros=qs, vistas=[list(v) for v in vistas], cols=n)
