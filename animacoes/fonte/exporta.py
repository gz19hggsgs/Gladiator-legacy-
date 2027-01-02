"""Grava as animacoes em animacoes/studio/Dados/<Id>.luau: poucas chaves por trilha, em base64. python3 exporta.py "todas|Id1 Id2" [pasta de provas]"""
import sys, base64, struct, random
from conjunto import *; from arma import *; import previa as PV; import multiprocessing as mp; import itens as IT
DEST = os.path.join(RAIZ, "animacoes/studio/Dados"); NJ = PV.NOMES_JS
def quat(R):      # matrizes -> quaternios, sem saltos de sinal
    t = np.stack([1 + R[:, 0, 0] + R[:, 1, 1] + R[:, 2, 2], 1 + R[:, 0, 0] - R[:, 1, 1] - R[:, 2, 2], 1 - R[:, 0, 0] + R[:, 1, 1] - R[:, 2, 2], 1 - R[:, 0, 0] - R[:, 1, 1] + R[:, 2, 2]], 1); k = t.argmax(1); q = np.zeros((len(R), 4)); s = np.sqrt(np.maximum(t[np.arange(len(R)), k], 1e-12)) * 2
    a, b, c = R[:, 2, 1] - R[:, 1, 2], R[:, 0, 2] - R[:, 2, 0], R[:, 1, 0] - R[:, 0, 1]; d, e, f = R[:, 0, 1] + R[:, 1, 0], R[:, 0, 2] + R[:, 2, 0], R[:, 1, 2] + R[:, 2, 1]
    for i, v in enumerate(((a, b, c, s * s / 4), (s * s / 4, d, e, a), (d, s * s / 4, f, b), (e, f, s * s / 4, c))): m = k == i; q[m] = (np.stack(v, 1) / s[:, None])[m]
    q /= np.linalg.norm(q, axis=1, keepdims=True); sg = np.sign((q[1:] * q[:-1]).sum(1)); sg[sg == 0] = 1; q[1:] *= np.cumprod(sg)[:, None]; return q
def menor3(q):      # quaternio em 6 bytes: guarda os tres menores; o maior sai da conta
    i = np.abs(q).argmax(1); n = np.arange(len(q)); q = q * np.sign(q[n, i])[:, None]; r = np.stack([np.delete(x, j) for x, j in zip(q, i)]); v = np.clip(np.round((r / np.sqrt(.5) * .5 + .5) * 32767), 0, 32767).astype(np.uint16); v[:, 0] |= ((i & 1) << 15).astype(np.uint16); v[:, 1] |= ((i >> 1) << 15).astype(np.uint16); return v.astype("<u2")
def poda(ts, V, tol, rot):
    """Guarda so as chaves necessarias: entre duas chaves a linha reta (ou o giro direto) erra menos que tol."""
    n = len(ts); k = [0]; i = 0
    def serve(i, j):
        if j - i < 2: return True
        u = ((ts[i + 1:j] - ts[i]) / (ts[j] - ts[i]))[:, None]; m = V[i] * (1 - u) + V[j] * u; r = V[i + 1:j]
        if not rot: return np.abs(m - r).max() < tol
        co = np.clip((V[i] * V[j]).sum(), -1, 1)
        if co < .3: return False      # mais de 145 graus: o jogo giraria pelo lado errado
        if co < .985: a = np.arccos(co); m = (V[i] * np.sin((1 - u) * a) + V[j] * np.sin(u * a)) / np.sin(a)
        else: m = m / np.linalg.norm(m, axis=1, keepdims=True)
        return 2 * np.arccos(np.clip(np.abs((m * r).sum(1)), 0, 1)).max() < tol
    while i < n - 1:
        p = 1
        while i + p < n and serve(i, i + p): p *= 2
        a, b = i + max(1, p // 2), min(n - 1, i + p)
        while a < b:
            m = (a + b + 1) // 2
            if serve(i, m): a = m
            else: b = m - 1
        k.append(a); i = a
    if len(k) == 2 and (np.abs(V[k[0]] - V[k[1]]).max() < 1e-4 or not rot and np.abs(V[k[0]] - V[k[1]]).max() < tol * .5): k = [0]
    return k
FINO = .7
def trilha(id, ts, V, tipo):      # tipo 1 giro, 2 lugar, 3 numero
    V = np.asarray(V, float)
    if tipo == 1: V = quat(V); tol = np.radians({5: .8, 11: .8, 8: .7, 14: .7}.get(id, .42) if id < 30 else FINO)
    elif tipo == 2: tol = .009 if id < 30 else .012
    else: V = V.reshape(-1, 1); tol = .004
    if tipo == 2 and np.abs(V).max() < 1e-3: return b""
    k = poda(ts, V, tol, tipo == 1); e = {1: 32767, 2: 1024, 3: 8192}[tipo]; q = menor3(V[k]) if tipo == 1 else np.clip(np.round(V[k] * e), -32767, 32767).astype("<i2"); return struct.pack("<BBH", id, tipo, len(k)) + np.round(ts[k] * 1000).astype("<u2").tobytes() + q.tobytes()
def pega_(a, m): u = a.un[m]; n = "PegadaDireita" if m == "D" else "PegadaEsquerda"; return eix(*next(e for p, b, *e in a.d["e"] if p == u.peca and b == n)[:4])
def num(x): x = round(float(x), 4); return str(int(x)) if x == int(x) else f"{x:.4f}".rstrip("0")
def lista(v): return "{" + ",".join(num(x) for x in np.ravel(v)) + "}"
def cf(p, R): return lista(np.concatenate([p, np.ravel(R)]))
def exporta(x):
    global FINO; id, provas = x; FINO = .35 if ITENS[id]["c"][:2] == "19" else .7; a, r = clipes(id); F = a.ficha; corpo = []; dados = b""; pecas = sorted({n for c in r for n in c.pecas}); amostras = []; maos_ = {m: pega_(a, m) for m in a.un}
    for c in r:
        ts = np.linspace(0, c.dur, c.N); J, raiz = c.relativo(); t = [trilha(i, ts, J[n], 1) for i, n in enumerate(NJ)] + [trilha(15, ts, raiz, 2)]
        for i, m in enumerate("DE"):
            L = {"D": "Right", "E": "Left"}[m]; hc, hr = c.CF[L + "Hand"]; g = hc + vz(hr, np.array([0, -.15, 0])); G = hr @ GR
            if m in a.un: P, A = c.arma[m]; u = a.un[m]; t += [trilha(16 + i, ts, vz(T(G), P - g), 2), trilha(18 + i, ts, T(G) @ A @ u.R.T @ maos_[m][1], 1), trilha(20 + i, ts, c.posse[m], 3)]
            elif a.un and c.w2[m].max() > .01: o = "E" if m == "D" else "D"; P, A = c.arma[o]; W = A @ a.un[o].R.T @ maos_[o][1]; t += [trilha(22 + i, ts, macio(c.w2[m]), 3), trilha(24 + i, ts, vz(T(W), g - P), 2)]
        if a.cat in (13, 14): t.append(trilha(26, ts, c.puxa, 3))
        for n, v in c.pecas.items(): i = pecas.index(n); G = rx(v[:, 3]) @ ry(v[:, 4]) @ rz(v[:, 5]); t += [trilha(30 + 2 * i, ts, v[:, :3], 2), trilha(31 + 2 * i, ts, G, 1)]
        t = [x for x in t if x]; ev = "{" + ",".join(f'{{"{n}",{num(x)}}}' for n, x in sorted(c.ev, key=lambda e: e[1])) + "}"; su = ",".join(f'{{"{p}",{num(max(0, x))},{num(min(99, y))}}}' for p, x, y in c.sumiu if y > 0)
        corpo.append(f'{{n="{c.nome}",d={num(c.dur)}' + (",c=true" if c.ciclo else "") + (f",a={num(c.avanca)}" if hasattr(c, "avanca") else "") + (f',m="{c.magia}"' if isinstance(getattr(c, "magia", None), str) else "") + f",e={ev}" + (f",s={{{su}}}" if su else "") + f",b={len(dados)}}}"); dados += struct.pack("<B", len(t)) + b"".join(t)
        if provas:
            rapido = sum(np.linalg.norm(np.diff(c.CF[n][1], axis=0), axis=(1, 2)) for n in ("RightHand", "LeftHand")); pior = np.argsort(-rapido)[:3]      # os quadros mais rapidos sao onde a conversao mais erra
            for i in sorted({0, c.N // 3, c.N // 2, int(c.N * .8), c.N - 1} | {int(x) for x in pior} | {min(c.N - 1, int(x) + 1) for x in pior}):
                M = PV.mundo(c, i); amostras.append(dict(n=c.nome, t=round(float(ts[i]), 5), corpo=[np.round(np.concatenate([c.CF[n][0][i], c.CF[n][1][i].ravel()]), 4).tolist() for n in NJ], pecas={n: np.round(np.concatenate([p, R.ravel()]), 4).tolist() for n, (p, R) in M.items()}, some=[n for n, x, y in c.sumiu if x <= ts[i] < y]))
    mao = []
    for m in a.un:
        cold = ""
        if a.coldre and m in a.coldre: onde, pc, R = a.coldre[m]; cold = f',coldre={{"{onde}",{cf(pc, R @ a.un[m].R.T @ maos_[m][1])}}}'
        mao.append(f'{m}={{peca="{a.un[m].peca}",pegada="{"PegadaDireita" if m == "D" else "PegadaEsquerda"}"{cold}}}')
    uma = a.uso == "segurar" and list(a.un) == ["D"] and a.cat in (1, 7, 12) and not any(c.w2["E"].max() > .3 for c in r)      # da para usar escudo na outra mao
    fio = ""
    if a.cat in (13, 14): u = next(iter(a.un.values())); w = lambda x: lista(u.p + u.R @ x); p, q, n0 = PV.corda3(a, 0.); _, _, n1 = PV.corda3(a, 1.); fio = f',fio={{peca="{id}Corda",a={w(p)},b={w(q)},m0={w(n0)},m1={w(n1)},pv={lista(PECAS[u.peca]["pv"])},arco={"true" if a.cat == 13 else "false"}}}'
    for c in r:
        f = falhas(c) if a.un else []
        if f: print("  LIMITE", id, c.nome, [(x[0], round(float(x[1]), 2), x[3], x[4]) for x in f], flush=True)
    comb = sum(c.nome.startswith("leve") for c in r); b64 = base64.b64encode(dados).decode()
    open(f"{DEST}/{id}.luau", "w").write(f'--!nocheck\n-- Gerado por animacoes/fonte/exporta.py. Nao edite a mao.\nreturn {{ id = "{id}", cat = {a.cat}, uso = "{a.uso}"{", uma = true" if uma else ""}, peso = {num(F["peso"])}, combo = {comb}, mao = {{{",".join(mao)}}}{fio}, pecas = {{{",".join(chr(34) + n + chr(34) for n in pecas)}}},\nclipes = {{\n\t' + ",\n\t".join(corpo) + f'\n}},\nb = "{b64}" }}\n')
    if provas: json.dump(amostras, open(f"{provas}/{id}.json", "w"))
    return id, a.cat, a.uso + ("+" if uma else ""), F["peso"], comb, [(c.nome, c.dur, c.ciclo) for c in r], len(b64)
if __name__ == "__main__":
    ids = list(FICHAS) if sys.argv[1] == "todas" else sys.argv[1].split(); pr = sys.argv[2] if len(sys.argv) > 2 else None; os.makedirs(DEST, exist_ok=True); pr and os.makedirs(pr, exist_ok=True)
    with mp.Pool(4) as p: R = p.map(exporta, [(i, pr) for i in ids], chunksize=1)
    if sys.argv[1] == "todas":
        L = [f'\t{i} = {{ cat = {cat}, uso = "{uso.strip("+")}"{", uma = true" if "+" in uso else ""}, peso = {num(peso)}, combo = {comb}, clipes = {{ ' + ", ".join(f'{{ "{n}", {num(d)}{", true" if c else ""} }}' for n, d, c in cl) + " } }," for i, cat, uso, peso, comb, cl, _ in R]
        open(os.path.join(RAIZ, "animacoes/studio/Indice.luau"), "w").write("--!nocheck\n-- Gerado por animacoes/fonte/exporta.py: quais animacoes cada equipamento tem { nome, segundos, repete }. uma = aceita escudo na outra mao.\nreturn {\n" + "\n".join(L) + "\n}\n")
    s = [x[-1] for x in R]; print(len(R), "itens", sum(len(x[5]) for x in R), "clipes", f"total {sum(s) / 1e6:.2f} MB, maior {max(s) / 1e3:.0f} KB ({R[int(np.argmax(s))][0]})")
