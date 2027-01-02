"""Esculpe o relevo do Gladiator Legacy a partir de mundo/dados: planos talhados, estratos e patamares nas encostas, ondulacao suave no gramado.
Rios, lagos, cidades, arena, masmorras, quedas e bocas de caverna ficam no mesmo lugar e na mesma altura.
uso: python esculpir.py     saida: saida/relevo.npz (malha de 2 studs) e saida/voxel.npz (terreno de 4 studs que serve de colisao)"""
import json, os, numpy as np
from scipy.ndimage import map_coordinates, gaussian_filter as gf, distance_transform_edt as edt, zoom, binary_dilation
from scipy.spatial import cKDTree
A = os.path.dirname(os.path.abspath(__file__)); D = f"{A}/../dados"; SEM = 7141; L = 4096; P = 2.0; n = int(L / P) + 1
def suave(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def ruido(r, onda, oit=3, pers=.5, forma=(n, n), passo=P):
    """Ruido suave -1..1 com comprimento de onda em studs."""
    o = np.zeros(forma, np.float32); q = 1.; tot = 0
    for k in range(oit):
        w = onda / 2 ** k / passo; m = (int(forma[0] / w) + 4, int(forma[1] / w) + 4); g = r.normal(size=m).astype(np.float32); z, x = np.arange(forma[0]) / w + 1, np.arange(forma[1]) / w + 1
        o += q * zoom_em(g, z, x); tot += q * q; q *= pers
    return np.clip(o / (np.sqrt(tot) * 1.1), -1.4, 1.4)
def zoom_em(g, z, x):
    def eixo(a, t, ax): i = np.floor(t).astype(int); f = t - i; f = f * f * (3 - 2 * f); s = [1, 1]; s[ax] = -1; f = f.reshape(s).astype(np.float32); return np.take(a, i, ax) * (1 - f) + np.take(a, i + 1, ax) * f
    return eixo(eixo(g, z, 0), x, 1)
def principal():
    r = np.random.default_rng(SEM); d = np.load(f"{D}/mundo.npz"); J = json.load(open(f"{D}/mundo.json")); eixo = np.arange(n) * P - L / 2; cz = cx = np.clip((eixo + L / 2 - 2) / 4, 0, 1023)
    amostra = lambda a, o=1: map_coordinates(a, np.meshgrid(cz, cx, indexing="ij"), order=o, mode="nearest").astype(np.float32)
    h = amostra(d["h"], 3); agua = np.isfinite(d["agua"]); iz, ix = edt(~agua, return_distances=False, return_indices=True); w = amostra(d["agua"][iz, ix].astype(np.float32)); m = gf(((amostra(agua.astype(np.float32)) > .5) & (h < w)).astype(np.float32), 1.5) > .5; s = (edt(~m) - edt(m)).astype(np.float32) * P; s = gf(s, 1.0)
    X, Z = np.meshgrid(eixo, eixo); gz, gx = np.gradient(gf(h, 2.5), P); inc = np.degrees(np.arctan(np.hypot(gx, gz)))
    # onde nao mexer: reservas, agua, quedas e cavernas
    livre = suave(8, 27, s)
    for q in J["reservas"].values(): livre *= suave(q["raio"] + 2, q["raio"] + 46, np.hypot(X - q["x"], Z - q["z"]))
    for q in J["quedas"]: livre *= suave(q["meia"] + 4, q["meia"] + 30, np.hypot(X - (q["x"] + q["lx"]) / 2, Z - (q["z"] + q["lz"]) / 2))
    for c in J["cavernas"]: livre *= suave(16, 44, np.hypot(X - c["entrada"][0], Z - c["entrada"][2]))
    S = suave(25, 38, gf(inc, 3) + 7 * ruido(r, 260, 2)) * livre
    # planos talhados em dois tamanhos: cada bloco e mais deitado que a encosta, entao entre eles nasce um degrau de pedra
    hs = gf(h, 3); g2z, g2x = np.gradient(hs, P)
    def talha(esp, deitar, torto, sem):
        R = np.random.default_rng(sem); k = int(L / esp) + 3; jj, ii = np.mgrid[0:k, 0:k]; px = ((ii + .5 * (jj % 2) + R.uniform(-.36, .36, (k, k))) * esp - L / 2 - esp).ravel(); pz = ((jj + R.uniform(-.36, .36, (k, k))) * esp - L / 2 - esp).ravel()
        le = lambda a: map_coordinates(a, [(pz + L / 2) / P, (px + L / 2) / P], order=1, mode="nearest"); ph = le(hs) + R.normal(size=k * k) * esp * .05; ax, az = le(g2x), le(g2z); f = deitar + R.uniform(-.14, .14, k * k); ax = ax * f + R.normal(size=k * k) * torto; az = az * f + R.normal(size=k * k) * torto
        wx, wz = ruido(R, esp * 2.2, 2) * esp * .22, ruido(R, esp * 2.2, 2) * esp * .22; T = cKDTree(np.c_[px, pz]); out = np.empty(n * n, np.float32); Q = np.c_[(X + wx).ravel(), (Z + wz).ravel()]; dd, ii = T.query(Q, k=2, workers=4); xx, zz = X.ravel(), Z.ravel()
        v = [ph[ii[:, q]] + (xx - px[ii[:, q]]) * ax[ii[:, q]] + (zz - pz[ii[:, q]]) * az[ii[:, q]] for q in (0, 1)]; b = suave(0, esp * .10, dd[:, 1] - dd[:, 0]); return (v[0] * (.5 + .5 * b) + v[1] * (.5 - .5 * b)).reshape(n, n).astype(np.float32)
    t0, t1, t2 = talha(128, .80, .05, 3), talha(62, .52, .06, 1), talha(25, .80, .09, 2); mt = suave(.15, .7, amostra(d["mont"])) * suave(110, 240, h); calmo = suave(.35, .65, .5 + .5 * ruido(r, 330, 2))
    e = h + (t0 - hs) * .75 * mt + (t1 - hs) * (.90 - .35 * mt) + (t2 - hs) * (.20 + .45 * calmo)
    # estratos: faixas de altura com parede e patamar, cada uma com espessura propria
    pas = 44 + 10 * ruido(r, 620, 2); t = e / pas + ruido(r, 300, 3) * .55; fl = np.floor(t); fr = t - fl; deg = (fl + suave(.34, .86, fr) * .84 + fr * .16 - t) * pas; e += deg * suave(.25, .7, .5 + .5 * ruido(r, 420, 2)) * .85
    cr = 1 - np.abs(ruido(r, 190, 4, .55)); mo = suave(.25, .9, amostra(d["mont"])) * suave(150, 330, h); e += (cr - .55) * 46 * mo       # cristas nas serras
    on = ruido(r, 74, 2) * 1.5 + ruido(r, 210, 2) * 2.4; H = h + (e - h) * S + on * livre * (1 - S) * suave(17, 55, s)
    for _ in range(1): H = np.where(S > .02, H, gf(H, 1.0))
    H = np.where(s < 19, h + (H - h) * suave(8, 19, s), H).astype(np.float32)
    # mureta natural: onde a margem termina num precipicio, a borda sobe um pouco para segurar a agua
    solta = np.ones_like(H)
    for q in J["quedas"]: solta *= suave(q["meia"] + 7, q["meia"] + 13, np.hypot(X - (q["x"] + q["lx"]) / 2, Z - (q["z"] + q["lz"]) / 2))
    mur = w + 1.5 + .35 * ruido(r, 40, 2); baixo = (s > .5) & (s < 9) & (H < mur) & (solta > .5); H = np.where(baixo, mur - .9 * suave(6.5, 9, s), H).astype(np.float32); gz, gx = np.gradient(H, P); inc2 = np.degrees(np.arctan(np.hypot(gx, gz))).astype(np.float32)
    casca = binary_dilation(S > .22, iterations=4); casca &= s > 9
    np.savez_compressed(f"{A}/saida/relevo.npz", H=H, S=S.astype(np.float16), s=s.astype(np.float32), w=w.astype(np.float32), casca=casca, inc=inc2.astype(np.float16), h0=h)
    # voxel: o mesmo relevo, um pouco abaixo da casca de pedra e cavado junto da margem modelada
    q = (slice(1, None, 2),) * 2; Hv = gf(H, .6)[q]; Sv, sv, wv, iv = (a[q].astype(np.float32) for a in (S, s, w, gf(inc2, 1))); cv = casca[q]; M = d["M"].copy()
    Hv = Hv - np.where(cv, .30 * suave(.1, .5, Sv), 0); marg = (Hv - wv < 11) & (Hv - wv > -40); cava = wv - 1.7 - .25 * np.clip(-sv, 0, 30); fora = gf(baixo.astype(np.float32), 2.5)[q] > .06; Hv = np.where(marg & (sv < 3.2) & (sv > -9) & ~((sv > .2) & fora), np.minimum(Hv, cava), Hv)
    M = np.where((Sv > .3) & (iv > 40), np.where((np.floor((Hv + 9 * np.sin(Hv * .05)) / 23) % 3) == 0, 4, 5), M); M = np.where((Sv > .3) & (iv <= 30) & (Hv < 400), np.where(iv > 20, 7, 0), M); M = np.where((Hv > 430) & (iv < 50) & (Sv > .1), 8, M).astype(np.uint8)
    M = np.where((M == 6) & ((iv > 28) | (Hv > 140)), 9, M).astype(np.uint8)
    # corredeira do Lago da Coroa: a agua do Roblox vira escada numa ladeira, entao ali ela e feita com fitas de efeito sobre a pedra
    ag = d["agua"].copy(); rio = d["rios"]; cx, cz_ = np.meshgrid(np.arange(1024) * 4 - 2046., np.arange(1024) * 4 - 2046.); p = rio[(rio[:, 5] == 0) & (rio[:, 2] < 264) & (rio[:, 2] > 193.5)]; q_, iq = cKDTree(p[:, :2]).query(np.c_[cx.ravel(), cz_.ravel()], distance_upper_bound=26); q_ = q_.reshape(1024, 1024); nv = np.r_[p[:, 2], 999][iq].reshape(1024, 1024); can = q_ < 15.5; Hv = np.where(can, np.minimum(Hv, nv - 3.4 + .9 * np.clip(q_ - 10, 0, 9)), Hv); M = np.where(can, 4, M).astype(np.uint8); ag[np.isfinite(q_) & (ag < 264) & (ag > 193)] = np.nan
    ag[sv > 4.5] = np.nan
    np.savez_compressed(f"{A}/saida/voxel.npz", h=np.clip(Hv, -60, 950).astype(np.float32), agua=ag, M=M); return J, d, H, S, s, inc2, casca, X, Z
if __name__ == "__main__":
    J, d, H, S, s, inc2, casca, X, Z = principal(); h0 = np.load(f"{A}/saida/relevo.npz")["h0"]; mx = 0
    for k, q in J["reservas"].items(): v = np.hypot(X - q["x"], Z - q["z"]) < q["raio"]; mx = max(mx, float(np.abs(H - h0)[v].max()))
    print(f"altura {H.min():.0f}..{H.max():.0f}; mudou nas reservas ate {mx:.2f} studs; mudou na agua ate {np.abs(H - h0)[s < 0].max():.2f}; casca de pedra em {casca.mean():.0%} do mapa; encosta media mudou {np.abs(H - h0)[S > .5].mean():.1f} studs")
