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
class Clipe:
    def __init__(s, arma, nome, dur, ciclo=False, **o):
        s.a, s.nome, s.dur, s.ciclo, s.ch, s.ev, s.op, s.pc = arma, nome, dur, ciclo, {}, [], o, {}
    def k(s, t, **c):
        for n, v in c.items():
            if isinstance(v, np.ndarray) and v.shape == (3, 3): s.ch.setdefault(n, []).append((t, v)); continue
            v = tuple(v) if isinstance(v, (tuple, list, np.ndarray)) else (v,)
            if n in ("q", "pe", "pd"): v = v + tuple(ZERO[n])[len(v):]
            elif n in ("p", "c", "aD", "aE", "gD", "gE", "hD", "hE"): v = v + (0,) * ({"p": 3, "c": 3, "aD": 3, "aE": 3}.get(n, 6) - len(v))
            s.ch.setdefault(n, []).append((t, v))
        return s
    def peca(s, nome, t, pos=(0, 0, 0), rot=(0, 0, 0)): s.pc.setdefault(nome, []).append((t, tuple(pos) + tuple(rot))); return s      # peca solta da arma, em volta do proprio pivo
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
            falta = np.zeros(N)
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
            pm = num("m" + m) if "m" + m in ch else np.repeat([[1.2 if m == "D" else -1.2, -.6, .9]], N, 0); av = [(t, v if isinstance(v, np.ndarray) else T(Rpem(t)) @ lam(*v)) for t, v in ch.get("a" + m, [(0, (0, 45, 0))])]
            if s.a.cat in (16, 20): av = [(t, v if isinstance(v, np.ndarray) else T(Rpem(t)) @ giro(v[0], -v[1], v[2])) for t, v in ch.get("a" + m, [(0, (0, 0, 0))])]
            tt = ts
            if cic: av[-1] = (av[-1][0], av[0][1]) if av[-1][0] >= s.dur - 1e-6 and len(av) > 1 else av[-1]
            Ra = canal(av, tt, rot=True, ciclo=cic); g = num("g" + m); Roff = rx(g[:, 3]) @ ry(g[:, 4]) @ rz(g[:, 5]); G[m] = [Pc + vz(Rp, V3(pm)), Rp @ Ra, V3(g[:, :3]), Roff]
        hm = {"D": num("hD"), "E": num("hE")}; livre = {m: num("f" + m)[:, 0] for m in "DE"}; w2 = {"D": num("wD")[:, 0], "E": num("wE")[:, 0]}; ap = num("ap"); cot = {"D": num("cD")[:, 0], "E": num("cE")[:, 0]}; posse = {"D": num("posse")[:, 0], "E": num("posseE")[:, 0] if "posseE" in ch else num("posse")[:, 0]}; L_ = {"D": ("Right", 1), "E": ("Left", -1)}
        cold = s.a.coldre if s.a and getattr(s.a, "coldre", None) else {}
        corr = {m: [np.zeros((N, 3)), np.zeros((N, 3))] for m in un}; cm = {m: np.zeros((N, 3)) for m in "DE"}; parado = cic and not s.op.get("anda"); liso = (lambda x, k: np.repeat((x * (np.linalg.norm(x, axis=1, keepdims=True) > 1e-6)).sum(0, keepdims=True) / max(1, (np.linalg.norm(x, axis=1) > 1e-6).sum()), len(x), 0)) if parado else (lambda x, k: suaveciclo(x, k)) if cic else suave; cru = 0. if parado else .1; Ef = {m: None for m in "DE"}; arma = {}; folga = s.op.get("folga", .05); voltas = s.op.get("voltas", 18)
        def maos():
            r = {}
            for m in "DE":
                L, l = L_[m]; S = Pc + vz(Rp, np.array([l * .9716, .5975, 0])); u = un.get(m)
                h = hm[m]; alvo = Pc + vz(Rp, V3(h[:, :3]) + cm[m]); fb = norma(alvo - (CF[L + "LowerArm"][0] + vz(CF[L + "LowerArm"][1], C1[L + "LowerArm"]) if L + "LowerArm" in CF else S)); solto = None
                def livre_():      # mao sem arma: segue o antebraco com um giro proprio
                    Rl = CF[L + "LowerArm"][1] if L + "LowerArm" in CF else Rp; return alvo, Rl @ rx(h[:, 3]) @ ry(h[:, 4]) @ rz(h[:, 5])
                if u is not None:
                    P, A = G[m][0] + corr[m][0], rv(corr[m][1]) @ G[m][1]; arma[m] = (P, A); Rh = A @ T(u.B) @ T(GR)
                    if livre[m].max() > 0: pl, Rl = livre_(); w = macio(livre[m])[:, None]; r[m] = (P * (1 - w) + pl * w, rv(vr(Rl @ T(Rh)) * w) @ Rh)
                    else: r[m] = (P, Rh)
                else:
                    pl, Rl = livre_(); w = w2[m]
                    if w.max() > 0 and un:
                        o = "E" if m == "D" else "D"; uo = un[o]; P, A = (G[o][0] + corr[o][0], rv(corr[o][1]) @ G[o][1]); ponto = P + vz(A, (uo.apoio if uo.apoio is not None else np.zeros(3)) + ap); d = A[:, :, 1] * s.op.get("polegar", 1); ponto = s.corre_cabo(ponto, A[:, :, 1], S, s.op.get("corre", .5)); e = norma(ponto - S) + norma(vz(Rp, np.array([-l * .25, -.15, -.5]))) * .35; e = norma(e - (e * d).sum(1, keepdims=True) * d); y, z = -e, -d; Ra = np.stack([np.cross(y, z), y, z], -1); w = macio(w)[:, None]; r[m] = (pl * (1 - w) + ponto * w, rv(vr(Ra @ T(Rl)) * w) @ Rl)
                    else: r[m] = (pl, Rl)
            return r
        def bracos(H):
            dv = {}
            for m in "DE":
                L, l = L_[m]; S = Pc + vz(Rp, np.array([l * .9716, .5975, 0])); g, Rh = H[m]; W = g + Rh[:, :, 1] * PALMA; D = np.linalg.norm(W - S, axis=1); exc = np.maximum(0, D - (ALC - .02)) - np.maximum(0, .75 - D); dv[m] = -norma(W - S) * exc[:, None]; W2 = S + norma(W - S) * np.clip(D, .6, ALC - .01)[:, None]; a, b = braco(S, W2, Rp, l, cot[m]); E = S + vz(a, np.array([l * COT[0], COT[1], 0])); b2, ang = torce(b, Rh); CF[L + "UpperArm"] = (S - vz(a, C1[L + "UpperArm"]), a); CF[L + "LowerArm"] = (E - vz(b2, C1[L + "LowerArm"]), b2); P = E + vz(b2, np.array([0, -ANTE, 0])); CF[L + "Hand"] = (P - vz(Rh, C1[L + "Hand"]), Rh); ANG[m] = ang
            return dv
        for _ in range(3): bracos(maos())
        CAIXAS = ["Head", "UpperTorso", "LowerTorso", "LeftUpperLeg", "RightUpperLeg", "LeftLowerLeg", "RightLowerLeg"]; livres = s.op.get("ignora", ())
        for volta in range(voltas + 1):
            H = maos(); dv = bracos(H); pior = {}; fr = 1 - .65 * volta / max(1, voltas)
            if volta == voltas:
                for m in un:
                    if livre[m].max() <= 0: L = L_[m][0]; c_, M = CF[L + "Hand"]; corr[m][0] += c_ + vz(M, np.array([0, -.15, 0])) - H[m][0]
                H = maos(); bracos(H); break
            for m, u in un.items():
                if livre[m].min() >= 1: continue
                P, A = arma[m]; pts = np.concatenate([u.pts[n] for n in u.pecas if n not in s.pc and not any(n.startswith(u.peca + x) for x in s.op.get("sem", ()))]); d = np.linalg.norm(pts, axis=1); o = "E" if m == "D" else "D"; dt = np.zeros((N, 3)); dw = np.zeros((N, 3)); L, l = L_[m]; LO = L_[o][0]
                Roff, po = G[m][3], G[m][2]; loc = np.einsum("nij,kj->nki", Roff, pts) + po[:, None]; r = np.einsum("nij,nkj->nki", A, loc); X = P[:, None] + r; on = (posse[m] > .98).astype(float)[:, None, None]
                lista = [(n, folga, 0.) for n in CAIXAS if n not in livres] + [(L + "UpperArm", 0., .55)]
                if o in un or w2[o].max() < .5: lista += [(LO + "UpperArm", .02, 0.), (LO + "LowerArm", .02, 0.), (LO + "Hand", .0, 0.)]
                tot = np.zeros_like(X)
                for n, f, perto in lista:
                    c, M = CF[n]; v = caixa(X, M, c, TAM[n], f) * on
                    if perto: v[:, d < perto + .5] = 0
                    v[:, d < .42] *= 0 if perto else 1; k = np.linalg.norm(v, axis=-1, keepdims=True) > np.linalg.norm(tot, axis=-1, keepdims=True); tot = np.where(k, v, tot)
                if not s.op.get("chao"): y = X[..., 1]; v = np.zeros_like(X); v[..., 1] = np.maximum(0, .03 - y) * on[..., 0]; tot = np.where(np.abs(v[..., 1:2]) > np.linalg.norm(tot, axis=-1, keepdims=True), v, tot)
                k = np.linalg.norm(tot, axis=-1); j = k.argmax(1); i = np.arange(N); vm, rm = tot[i, j], r[i, j]; pior[m] = k.max(); R2 = (rm ** 2).sum(1, keepdims=True); gi = R2 / (R2 + .55); dw += np.cross(rm, vm) / np.maximum(R2, .15) * gi; dt += vm * (1 - gi * .85); corr[m][0] += (liso(dt * .75, 2.2) + dt * cru) * fr; corr[m][1] += (liso(dw * .75, 2.2) + dw * cru) * fr
            # braco curto demais: a arma vem junto; e a mao nao entra no tronco
            for m in "DE":
                o = m if m in un else ("E" if m == "D" else "D"); peso = np.ones(N) if m in un else w2[m]; g, Rh = H[m]; L, l = L_[m]; canto = np.array([[x, y, z] for x in (-.42, 0, .42) for y in (-.1, .45) for z in (-.42, 0, .42)]); X = g[:, None] + np.einsum("nij,kj->nki", Rh, canto); tot = np.zeros((N, 3))
                for n in ("Head", "UpperTorso", "LowerTorso", L + "UpperLeg"):
                    c, M = CF[n]; v = caixa(X, M, c, TAM[n] * np.array([.94, .96, .9])); j = np.linalg.norm(v, axis=-1).argmax(1); vm = v[np.arange(N), j]; tot = np.where(np.linalg.norm(vm, axis=1, keepdims=True) > np.linalg.norm(tot, axis=1, keepdims=True), vm, tot)
                mv = dv[m] * .8 + tot * .5
                if o in un and (livre[o] < .5).all(): corr[o][0] += (liso(mv * peso[:, None] * .7, 1.6) + mv * peso[:, None] * cru * 2) * fr
                if m not in un or livre[m].max() > 0: cm[m] += liso(vz(T(Rp), mv * (1 - peso if m not in un else livre[m])[:, None]) * .8, 1.6) * fr
        # guardada no corpo, saindo para a mao
        s.ts, s.N, s.CF, s.Rp, s.Pc = ts, N, CF, Rp, Pc; s.arma, s.desvio, s.posse = {}, {}, {}
        for m, u in un.items():
            P, A = arma[m]; A = A @ G[m][3]; P = P + vz(arma[m][1], G[m][2])
            if m in cold and posse[m].min() < 1:
                onde, pc, Rcold = cold[m]; c, M = CF[onde]; w = macio(posse[m])[:, None]; Q, B = c + vz(M, pc), M @ Rcold; P = Q * (1 - w) + P * w; A = rv(vr(A @ T(B)) * w) @ B
            s.arma[m] = (P, A); s.posse[m] = posse[m]; hc, hr = CF[L_[m][0] + "Hand"]; base = hr @ GR @ u.B; g = hc + vz(hr, np.array([0, -.15, 0])); s.desvio[m] = (vz(T(base), P - g), T(base) @ A)      # arma em relacao a mao
        s.pecas = {n: canal(unico(v + ([(s.dur, v[0][1])] if cic and sorted(v)[-1][0] < s.dur - 1e-6 else [])), ts, ciclo=cic) for n, v in s.pc.items()}; s.puxa = num("puxa")[:, 0]; s.w2 = w2; s.ap = ap
        s.erro = {m: float(np.linalg.norm(H[m][0] - (CF[L_[m][0] + "Hand"][0] + vz(CF[L_[m][0] + "Hand"][1], np.array([0, -.15, 0]))), axis=1).max()) for m in "DE" if m in un or w2[m].max() > 0}; s.ang = {m: float(a.max()) for m, a in ANG.items()}; s.fundo = {m: float(v) for m, v in pior.items()}; return s
    def corre_cabo(s, ponto, d, S, maxi):
        """A segunda mao escorrega no cabo quando o lugar certo fica longe demais do ombro, em vez de soltar."""
        k = np.zeros(len(ponto))
        for _ in range(4):
            v = ponto + d * k[:, None] - S; D = np.linalg.norm(v, axis=1); exc = np.maximum(0, D - (ALC + .12)); co = (v * d).sum(1) / np.maximum(D, 1e-6); k = np.clip(k - exc * np.sign(co) / np.maximum(np.abs(co), .25), -maxi, maxi)
        k = suave(k[:, None], 1.5)[:, 0] if maxi > 0 else k; return ponto + d * k[:, None]
    def medir(s):
        """Confere o resultado pronto: quanto a arma ainda entra no corpo e no chao, e quanto os pes escorregam."""
        r = {"atravessa": 0., "quem": "", "t": 0., "chao": 0.}; un = s.a.un if s.a else {}
        for m, u in un.items():
            P, A = s.arma[m]; L, o = ("Right", "E") if m == "D" else ("Left", "D"); LO = "Left" if m == "D" else "Right"; pts = np.concatenate([u.pts[n] for n in u.pecas if n not in s.pc and not any(n.startswith(u.peca + x) for x in s.op.get("sem", ()))]); d = np.linalg.norm(pts, axis=1); X = P[:, None] + np.einsum("nij,kj->nki", A, pts); ok = s.posse[m] > .98
            for n in NOMES:
                if n in (L + "Hand", L + "LowerArm") or (n.startswith(LO) and ("Arm" in n or "Hand" in n) and (s.w2[o].max() > .3)) or n in s.op.get("ignora", ()): continue
                c, M = s.CF[n]; v = np.linalg.norm(caixa(X, M, c, TAM[n]), axis=-1); v[:, d < (1.05 if n == L + "UpperArm" else .42)] = 0; v[~ok] = 0
                if v.max() > r["atravessa"]: i = v.max(1).argmax(); r.update(atravessa=float(v.max()), quem=f"{u.peca}x{n}", t=float(s.ts[i]))
            r["chao"] = max(r["chao"], float(-(X[ok][..., 1]).min()) if ok.any() else 0.)
        return r
    def relativo(s):
        """Giros das juntas (Transform do Motor6D) e a subida do quadril."""
        J = {}
        for n in NOMES:
            M = s.CF[n][1]; J[n] = M if PAI[n] == "HumanoidRootPart" else T(s.CF[PAI[n]][1]) @ M
        raiz = s.CF["LowerTorso"][0] + vz(s.CF["LowerTorso"][1], C1["LowerTorso"]) - np.array([0, ALTO - 1, 0]); return J, raiz
