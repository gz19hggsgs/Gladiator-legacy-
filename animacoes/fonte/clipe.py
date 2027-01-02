"""Um clipe: chaves escritas pela coreografia -> corpo e arma em cada quadro, ja com as maos no cabo, os pes no chao e nada se atravessando."""
import numpy as np
from motor import *
ZERO = {"q": (0,) * 6, "p": (0,) * 3, "pe": (-.5, 0, 0, 8, 0), "pd": (.5, 0, 0, 8, 0), "cD": (0,), "cE": (0,), "wE": (0,), "wD": (0,), "ap": (0,) * 3, "gD": (0,) * 6, "gE": (0,) * 6, "posse": (1,), "posseE": (1,), "puxa": (0,), "fD": (0,), "fE": (0,), "calma": (1,)}
# hD/hE = mao sem arma: lugar da palma no peito (direita, cima, frente) + giro em relacao ao antebraco (x, y, z)
SOLTA = {"hD": (1.5, -1.35, .15, 0, 0, 0), "hE": (-1.5, -1.35, .15, 0, 0, 0)}
def V3(x): x = np.asarray(x, float); return np.stack([x[..., 0], x[..., 1], -x[..., 2]], -1)      # (direita, cima, frente) -> Roblox
def unico(v):      # duas chaves no mesmo instante: vale a ultima escrita
    r = []
    for t, x in sorted(v, key=lambda c: c[0]):
        if r and t - r[-1][0] < 2e-3: r[-1] = (r[-1][0], x)
        else: r.append((t, x))
    return r
FIRME = {13: 25., 14: 120., 20: 12., 16: 20.}      # armas que nao podem perder a direcao ao desviar do corpo
class Clipe:
    def __init__(s, arma, nome, dur, ciclo=False, **o):
        s.a, s.nome, s.dur, s.ciclo, s.ch, s.ev, s.op, s.pc, s.sumiu = arma, nome, dur, ciclo, {}, [], o, {}, []
    def k(s, t, **c):
        for n, v in c.items():
            if isinstance(v, np.ndarray) and v.shape == (3, 3): s.ch.setdefault(n, []).append((t, v)); continue
            v = tuple(v) if isinstance(v, (tuple, list, np.ndarray)) else (v,)
            if n in ("q", "pe", "pd"): v = v + tuple(ZERO[n])[len(v):]
            elif n in ("p", "c", "aD", "aE", "gD", "gE", "hD", "hE"): v = v + (0,) * ({"p": 3, "c": 3, "aD": 3, "aE": 3}.get(n, 6) - len(v))
            s.ch.setdefault(n, []).append((t, v))
        return s
    def peca(s, nome, t, pos=(0, 0, 0), rot=(0, 0, 0)): s.pc.setdefault(nome, []).append((t, tuple(pos) + tuple(rot))); return s      # peca solta da arma, em volta do proprio pivo
    def some(s, peca, t0, t1): s.sumiu.append((peca, t0, t1)); return s      # peca invisivel entre dois instantes
    def marca(s, nome, t): s.ev.append((nome, t)); return s
    def resolve(s):
        N = max(2, int(round(s.dur * FPS)) + 1); ts = np.arange(N) / FPS; ts[-1] = min(ts[-1], s.dur); ts = np.linspace(0, s.dur, N); ch = {n: unico(v) for n, v in s.ch.items()}; cic = s.ciclo
        if cic:
            for n, v in ch.items():
                if v[-1][0] < s.dur - 1e-6: v.append((s.dur, v[0][1]))      # no ciclo, a ultima chave e a primeira
        def num(n, ad=0.):
            v = ch.get(n) or [(0, ZERO.get(n) or SOLTA[n])]; tt = ts + ad
            if cic and len(v) > 1: tt = np.mod(tt - v[0][0], v[-1][0] - v[0][0]) + v[0][0]
            return canal(v, tt, ciclo=cic)
        q, p = num("q"), num("p"); Rq = giro(q[:, 3], q[:, 4], q[:, 5]); Rp = giro(p[:, 0], p[:, 1], p[:, 2]); pos = np.stack([q[:, 0], q[:, 1], -q[:, 2]], 1)
        def Rpem(t): v = canal(ch.get("p") or [(0, ZERO["p"])], np.array([t]), ciclo=cic); return giro(v[:, 0], v[:, 1], v[:, 2])[0]
        # cabeca: olha para a frente ate onde o pescoco alcanca
        if "c" in ch: c = num("c")
        else: c = np.stack([np.clip(p[:, 0] * .25, p[:, 0] - 70, p[:, 0] + 70), p[:, 1] * .35, p[:, 2] * .3], 1)
        Rc = giro(c[:, 0], c[:, 1], c[:, 2])
        # pes
        pes = {}
        for n, l in (("pe", -1), ("pd", 1)):
            v = ch.get(n) or [(0, ZERO[n])]; t = np.array([x[0] for x in v]); V = np.array([x[1] for x in v], float); tt = ts.copy()
            if cic and s.op.get("anda"): f = canal(v, tt, ciclo=True)
            elif len(v) == 1: f = np.repeat(V, N, 0)
            else:
                i = np.clip(np.searchsorted(t, tt, "right") - 1, 0, len(t) - 2); u = np.clip((tt - t[i]) / np.maximum(t[i + 1] - t[i], 1e-6), 0, 1); w = macio(u)[:, None]; f = V[i] * (1 - w) + V[i + 1] * w; d = np.linalg.norm((V[i + 1] - V[i])[:, :2], axis=1); f[:, 2] += np.where(d > .02, np.minimum(.42, .06 + .22 * d), 0) * np.sin(np.pi * u) ** 1.0 * (V[i][:, 2] < .01) * (V[i + 1][:, 2] < .01)
            s_ = l; yaw = f[:, 3] * s_; R = ry(-yaw) @ rx(-f[:, 4]); bico = np.array([0, -.156, -.5]); calc = np.array([0, -.156, .5]); ap = np.where(f[:, 4:5] >= 0, bico, calc); chao = np.stack([f[:, 0], f[:, 2], -f[:, 1]], 1); base = chao + np.array([0, .156, 0]) + vz(ry(-yaw), ap); cen = base - vz(R, ap); pes[l] = (cen, R, cen + R[:, :, 1] * .106, f[:, 2])
        LT = np.array([0, ALTO - 1 + .2002, 0]) + pos; quad = {l: None for l in (-1, 1)}
        LT = LT - vz(Rq, np.array([0, .2002, 0])) + np.array([0, .2002, 0])      # gira em volta da junta do quadril
        for _ in range(3):      # o quadril desce se um pe apoiado nao alcanca
            falta = np.zeros(N); leva = np.zeros((N, 3))
            for l in (-1, 1): H = LT + vz(Rq, np.array([l * .4979, -.2002, 0])); d = pes[l][2] - H; h = np.hypot(d[:, 0], d[:, 2]); leva += d * np.array([1, 0, 1]) * (np.maximum(0, h - 1.5) / np.maximum(h, 1e-6))[:, None] * .8
            if np.abs(leva).max() > 1e-4: LT = LT + espalha(leva, nucleo(N, 4., cic))
            for l in (-1, 1):
                H = LT + vz(Rq, np.array([l * .4979, -.2002, 0])); d = pes[l][2] - H; h = np.hypot(d[:, 0], d[:, 2]); maxy = pes[l][2][:, 1] + np.sqrt(np.maximum((COXA + CANELA) ** 2 * .985 - h ** 2, .2)); falta = np.maximum(falta, H[:, 1] - maxy)
            f = np.maximum(falta, 0)[:, None]; f = np.maximum(f, suaveciclo(f, 2.5) if cic else suave(f, 2.5)); LT = LT - np.array([0, 1., 0]) * f
        for _ in range(4):      # cintura
            Pc = LT + vz(Rq, C0["UpperTorso"]) - vz(Rp, C1["UpperTorso"])
        CF = {"LowerTorso": (LT, Rq), "UpperTorso": (Pc, Rp), "Head": (Pc + vz(Rp, C0["Head"]) - vz(Rc, C1["Head"]), Rc)}; rel = s.rel = {}
        for l, L in ((-1, "Left"), (1, "Right")):
            H = LT + vz(Rq, np.array([l * .4979, -.2002, 0])); fr = norma(vz(Rq, np.array([0, 0, -1.])) * .5 + vz(pes[l][1], np.array([0, 0, -1.])) * .7 + np.array([0, .0, -.05])); a, b, K = perna(H, pes[l][2], fr); CF[L + "UpperLeg"] = (H - vz(a, C1[L + "UpperLeg"]), a); CF[L + "LowerLeg"] = (K - vz(b, C1[L + "LowerLeg"]), b); A = K + vz(b, np.array([0, -CANELA, 0])); CF[L + "Foot"] = (A - vz(pes[l][1], C1[L + "Foot"]), pes[l][1]); rel["pe" + L] = float(np.linalg.norm(A - pes[l][2], axis=1).max())
        # armas: lugar e giro presos ao peito
        un = s.a.un if s.a else {}; G, ANG = {}, {}
        for m, u in un.items():
            pm = num("m" + m) if "m" + m in ch else np.repeat([[1.2 if m == "D" else -1.2, -.6, .9]], N, 0); av = [(t, v if isinstance(v, np.ndarray) else T(Rpem(t)) @ mira(*v)) for t, v in ch.get("a" + m, [(0, (0, 45, 0))])]
            if s.a.cat in (16, 20): av = [(t, v if isinstance(v, np.ndarray) else T(Rpem(t)) @ giro(v[0], -v[1], v[2])) for t, v in ch.get("a" + m, [(0, (0, 0, 0))])]
            tt = ts
            if cic: av[-1] = (av[-1][0], av[0][1]) if av[-1][0] >= s.dur - 1e-6 and len(av) > 1 else av[-1]
            Ra = canal(av, tt, rot=True, ciclo=cic); g = num("g" + m); Roff = rx(g[:, 3]) @ ry(g[:, 4]) @ rz(g[:, 5]); G[m] = [Pc + vz(Rp, V3(pm)), Rp @ Ra, V3(g[:, :3]), Roff]
        hm = {"D": num("hD"), "E": num("hE")}; livre = {m: num("f" + m)[:, 0] for m in "DE"}; w2 = {"D": num("wD")[:, 0], "E": num("wE")[:, 0]}; ap = num("ap"); cot = {"D": num("cD")[:, 0], "E": num("cE")[:, 0]}; posse = {"D": num("posse")[:, 0], "E": num("posseE")[:, 0] if "posseE" in ch else num("posse")[:, 0]}; L_ = {"D": ("Right", 1), "E": ("Left", -1)}
        s.puxa = num("puxa")[:, 0]; cold = s.a.coldre if s.a and getattr(s.a, "coldre", None) else {}
        corr = {m: [np.zeros((N, 3)), np.zeros((N, 3))] for m in un}; cm = {m: np.zeros((N, 3)) for m in "DE"}; parado = cic and not s.op.get("anda"); W2_ = np.ones((N, N)) if parado else nucleo(N, 2.5, cic); Ef = {m: None for m in "DE"}; arma = {}; folga = s.op.get("folga", .05); voltas = s.op.get("voltas", 32)
        pega = [(m, parte, canal(pk, ts), canal([(t, (w,)) for t, w in wk], ts)) for m, parte, pk, wk in getattr(s, "agarra", [])]      # mao presa a um ponto de outra parte do corpo
        def maos():
            r = {}
            for m in "DE":
                L, l = L_[m]; S = Pc + vz(Rp, np.array([l * .9716, .5975, 0])); u = un.get(m)
                h = hm[m]; alvo = Pc + vz(Rp, V3(h[:, :3]) + cm[m])
                for m_, parte, pk, wk in pega:
                    if m_ == m and parte in CF: alvo = alvo * (1 - wk) + (CF[parte][0] + vz(CF[parte][1], pk)) * wk
                fb = norma(alvo - (CF[L + "LowerArm"][0] + vz(CF[L + "LowerArm"][1], C1[L + "LowerArm"]) if L + "LowerArm" in CF else S)); solto = None
                def livre_():      # mao sem arma: segue o antebraco com um giro proprio
                    Rl = CF[L + "LowerArm"][1] if L + "LowerArm" in CF else Rp; return alvo, Rl @ rx(h[:, 3]) @ ry(h[:, 4]) @ rz(h[:, 5])
                if u is not None:
                    P, A = G[m][0] + corr[m][0], rv(corr[m][1]) @ G[m][1]; arma[m] = (P, A); Rh = A @ T(u.B) @ T(GR)
                    if livre[m].max() > 0: pl, Rl = livre_(); w = macio(livre[m])[:, None]; r[m] = (P * (1 - w) + pl * w, rv(vr(Rl @ T(Rh)) * w) @ Rh)
                    else: r[m] = (P, Rh)
                else:
                    pl, Rl = livre_(); w = w2[m]
                    if w.max() > 0 and un:
                        o = "E" if m == "D" else "D"; uo = un[o]; P, A = (G[o][0] + corr[o][0], rv(corr[o][1]) @ G[o][1]); ponto = P + vz(A, (uo.apoio if uo.apoio is not None else np.zeros(3)) + ap + s.corda()); d_ = A[:, :, 1]; d = d_ * s.op.get("polegar", 1); ponto = ponto + d_ * s.k2[m][:, None]; e = norma(ponto - S) + norma(vz(Rp, np.array([-l * .25, -.15, -.5]))) * .35; e = norma(e - (e * d).sum(1, keepdims=True) * d); y, z = -e, -d; Ra = np.stack([np.cross(y, z), y, z], -1); w = macio(w)[:, None]; r[m] = (pl * (1 - w) + ponto * w, rv(vr(Ra @ T(Rl)) * w) @ Rl)
                    else: r[m] = (pl, Rl)
            return r
        def bracos(H):
            dv = {}
            for m in "DE":
                L, l = L_[m]; S = Pc + vz(Rp, np.array([l * .9716, .5975, 0])); g, Rh = H[m]; W = g + Rh[:, :, 1] * PALMA; D = np.linalg.norm(W - S, axis=1); exc = np.maximum(0, D - (ALC - .02)) - np.maximum(0, .75 - D); dv[m] = -norma(W - S) * exc[:, None]; W2 = S + norma(W - S) * np.clip(D, .6, ALC - .01)[:, None]; a, b = braco(S, W2, Rp, l, cot[m]); E = S + vz(a, np.array([l * COT[0], COT[1], 0])); b2, ang = torce(b, Rh); CF[L + "UpperArm"] = (S - vz(a, C1[L + "UpperArm"]), a); CF[L + "LowerArm"] = (E - vz(b2, C1[L + "LowerArm"]), b2); P = E + vz(b2, np.array([0, -ANTE, 0])); CF[L + "Hand"] = (P - vz(Rh, C1[L + "Hand"]), Rh); ANG[m] = ang
            return dv
        s.k2 = {m: np.zeros(N) for m in "DE"}; mem = {}
        for _ in range(3): bracos(maos())
        CAIXAS = ["Head", "UpperTorso", "LowerTorso", "LeftUpperLeg", "RightUpperLeg", "LeftLowerLeg", "RightLowerLeg"]; livres = s.op.get("ignora", ())
        B, Lq = (np.ones((N, 1)), np.zeros((1, 1))) if parado else curvas(N, s.op.get("liga", 3.2), cic); x = {m: np.zeros((B.shape[1], 6)) for m in un}; WT = np.ones((N, N)) if parado else nucleo(N, 5., cic); pior = {m: 0. for m in un}; melhor = None
        pts_ = {m: np.concatenate([u.pts[n] for n in u.pecas if n not in s.pc and not any(n.startswith(u.peca + y) for y in s.op.get("sem", ()))]) for m, u in un.items()}; canto = np.array([[a, b, c_] for a in (-.42, 0, .42) for b in (-.1, .45) for c_ in (-.42, 0, .42)])
        def duas():
            for m in "DE":
                o = "E" if m == "D" else "D"
                if m not in un and o in un and w2[m].max() > 0: P = G[o][0] + corr[o][0]; A = rv(corr[o][1]) @ G[o][1]; S = Pc + vz(Rp, np.array([L_[m][1] * .9716, .5975, 0])); s.k2[m] = s.segunda_mao(m, un[o], P, A, ap, S, Rp, CF, w2[m], parado, cic, G[o][2][:, 1])
        def contatos():
            """Forcas de todos os contatos no estado atual, e a nota dele (quanto menor, melhor)."""
            H = maos(); dv = bracos(H); dentro = {}; nota = 0.; AB = {}
            for m in "DE":      # a mao nao entra no tronco
                g, Rh = H[m]; L, l = L_[m]; X = g[:, None] + canto @ T(Rh); tot = np.zeros((N, 3))
                for n in ("Head", "UpperTorso", "LowerTorso", L + "UpperLeg"): c, M = CF[n]; v = caixa(X, M, c, TAM[n] * np.array([.94, .96, .9])); j = np.linalg.norm(v, axis=-1).argmax(1); vm = v[np.arange(N), j]; tot = np.where(np.linalg.norm(vm, axis=1, keepdims=True) > np.linalg.norm(tot, axis=1, keepdims=True), vm, tot)
                dentro[m] = tot
            for m, u in un.items():
                if livre[m].min() >= 1: continue
                P, A = arma[m]; pts = pts_[m]; d = np.linalg.norm(pts, axis=1); o = "E" if m == "D" else "D"; L, l = L_[m]; LO = L_[o][0]; Roff, po = G[m][3], G[m][2]; r = (pts @ T(Roff) + po[:, None]) @ T(A); X = P[:, None] + r; on = posse[m] > .98; AA = np.zeros((N, 6, 6)); bb = np.zeros((N, 6)); pg = 0.
                lista = [(n, folga, d < .42) for n in CAIXAS if n not in livres] + [(L + "UpperArm", 0., d < 1.05)]
                if o in un or w2[o].max() < .5: lista += [(LO + "UpperArm", .02, d < .42), (LO + "LowerArm", .02, d < .42), (LO + "Hand", .0, d < .42)]
                def soma(prof, n, r_, w):      # prof (N,K), normal (N,3)
                    n = np.broadcast_to(n[:, None] if n.ndim == 2 else n, r_.shape); J = np.concatenate([n, np.cross(r_, n)], -1); q = (prof > 0) * w; Jw = J * q[..., None]; AA[:] += T(Jw) @ J; bb[:] += (Jw * prof[..., None]).sum(1)
                for n, f, longe in lista:
                    if s.a.cat == 14 and n in ("UpperTorso", L + "UpperArm"): longe = longe | (pts[:, 1] < -.3)
                    c, M = CF[n]; z = saida(X, M, c, TAM[n], f, WT, VIES.get(n, (1., 1., 2.2, 2.2, 1.25, 1.)), np.broadcast_to(longe[None], X.shape[:2]) | ~on[:, None], mem.setdefault((m, n), {}))
                    if z is not None: prof, nn, pen = z; nota += (pen ** 2).sum() + pen.max() ** 2 * 4; pg = max(pg, float(pen.max() - f)); q = np.maximum(1, (prof > 0).sum(1, keepdims=True)) ** .5; soma(prof, nn, r, 1. / q)
                if not s.op.get("chao"): prof = np.where(on[:, None], np.maximum(0, .04 - X[..., 1]), 0); z = prof.max(1); nota += (z ** 2).sum() + z.max() ** 2 * 4; pg = max(pg, float(z.max())); q = np.maximum(1, (prof > 0).sum(1, keepdims=True)) ** .5; soma(prof, np.broadcast_to(np.array([0, 1., 0]), (N, 3)), r, 1. / q)
                for m2 in "DE":      # a arma acompanha o braco que nao alcanca
                    ww = (1 - macio(livre[m])) * 3 if m2 == m else (macio(w2[m2]) * 2 if m2 not in un else None)
                    if ww is None: continue
                    rg = H[m2][0] - P
                    for v, k_ in ((dv[m2], 1.), (dentro[m2] * .6, .5)): q = np.linalg.norm(v, axis=1); nn = v / np.maximum(q, 1e-9)[:, None]; z = q * ww * k_; nota += (z ** 2).sum() + z.max() ** 2 * 4; soma(q[:, None], nn, rg[:, None], (ww * k_)[:, None])
                nota += .002 * float((corr[m][0] ** 2).sum()) + .003 * s.op.get("firme", FIRME.get(s.a.cat, 1.)) * float((corr[m][1] ** 2).sum()); AB[m] = (AA, bb); pior[m] = pg
            for m in "DE":
                peso = np.ones(N) if m in un else w2[m]
                if m not in un or livre[m].max() > 0: cm[m] += espalha(vz(T(Rp), (dv[m] * .8 + dentro[m] * .5) * (1 - peso if m not in un else livre[m])[:, None]), W2_) * .7
            return nota, AB
        def poe(y):
            for m in un: z = B @ y[m]; corr[m][0], corr[m][1] = z[:, :3].copy(), z[:, 3:].copy()
        melhor = (1e18, None, None); freio = .25; ar = s.op.get("arranca")
        if ar is not None:      # outro ponto de partida, para achar outra saida
            for m in un: x[m][:, :3] = vz(Rp, V3(np.array(ar[:3], float) * (1 if m == "D" else np.array([-1, 1, 1])))).mean(0) if parado else np.linalg.lstsq(B, vz(Rp, np.repeat(V3(np.array(ar[:3], float) * (1 if m == "D" else np.array([-1, 1, 1])))[None], N, 0)), rcond=None)[0]
            poe(x)
        for volta in range(voltas):
            if volta % 3 == 0: duas()
            nota, AB = contatos()
            if nota < melhor[0]: melhor = (nota, {m: v.copy() for m, v in x.items()}, AB); freio = max(.02, freio * .55)
            else: freio = min(40., freio * 2.6)
            if nota < 1e-3 and volta > 4: break
            x = {m: melhor[1][m] + resolve_contatos(B, Lq, melhor[1][m], *melhor[2][m], .0015, .004, freio, s.op.get("firme", FIRME.get(s.a.cat, 1.))) if m in melhor[2] else x[m] for m in un}; poe(x)
        if melhor[1] is not None: x = melhor[1]; poe(x)
        duas(); H = maos(); bracos(H)
        for m in un: L = L_[m][0]; c_, M = CF[L + "Hand"]; corr[m][0] += (c_ + vz(M, np.array([0, -.15, 0])) - H[m][0]) * (1 - macio(livre[m]))[:, None]
        duas(); H = maos(); bracos(H); s.nota = melhor[0]; s.voltas = volta
        # guardada no corpo, saindo para a mao
        s.ts, s.N, s.CF, s.Rp, s.Pc = ts, N, CF, Rp, Pc; s.arma, s.desvio, s.posse = {}, {}, {}
        for m, u in un.items():
            P, A = arma[m]; A = A @ G[m][3]; P = P + vz(arma[m][1], G[m][2])
            if m in cold and posse[m].min() < 1:
                onde, pc, Rcold = cold[m]; c, M = CF[onde]; w = macio(posse[m])[:, None]; Q, B = c + vz(M, pc), M @ Rcold; P = Q * (1 - w) + P * w; A = rv(vr(A @ T(B)) * w) @ B
            s.arma[m] = (P, A); s.posse[m] = posse[m]; hc, hr = CF[L_[m][0] + "Hand"]; base = hr @ GR @ u.B; g = hc + vz(hr, np.array([0, -.15, 0])); s.desvio[m] = (vz(T(base), P - g), T(base) @ A)      # arma em relacao a mao
        s.pecas = {n: canal(unico(v + ([(s.dur, v[0][1])] if cic and sorted(v)[-1][0] < s.dur - 1e-6 else [])), ts, ciclo=cic) for n, v in s.pc.items()}; s.w2 = w2; s.ap = ap
        s.erro = {m: float((np.linalg.norm(H[m][0] - (CF[L_[m][0] + "Hand"][0] + vz(CF[L_[m][0] + "Hand"][1], np.array([0, -.15, 0]))), axis=1) * ((livre[m] < .02) if m in un else (w2[m] > .98))).max()) for m in "DE" if m in un or w2[m].max() > 0}; s.ang = {m: float(a.max()) for m, a in ANG.items()}; return s
    def corda(s):      # quanto a corda do arco veio para tras, no eixo do arco
        return s.puxa[:, None] * np.array([0, 0, PUXA]) if s.a and s.a.cat == 13 else 0.
    def segunda_mao(s, m, uo, P, A, ap, S, Rp, CF, w, parado, cic, go):
        """Onde a segunda mao segura em cada quadro: perto do lugar pedido, ao alcance do braco e fora do tronco."""
        if s.a.cat in (13, 14): return np.zeros(len(P))
        y0 = (uo.apoio[1] if uo.apoio is not None else 0) + ap[:, 1]; lim = s.op.get("cabo") or ((uo.lo[1] + .32, -.5) if uo.apoio is not None else (0, 0))
        if lim[1] <= lim[0]: return np.zeros(len(P))
        ys = np.linspace(lim[0], lim[1], max(2, int((lim[1] - lim[0]) / .07) + 1)); base = P + vz(A, (uo.apoio if uo.apoio is not None else np.zeros(3)) * np.array([1, 0, 1]) + ap * np.array([1, 0, 1])); X = base[:, None] + A[:, None, :, 1] * ys[None, :, None]; D = np.linalg.norm(X - S[:, None], axis=-1)
        custo = 30 * np.maximum(0, D - (ALC + .1)) ** 2 + 12 * np.maximum(0, .95 - D) ** 2 + .25 * (ys[None] - y0[:, None]) ** 2
        for n in ("UpperTorso", "LowerTorso"): custo += 14 * (np.linalg.norm(caixa(X, CF[n][1], CF[n][0], TAM[n], .2), axis=-1)) ** 2
        custo = custo + 40 * np.maximum(0, uo.lo[1] + .32 + go[:, None] - ys[None]) ** 2; custo = custo * np.maximum(w, .02)[:, None]
        if parado: return np.repeat(ys[custo.sum(0).argmin()], len(P)) - y0
        k = ys[desliza(custo, .6)][:, None]; k = suaveciclo(k, 2.5) if cic else suave(k, 2.5); return k[:, 0] - y0
    def medir(s):
        """Confere o resultado pronto: quanto a arma ainda entra no corpo e no chao, e quanto os pes escorregam."""
        r = {"atravessa": 0., "quem": "", "t": 0., "chao": 0.}; un = s.a.un if s.a else {}
        for m, u in un.items():
            P, A = s.arma[m]; L, o = ("Right", "E") if m == "D" else ("Left", "D"); LO = "Left" if m == "D" else "Right"; pts = np.concatenate([u.pts[n] for n in u.pecas if n not in s.pc and not any(n.startswith(u.peca + x) for x in s.op.get("sem", ()))]); d = np.linalg.norm(pts, axis=1); X = P[:, None] + pts @ T(A); ok = s.posse[m] > .98
            for n in NOMES:
                if n in (L + "Hand", L + "LowerArm") or (n.startswith(LO) and ("Arm" in n or "Hand" in n) and (s.w2[o].max() > .3)) or n in s.op.get("ignora", ()): continue
                c, M = s.CF[n]; v = np.linalg.norm(caixa(X, M, c, TAM[n]), axis=-1); v[:, d < (1.05 if n == L + "UpperArm" else .42)] = 0; v[:, (pts[:, 1] < -.3) & (s.a.cat == 14 and n in ("UpperTorso", L + "UpperArm"))] = 0; v[~ok] = 0
                if v.max() > r["atravessa"]: i = v.max(1).argmax(); r.update(atravessa=float(v.max()), quem=f"{u.peca}x{n}", t=float(s.ts[i]))
            r["chao"] = max(r["chao"], float(-(X[ok][..., 1]).min()) if ok.any() else 0.)
        return r
    def amacia(s, lim=.5):
        """Tira trancos dos bracos: onde a mao muda de velocidade de um quadro para o outro, alisa as tres juntas em volta."""
        for m, L in (("D", "Right"), ("E", "Left")):
            ns = [L + x for x in ("UpperArm", "LowerArm", "Hand")]
            for sig in (1.3, 2., 2.8):
                p = s.CF[ns[2]][0]; a = np.linalg.norm(np.diff(p, 2, axis=0), axis=1); pior = np.where(a > lim)[0] + 1
                if not len(pior) or s.ciclo: break
                n = np.arange(len(p)); d = np.abs(n[:, None] - pior[None]).min(1); w = 1 - macio((d - 1.5) / (3.2 * sig)); J = [T(s.CF[PAI[x]][1]) @ s.CF[x][1] for x in ns]; hp, hr = s.CF[ns[2]]; W = np.exp(-.5 * ((n[:, None] - n[None]) / np.maximum(sig * w, 1e-3)[:, None]) ** 2); W /= W.sum(1, keepdims=True)
                for x, M in zip(ns, J):
                    M = np.einsum("ij,jkl->ikl", W, M); u, _, v = np.linalg.svd(M); M = np.where((w > 0)[:, None, None], u @ v, J[ns.index(x)]); P0, R0 = s.CF[PAI[x]]; R = R0 @ M; s.CF[x] = (P0 + vz(R0, C0[x]) - vz(R, C1[x]), R)
                np_, nr = s.CF[ns[2]]; g = s.posse[m][:, None] if m in s.a.un else None
                if g is not None: q, A = s.arma[m]; D = nr @ T(hr); nq = np_ + vz(D, q - hp); nA = D @ A; f = g > .5; s.arma[m] = (np.where(f, nq, q), np.where(f[..., None], nA, A))
    def relativo(s):
        """Giros das juntas (Transform do Motor6D) e a subida do quadril."""
        J = {}
        for n in NOMES:
            M = s.CF[n][1]; J[n] = M if PAI[n] == "HumanoidRootPart" else T(s.CF[PAI[n]][1]) @ M
        raiz = s.CF["LowerTorso"][0] + vz(s.CF["LowerTorso"][1], C1["LowerTorso"]) - np.array([0, ALTO - 1, 0]); return J, raiz
