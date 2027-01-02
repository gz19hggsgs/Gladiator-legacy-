"""Transforma o relevo esculpido em malhas para o Roblox: paredoes, franjas de relva, margens, espuma e a serra distante.
uso: python malhas.py      saida: saida/malhas.npz (usado nas imagens) e modelos/*.glb + modelos/malhas.json (usados no Studio)"""
import json, os, struct, sys, numpy as np, contourpy, fast_simplification as fs
from numba import njit
from scipy.ndimage import map_coordinates, distance_transform_edt as edt, gaussian_filter as gf
from scipy.spatial import cKDTree
import esculpir as E
A = os.path.dirname(os.path.abspath(__file__)); suave, ruido, P, L = E.suave, E.ruido, E.P, E.L; eixo = np.arange(E.n) * P - L / 2; ESC = .28; MAXT = 19000
PECAS = {}                                              # nome -> (material, vertices, normais, uv, triangulos)
def tira(a, x, z): return map_coordinates(a, [(np.asarray(z) + L / 2) / P, (np.asarray(x) + L / 2) / P], order=1, mode="nearest")
def face_n(V, F): c = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); a = np.linalg.norm(c, axis=1); return c / np.maximum(a, 1e-9)[:, None], a
@njit(cache=True)
def normais(F, N, W, ini, lista, lim):
    out = np.zeros((len(F), 3, 3))
    for f in range(len(F)):
        for c in range(3):
            v = F[f, c]
            for k in range(ini[v], ini[v + 1]):
                g = lista[k]
                if N[f, 0] * N[g, 0] + N[f, 1] * N[g, 1] + N[f, 2] * N[g, 2] > lim: out[f, c] += N[g] * W[g]
    return out
def sombreado(V, F, graus=34):
    N, W = face_n(V, F); o = np.argsort(F.ravel(), kind="stable"); ini = np.searchsorted(F.ravel()[o], np.arange(len(V) + 1)); q = normais(F.astype(np.int64), N, W, ini, o // 3, np.cos(np.radians(graus))); return q / np.maximum(np.linalg.norm(q, axis=2, keepdims=True), 1e-9)
def vizinhos(F):
    """Pares de triangulos que dividem uma aresta: (f1, f2, va, vb)."""
    e = np.sort(np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), 1); f = np.tile(np.arange(len(F)), 3); k = e[:, 0].astype(np.int64) * (F.max() + 1) + e[:, 1]; o = np.argsort(k, kind="stable"); i = np.nonzero(k[o][1:] == k[o][:-1])[0]; return f[o[i]], f[o[i + 1]], e[o[i], 0], e[o[i], 1]
def guarda(nome, mat, v, n, uv, f):
    """Recebe cantos soltos, junta os iguais e divide se passar do limite de triangulos."""
    if len(f) > MAXT:
        c = v[f].mean(1); e = int(np.ptp(c[:, 2]) > np.ptp(c[:, 0])) * 2; m = c[:, e] < np.median(c[:, e]); guarda(nome + "a", mat, v, n, uv, f[m]); guarda(nome + "b", mat, v, n, uv, f[~m]); return
    ch = np.c_[np.round(v, 3), np.round(n, 2), np.round(uv, 4)][f.ravel()]; _, i, inv = np.unique(ch, axis=0, return_index=True, return_inverse=True); k = f.ravel()[i]; uv = uv[k] - np.floor(uv[k].min(0)); PECAS[nome] = (mat, v[k].astype("<f4"), n[k].astype("<f4"), uv.astype("<f4"), inv.reshape(-1, 3).astype("<u4"))
def uv_pedra(V, F, N, larg, chao):
    """Parede: projeta de lado na direcao mais proxima entre 12; chao: projeta de cima."""
    az = np.round(np.arctan2(N[:, 2], N[:, 0]) / (np.pi / 6)) * np.pi / 6; c = V[F]; u = -c[..., 0] * np.sin(az)[:, None] + c[..., 2] * np.cos(az)[:, None]; p = np.stack([u / larg, -c[..., 1] / larg], -1); t = c[..., [0, 2]] / chao; return np.where((N[:, 1] > .78)[:, None, None], t, p)
def por_quadro(nome, mats, rot, V, F, NN, UV, lado, org):
    c = V[F].mean(1); qx, qz = np.clip((c[:, 0] - org) // lado, 0, 7).astype(int), np.clip((c[:, 2] - org) // lado, 0, 7).astype(int)
    for k in np.unique(qz * 100 + qx):
        for m, mat in enumerate(mats):
            s = np.nonzero((qz * 100 + qx == k) & (rot == m))[0]
            if len(s) < 2: continue
            guarda(f"{nome}_{k % 100:02d}_{k // 100:02d}_{mat}", mat, V[F[s]].reshape(-1, 3), NN[s].reshape(-1, 3), UV[s].reshape(-1, 2), np.arange(len(s) * 3).reshape(-1, 3))
def maioria(rot, pares, nr, vezes=2):
    a, b = pares
    for _ in range(vezes):
        v = np.zeros((len(rot), nr), np.int32); np.add.at(v, (np.arange(len(rot)), rot), 1); np.add.at(v, (a, rot[b]), 1); np.add.at(v, (b, rot[a]), 1); rot = np.where(v.max(1) >= 3, v.argmax(1), rot)
    return rot
def simplifica(V, F, alvo):
    """Reduz aos poucos: numa passada so, a biblioteca para antes do alvo."""
    for agg in (7, 7, 7.5, 8, 8.5, 9, 9.5):
        if len(F) <= alvo * 1.08: break
        V, F = fs.simplify(np.ascontiguousarray(V, np.float32), np.ascontiguousarray(F, np.int32), target_count=max(alvo, int(len(F) * .35)), agg=agg); print("   ", agg, len(F), flush=True)
    return V, F
SOLO = ("penhasco", "rocha", "relva", "musgo", "pico", "estrato")
def paredoes(R, alvo):
    H, casca, X, Z = R["H"], R["casca"], *np.meshgrid(eixo, eixo); r = np.random.default_rng(77); cel = casca[:-1, :-1] & casca[1:, :-1] & casca[:-1, 1:] & casca[1:, 1:]; dt = edt(casca) * P; Y = H + .15 - 1.5 * (1 - suave(0, 9, dt)); n = E.n; i = np.nonzero(cel.ravel())[0]; i = i + i // (n - 1)
    pa = ((i // n + i % n) % 2 == 0)[:, None]; F = np.where(pa, np.c_[i, i + n, i + 1], np.c_[i, i + n, i + n + 1]), np.where(pa, np.c_[i + 1, i + n, i + n + 1], np.c_[i, i + n + 1, i + 1]); F = np.concatenate(F); u, inv = np.unique(F, return_inverse=True); V = np.c_[X.ravel()[u], Y.ravel()[u], Z.ravel()[u]].astype(np.float32); F = inv.reshape(-1, 3).astype(np.int32); cheio = len(F)
    V, F = simplifica(V, F, alvo); V = V.astype(np.float64); N, W = face_n(V, F); F = F[W > 1e-4]; N, W = face_n(V, F)
    if np.median(N[:, 1]) < 0: F = F[:, ::-1]; N = -N
    c = V[F].mean(1); ru = tira(ruido(r, 90, 3), c[:, 0], c[:, 2]); y = c[:, 1] + 45 * ru; ny = N[:, 1] + .05 * ru; rot = np.select([(y > 430) & (ny > .60), ny < .70, ny < .80, y > 300], [4, 0, 1, 3], 2); f1, f2, va, vb = vizinhos(F); fx = ruido(r, 420, 2); fx = tira(fx, c[:, 0], c[:, 2]) * 1.1 + np.sin(c[:, 1] / 31 + 2.5 * fx[1024, 1024]) * .55; rot = np.where((rot == 0) & (fx > .28), 5, rot); rot = np.where((rot == 0) & (fx < -.62), 1, rot); rot = maioria(rot, (f1, f2), 6); NN = sombreado(V, F); UV = uv_pedra(V, F, N, 58., 17.)
    por_quadro("Pedra", SOLO, rot, V, F, NN, UV, 512, -2048); franjas(V, F, N, rot, f1, f2, va, vb); print(f"paredoes: {cheio} -> {len(F)} triangulos", np.bincount(rot, minlength=6)); return V, F, rot
def franjas(V, F, N, rot, f1, f2, va, vb):
    """Relva que cai por cima da beira dos paredoes."""
    macio = np.isin(rot, (2, 3)); pedra = np.isin(rot, (0, 1, 5)); t = np.where(macio[f1], f1, f2); b = np.where(macio[f1], f2, f1); c = V[F].mean(1); ok = macio[t] & pedra[b] & (N[t, 1] > .80) & (N[b, 1] < .74) & (c[b, 1] < c[t, 1] - .8); t, b, va, vb = t[ok], b[ok], va[ok], vb[ok]; comp = np.linalg.norm(V[va] - V[vb], axis=1)
    o = N[b] * [1, 0, 1]; o /= np.maximum(np.linalg.norm(o, axis=1, keepdims=True), 1e-9); so = np.zeros_like(V); np.add.at(so, va, o); np.add.at(so, vb, o); so /= np.maximum(np.linalg.norm(so, axis=1, keepdims=True), 1e-9); troca = ((V[vb] - V[va]) * np.c_[-o[:, 2], o[:, 0] * 0, o[:, 0]]).sum(1) > 0; va, vb = np.where(troca, vb, va), np.where(troca, va, vb)
    r = np.random.default_rng(5); U0 = r.random(len(va)); U1 = U0 + np.maximum(1, np.round(comp / 7 * 4)) / 4; q = []
    for v, u in ((va, U0), (vb, U1)): p, d = V[v], so[v]; q += [(p - d * 1.1 + [0, .32, 0], u, .0), (p + d * .55 + [0, .22, 0], u, .30), (p + d * 1.05 - [0, 3.1, 0], u, 1.)]
    Q = np.stack([x[0] for x in q], 1); UU = np.stack([np.c_[x[1], np.full(len(x[1]), x[2])] for x in q], 1); m = len(Q); f = np.concatenate([np.arange(m)[:, None] * 6 + np.array(k) for k in ((0, 1, 4), (0, 4, 3), (1, 2, 5), (1, 5, 4))]); nn = np.repeat((so[va] + so[vb])[:, None] * .5 + [0, .9, 0], 6, 1); nn /= np.linalg.norm(nn, axis=2, keepdims=True); V2, N2, U2 = Q.reshape(-1, 3), nn.reshape(-1, 3), UU.reshape(-1, 2)
    if face_n(V2, f[:m])[0][:, 1].mean() < 0: f = f[:, ::-1]
    c = V2[f].mean(1); qx, qz = np.clip((c[:, 0] + 2048) // 512, 0, 7).astype(int), np.clip((c[:, 2] + 2048) // 512, 0, 7).astype(int)
    for k in np.unique(qz * 100 + qx): s = f[qz * 100 + qx == k]; guarda(f"Franja_{k % 100:02d}_{k // 100:02d}", "franja", V2, N2, U2, s)
    print("franjas:", m, "trechos")
def margens(R, quedas):
    """Acompanha a linha d'agua: relva, barranco com raizes, seixos, areia molhada e uma linha de espuma."""
    H, s, w = R["H"], R["s"], R["w"]; gz, gx = np.gradient(gf(s, 2), P); r = np.random.default_rng(9); var = ruido(r, 60, 2); nb = nf = 0; B, S = ([], [], [], []), ([], [], [], [])
    for l in contourpy.contour_generator(eixo, eixo, gf(s, 1.2)).lines(0.):
        d = np.r_[0, np.cumsum(np.hypot(*np.diff(l, axis=0).T))]
        if d[-1] < 60: continue
        k = int(d[-1] / 5) + 1; t = np.linspace(0, d[-1], k); fe = np.allclose(l[0], l[-1]); p = np.c_[np.interp(t, d, l[:, 0]), np.interp(t, d, l[:, 1])]; p = np.c_[[gf(p[:, e], 1.1, mode="wrap" if fe else "nearest") for e in (0, 1)]].T; p[-1] = p[0] if fe else p[-1]; n = np.c_[tira(gx, *p.T), tira(gz, *p.T)]; n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-6); n = np.c_[[gf(n[:, e], 1.5, mode="wrap" if fe else "nearest") for e in (0, 1)]].T; n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-6)
        if fe: n[-1] = n[0]
        wa = tira(w, *(p - n * 3).T); g = tira(var, *p.T); la = 1 + .28 * g; h = lambda e: np.minimum(tira(H, *(p + n * (e * la)[:, None]).T), wa + 5.5).clip(wa + .3); lab = np.maximum(h(3.4), wa + 1.5 + .5 * g) + .25; C = [(9.5, np.minimum(tira(H, *(p + n * (9.5 * la)[:, None]).T), wa + 5.5).clip(wa - 3.5) - .9, 0), (6.5, h(6.5) + .30, .06), (4.2, np.maximum(h(4.2) + .35, lab), .145), (3.5, lab - .75, .25), (2.9, wa + np.minimum(1.0, (lab - wa) * .5), .42), (.6, wa + .32, .60), (-2.6, wa - .75, .80), (-8, wa - 3.6, 1.)]
        u = t / 20.; u *= max(1, round(u[-1])) / u[-1]; bom = np.abs(np.diff(wa)) < 1.2; sal = np.convolve(~bom, np.ones(5), 'same') > 0; bom &= ~sal; c = (p[1:] + p[:-1]) / 2; bom &= np.abs(c).max(1) < 2030
        for q in quedas: bom &= np.hypot(c[:, 0] - (q["x"] + q["lx"]) / 2, c[:, 1] - (q["z"] + q["lz"]) / 2) > q["meia"] + 9
        def faixa(C, T, dest):
            m = len(C); pt = np.stack([np.c_[p[:, 0] + n[:, 0] * e * T, y, p[:, 1] + n[:, 1] * e * T] for e, y, _ in C], 1); uv = np.stack([np.c_[u, np.full(k, v)] for *_, v in C], 1); j = np.nonzero(bom)[0]; f = np.concatenate([np.c_[j * m + a, j * m + a + 1, (j + 1) * m + a + 1] for a in range(m - 1)] + [np.c_[j * m + a, (j + 1) * m + a + 1, (j + 1) * m + a] for a in range(m - 1)]); v = pt.reshape(-1, 3); q, pe = face_n(v, f)
            if np.median(q[:, 1]) < 0: f = f[:, ::-1]; q = -q
            nn = np.zeros_like(v); [np.add.at(nn, f[:, e], q * pe[:, None]) for e in range(3)]; nn /= np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-9); b = sum(map(len, dest[0])); [dest[e].append(x) for e, x in enumerate((v, nn, uv.reshape(-1, 2), f + b))]
        faixa(C, la, B); faixa([(1.1, wa + .20, 1.), (-2.6, wa + .17, .62), (-9, wa + .14, 0.)], 1 + .2 * g, S)
    for nome, mat, X in (("Margem", "margem", B), ("Espuma", "espuma", S)):
        v, nn, uv, f = (np.concatenate(x) for x in X); c = v[f].mean(1); qx, qz = np.clip((c[:, 0] + 2048) // 512, 0, 7).astype(int), np.clip((c[:, 2] + 2048) // 512, 0, 7).astype(int); print(nome, len(f), "triangulos")
        for k in np.unique(qz * 100 + qx): guarda(f"{nome}_{k % 100:02d}_{k // 100:02d}", mat, v, nn, uv, f[qz * 100 + qx == k])
def distante(R):
    """Serra em volta do mapa: macicos gigantes e facetados, com neve no alto."""
    q = 16.; T = 5184; k = int(2 * T / q) + 1; e = np.arange(k) * q - T; X, Z = np.meshgrid(e, e); d = np.maximum(np.abs(X), np.abs(Z)) - 2048; r = np.random.default_rng(31); R1 = np.random.default_rng(8); bor = tira(gf(R["H"], 8), np.clip(X, -2030, 2030), np.clip(Z, -2030, 2030)); h = bor * np.exp(-np.clip(d, 0, None) / 420) - 40 + 130 * (1 + ruido(r, 900, 3, forma=(k, k), passo=q)) * suave(0, 500, d); m = np.zeros((k, k))
    for i in range(38):
        a = i * 2 * np.pi / 38 + R1.normal() * .06; da = R1.choice([650, 1150, 1750, 2300]) + R1.normal() * 90; c = np.array([np.cos(a), np.sin(a)]); c = c / np.abs(c).max() * (2048 + da); al = (330 + .30 * da) * R1.uniform(.70, 1.30); ra = al * R1.uniform(.75, 1.15); g = R1.uniform(0, 3.14); dx, dz = X - c[0], Z - c[1]; u, v = dx * np.cos(g) + dz * np.sin(g), -dx * np.sin(g) + dz * np.cos(g); z = np.hypot(u / 1.35, v) / ra; m = np.maximum(m, al * np.clip(1 - z, 0, None) ** .82)
    h += m * suave(60, 520, d); h += (1 - np.abs(ruido(r, 520, 4, .55, (k, k), q)) - .6) * 190 * suave(200, 800, m)
    def talha(alt, esp, deitar, sem):
        S = np.random.default_rng(sem); gz, gx = np.gradient(alt, q); m = int(2 * T / esp) + 3; jj, ii = np.mgrid[0:m, 0:m]; px = ((ii + S.uniform(-.4, .4, (m, m))) * esp - T - esp).ravel(); pz = ((jj + S.uniform(-.4, .4, (m, m))) * esp - T - esp).ravel(); le = lambda a: map_coordinates(a, [(pz + T) / q, (px + T) / q], order=1, mode="nearest"); ph, ax, az = le(alt) + S.normal(size=m * m) * esp * .06, le(gx) * deitar, le(gz) * deitar; i = cKDTree(np.c_[px, pz]).query(np.c_[X.ravel(), Z.ravel()], workers=4)[1]; return (ph[i] + (X.ravel() - px[i]) * ax[i] + (Z.ravel() - pz[i]) * az[i]).reshape(k, k)
    f = suave(80, 400, d); hs = gf(h, 2); h += ((talha(hs, 260, .7, 1) - hs) * .8 + (talha(hs, 110, .85, 2) - hs) * .6) * f; cel = d > -40; cel = cel[:-1, :-1] & cel[1:, 1:] & cel[1:, :-1] & cel[:-1, 1:]; h -= 60 * (1 - suave(0, 60, d)); i = np.nonzero(cel.ravel())[0]; i = i + i // (k - 1); F = np.concatenate([np.c_[i, i + k, i + 1], np.c_[i + 1, i + k, i + k + 1]]); u, inv = np.unique(F, return_inverse=True)
    V, F = simplifica(np.c_[X.ravel()[u], h.ravel()[u], Z.ravel()[u]].astype(np.float32), inv.reshape(-1, 3).astype(np.int32), 44000); V = V.astype(float); N, W = face_n(V, F); F = F[W > 1e-3]; N, W = face_n(V, F)
    if np.median(N[:, 1]) < 0: F = F[:, ::-1]; N = -N
    c = V[F].mean(1); ru = np.random.default_rng(4).normal(size=len(F)) * 30; y = c[:, 1] + ru; rot = np.select([(y > 560) & (N[:, 1] > .52), (N[:, 1] < .74) | (y > 470)], [1, 0], 2); f1, f2, *_ = vizinhos(F); rot = maioria(rot, (f1, f2), 3); NN = sombreado(V, F, 26); UV = uv_pedra(V, F, N, 170., 120.); por_quadro("Serra", ("penhasco", "pico", "musgo"), rot, V, F, NN, UV, 1296, -5184); print("serra distante:", len(F), "triangulos, ate", round(float(V[:, 1].max())), "studs")
def glb(arq, nomes):
    """Um GLB com uma malha por peca, no centro da propria caixa; o material so leva o nome, a textura vem do pacote de materiais."""
    b, bv, ac, ms, no, mt = bytearray(), [], [], [], [], sorted({PECAS[n][0] for n in nomes})
    def poe(a, tipo, alvo, ct, mm=False):
        while len(b) % 4: b.append(0)
        bv.append(dict(buffer=0, byteOffset=len(b), byteLength=a.nbytes, target=alvo)); b.extend(a.tobytes()); q = dict(bufferView=len(bv) - 1, componentType=ct, count=a.size if tipo == "SCALAR" else len(a), type=tipo)
        if mm: q.update(min=a.min(0).tolist(), max=a.max(0).tolist())
        ac.append(q); return len(ac) - 1
    for n in nomes:
        m, v, nn, uv, f = PECAS[n]; c = (v.min(0) + v.max(0)) / 2; i = f.ravel(); i = i.astype("<u2") if len(v) < 65535 else i; at = dict(POSITION=poe(((v - c) * ESC).astype("<f4"), "VEC3", 34962, 5126, True), NORMAL=poe(nn, "VEC3", 34962, 5126), TEXCOORD_0=poe(uv, "VEC2", 34962, 5126)); ms.append(dict(name=n, primitives=[dict(attributes=at, indices=poe(i, "SCALAR", 34963, 5123 if i.dtype == np.dtype("<u2") else 5125), material=mt.index(m))])); no.append(dict(name=n, mesh=len(ms) - 1, translation=(c * ESC).tolist()))
    while len(b) % 4: b.append(0)
    j = json.dumps(dict(asset=dict(version="2.0", generator="Gladiator Legacy"), scene=0, scenes=[dict(nodes=list(range(len(no))))], nodes=no, meshes=ms, accessors=ac, bufferViews=bv, buffers=[dict(byteLength=len(b))], materials=[dict(name=m, pbrMetallicRoughness=dict(metallicFactor=0, roughnessFactor=.9)) for m in mt])).encode(); j += b" " * (-len(j) % 4)
    open(arq, "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(j) + len(b)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(b), b"BIN\0") + bytes(b)); return len(b) / 1e6
def exporta():
    os.makedirs(f"{A}/modelos", exist_ok=True); G = {}
    for n in PECAS:
        p = n.split("_"); G.setdefault("serra-distante" if p[0] == "Serra" else "margens-e-espuma" if p[0] in ("Margem", "Espuma") else f"paredoes-{'norte' if int(p[2]) < 4 else 'sul'}-{'oeste' if int(p[1]) < 4 else 'leste'}", []).append(n)
    for g, L_ in sorted(G.items()): mb = glb(f"{A}/modelos/{g}.glb", L_); print(f"{g}: {len(L_)} malhas, {sum(len(PECAS[n][4]) for n in L_)} triangulos, {mb:.1f} MB")
    D = {n: dict(a=g, m=PECAS[n][0], c=[round(float(x), 3) for x in (PECAS[n][1].min(0) + PECAS[n][1].max(0)) / 2], t=[round(float(x), 3) for x in np.ptp(PECAS[n][1], 0)], tri=len(PECAS[n][4])) for g, L_ in G.items() for n in L_}; json.dump(D, open(f"{A}/modelos/malhas.json", "w"), indent=0); np.savez_compressed(f"{A}/saida/malhas.npz", **{f"{n}|{k}": PECAS[n][k] for n in PECAS for k in (1, 2, 3, 4)}, nomes=np.array([f"{n}|{PECAS[n][0]}" for n in PECAS]))
def etapa(k):
    R = {q: v for q, v in np.load(f"{A}/saida/relevo.npz").items()}; R["H"] = R["H"].astype(np.float32); [paredoes, margens, distante][k](R, *([330000], [json.load(open(f"{E.D}/mundo.json"))["quedas"]], [])[k]); return PECAS
if __name__ == "__main__":
    import pickle; from concurrent.futures import ProcessPoolExecutor
    L_ = [int(x) for x in sys.argv[1:]] or [0, 1, 2]                      # refaz so as etapas pedidas: 0 paredoes, 1 margens, 2 serra distante
    with ProcessPoolExecutor(3) as ex:
        for k, p in zip(L_, ex.map(etapa, L_)): pickle.dump(p, open(f"{A}/saida/etapa{k}.pkl", "wb"))
    for k in range(3): PECAS.update(pickle.load(open(f"{A}/saida/etapa{k}.pkl", "rb")))
    exporta(); print("maior malha:", max(len(p[4]) for p in PECAS.values()), "triangulos; maior lado:", round(max(float(np.ptp(p[1], 0).max()) for p in PECAS.values())), "studs; total:", sum(len(p[4]) for p in PECAS.values()))
