"""Mede a distancia entre a malha que se ve e o terreno em que se pisa. uso: python medir.py"""
import os, numpy as np; os.chdir(os.path.dirname(os.path.abspath(__file__)))
from scipy.ndimage import map_coordinates
Z = np.load("saida/malhas.npz"); W = np.load("saida/voxel.npz"); R = np.load("saida/relevo.npz"); D, B = [], []
for q in Z["nomes"]:
    n, m = str(q).split("|")
    if n[:5] not in ("Pedra", "Marge"): continue
    V, F = Z[n + "|1"].astype(float), Z[n + "|4"]; c = V[F].mean(1); k = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); a = np.linalg.norm(k, axis=1); ok = (k[:, 1] / np.maximum(a, 1e-9) > .75) & (np.abs(c[:, [0, 2]]).max(1) < 2040); v = map_coordinates(W["h"], [(c[ok, 2] + 2046) / 4, (c[ok, 0] + 2046) / 4], order=1, mode="nearest"); (D if n[0] == "P" else B).append(np.c_[c[ok, 1] - v, a[ok]])
for nome, L in (("patamares de pedra", D), ("margens", B)): d, a = np.concatenate(L).T; o = np.argsort(d); s = np.cumsum(a[o]) / a.sum(); print(nome, "- malha acima do chao (studs), por area: ", {f"{p:.0%}": round(float(d[o][np.searchsorted(s, p)]), 2) for p in (.05, .25, .5, .75, .95)})
