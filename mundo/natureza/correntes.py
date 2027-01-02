"""Linhas de correnteza dos rios, usadas pelo jogo (pacote.py) e pelas imagens (cena.py). Param na entrada dos lagos e afinam nas pontas."""
import os, numpy as np
A = os.path.dirname(os.path.abspath(__file__))
def correntes(passo=30.):
    """Lista de trechos sem queda; cada ponto e x, z, nivel da agua, meia largura."""
    R = np.load(f"{A}/../dados/mundo.npz")["rios"]; s = np.load(f"{A}/saida/relevo.npz")["s"]; L = []; n = len(s) - 1
    for k in np.unique(R[:, 5]):
        p = R[R[:, 5] == k]; fundo = -s[((p[:, 1] + 2048) / 2).round().astype(int).clip(0, n), ((p[:, 0] + 2048) / 2).round().astype(int).clip(0, n)]
        ok = np.r_[np.abs(np.diff(p[:, 2])) < .6, True] & (fundo < p[:, 3] * 1.5 + 6); ini = 0        # longe demais da margem = ja esta dentro de um lago
        for i in range(1, len(p) + 1):
            if i < len(p) and ok[i]: continue
            q = p[ini:i]; ini = i + 1
            if len(q) <= 20: continue
            c = np.r_[0, np.cumsum(np.hypot(*np.diff(q[:, :2], axis=0).T))]
            if c[-1] < 90: continue
            t = np.linspace(0, c[-1], int(c[-1] / passo) + 1); Q = np.stack([np.interp(t, c, q[:, j]) for j in range(4)], 1); Q[:, 3] *= np.clip(np.minimum(t, c[-1] - t) / 70, .12, 1) ** .7; L.append(Q)
    return L
