"""Converte os blocos de relevo no formato de terreno do Roblox (SmoothGrid e PhysicsGrid).
Repete conta por conta o que mundo/rustudio/carregar.luau faz dentro do editor.
uso: terreno.py <pasta dos blocos> <mundo.json> <pasta do ruido> <pasta de saida>"""
import json, sys, numpy as np
from numba import njit
from scipy.ndimage import maximum_filter
AGUA, CH = 1, 32
IDX = np.array([2, 19, 14, 12, 8, 13, 6, 10, 21, 11], np.uint8)   # relva folhas terra lama rocha penhasco areia musgo pico seixo
X0 = Z0 = -512; Y0 = -32; NX = NZ = 1024                           # celulas de 4 studs; Y0 alinhado aos blocos de 32

@njit(cache=True)
def colunas(blocos, M, O, L, base, tx, tz, idx):
    hh, aa, mm = blocos; B = 256
    for sz in range(8):
        for sx in range(8):
            lo, hi = 1e9, 0.
            for z in range(32):
                for x in range(32):
                    i, j = sx * 32 + x + 1, sz * 32 + z + 1
                    v = hh[j, i] / 64.; lo = min(lo, v, hh[j, i + 1] / 64., hh[j, i - 1] / 64., hh[j + 1, i] / 64., hh[j - 1, i] / 64.); hi = max(hi, v, aa[j - 1, i - 1] / 64.)
            y1, y2 = max(int(np.floor(lo / 4)) - 3, 0), int(np.floor(hi / 4)) + 4
            for z in range(32):
                for x in range(32):
                    i, j = sx * 32 + x + 1, sz * 32 + z + 1
                    v, w = hh[j, i] / 64., aa[j - 1, i - 1] / 64.
                    gx, gz = (hh[j, i + 1] / 64. - hh[j, i - 1] / 64.) / 8, (hh[j + 1, i] / 64. - hh[j - 1, i] / 64.) / 8
                    c = max(1 / np.sqrt(1 + gx * gx + gz * gz), .3); X, Z = tx * B + i - 1, tz * B + j - 1
                    for y in range(y1): M[base + y, Z, X] = 8; O[base + y, Z, X] = 255
                    for y in range(y1, y2):
                        yb = y * 4; o = min(max(.5 + (v - yb - 2) / 4 * c, 0.), 1.)
                        if o < .02: o = 0.
                        l = min(max((w - yb) / 4, 0.), 1.) if w > 0 else 0.
                        bo, bl = int(np.floor(o * 255 + .5)), int(np.floor(l * 255 + .5))
                        if bo > 0: M[base + y, Z, X] = idx[mm[j - 1, i - 1]]; O[base + y, Z, X] = bo; L[base + y, Z, X] = 0 if bo == 255 else bl
                        elif bl > 0: M[base + y, Z, X] = 1; O[base + y, Z, X] = bl

@njit(cache=True)
def caverna(M, O, L, e, a, t, r):
    k = 0
    for y in range(t[1]):
        for z in range(t[2]):
            for x in range(t[0]):
                n1, n2 = r[k], r[k + 1]; k += 2
                cy, cz, cx = a[1] + y + 32, a[2] + z + 512, a[0] + x + 512
                m, o = M[cy, cz, cx], O[cy, cz, cx]
                if m <= 1: continue
                px, py, pz = (a[0] + x) * 4 + 2, (a[1] + y) * 4 + 2, (a[2] + z) * 4 + 2; s = 1e9
                for q in range(len(e)):
                    dx, dy, dz = px - e[q, 0], (py - e[q, 1]) * 1.15, pz - e[q, 2]
                    s = min(s, max(np.sqrt(dx * dx + dy * dy + dz * dz) - e[q, 3], (e[q, 1] - e[q, 3] * .42) - py))
                s += 2.6 * n1
                if s < 7:
                    v = min((o + 1) / 256., min(max(.5 + s / 4, 0.), 1.)); l = L[cy, cz, cx]
                    bo = 0 if v < .02 else int(np.floor(v * 255 + .5))
                    if bo > 0: M[cy, cz, cx] = 13 if n2 > .1 else 8; O[cy, cz, cx] = bo; L[cy, cz, cx] = 0 if bo == 255 else l
                    elif l > 0: M[cy, cz, cx] = 1; O[cy, cz, cx] = l; L[cy, cz, cx] = 0
                    else: M[cy, cz, cx] = 0; O[cy, cz, cx] = 0; L[cy, cz, cx] = 0

@njit(cache=True)
def codifica(m, o, l, out):   # um bloco de 32^3 na ordem y, z, x
    n, p, N = 0, 0, m.size
    while p < N:
        a, b, w = m[p], o[p], l[p]
        if a == 0: b, w = 255, 0
        elif a == 1 or b == 255: w = 0
        f = a | (0 if b == 255 else 64)
        if w:
            out[n] = f | 128; out[n + 1] = b; out[n + 2] = 0; out[n + 3] = w; n += 4; p += 1; continue
        c = 1
        while c < 256 and p + c < N:
            a2, b2, w2 = m[p + c], o[p + c], l[p + c]
            if a2 == 0: b2, w2 = 255, 0
            elif a2 == 1 or b2 == 255: w2 = 0
            if a2 != a or b2 != b or w2: break
            c += 1
        out[n] = f | (128 if c > 1 else 0); n += 1
        if b != 255: out[n] = b; n += 1
        if c > 1: out[n] = c - 1; n += 1
        p += c
    return n

def delta(chave, ant): return b"".join(bytes(((c - p) >> (24 - 8 * k)) & 255 for c, p in zip(chave, ant)) for k in range(4))

def smooth(M, O, L, org=(-16, -1, -16)):
    out, buf, ant = [b"\x01\x05"], np.empty(CH ** 3 * 4, np.uint8), (0, 0, 0); ny, nz, nx = (s // CH for s in M.shape)
    for x in range(nx):
        for y in range(ny):
            for z in range(nz):
                s = np.s_[y * CH:y * CH + CH, z * CH:z * CH + CH, x * CH:x * CH + CH]; m = M[s]
                if not m.any(): continue
                n = codifica(np.ascontiguousarray(m).ravel(), np.ascontiguousarray(O[s]).ravel(), np.ascontiguousarray(L[s]).ravel(), buf)
                k = (x + org[0], y + org[1], z + org[2]); out += [delta(k, ant), buf[:n].tobytes()]; ant = k
    return b"".join(out)

def fisica(M, org):   # blocos de 8^3: 0 superficie, 1 so agua, 2 so solido; olha 1 celula alem da borda
    P = np.pad(M, 8); tipo = [(P == 0), (P == 1), (P > 1)]; ny, nz, nx = (s // 8 for s in P.shape); tem = []
    for t in tipo:
        v = maximum_filter(t, size=3, mode="nearest") if False else t; Q = np.zeros((ny, nz, nx), bool)
        q = np.pad(v, 1, mode="edge" if t is tipo[0] else "constant")
        for dy in (0, 1, 2):
            for dz in (0, 1, 2):
                for dx in (0, 1, 2):   # janela de 10 celulas = uniao de tres janelas de 8 deslocadas de -1, 0 e +1
                    Q |= q[dy:dy + ny * 8, dz:dz + nz * 8, dx:dx + nx * 8].reshape(ny, 8, nz, 8, nx, 8).any((1, 3, 5))
        tem.append(Q)
    a, w, s = tem; out = [b"\x02\x03"]
    for L in ((a.astype(int) + w + s) > 1, w & ~a & ~s, s & ~a & ~w):
        ks = sorted((int(x) + org[0] - 1, int(y) + org[1] - 1, int(z) + org[2] - 1) for y, z, x in np.argwhere(L)); ant = (0, 0, 0); out.append(len(ks).to_bytes(4, "big"))
        for k in ks: out.append(delta(k, ant)); ant = k
    return b"".join(out)

def le(b):   # leitor do SmoothGrid, para conferir
    p, cur, R = 2, [0, 0, 0], {}; E = 1 << b[1]
    while p < len(b):
        for a in range(3): cur[a] = (cur[a] + int.from_bytes(bytes(b[p + k * 3 + a] for k in range(4)), "big") + 2 ** 31) % 2 ** 32 - 2 ** 31
        p += 12; i = 0; m, o, l = (np.zeros(E ** 3, np.uint8) for _ in range(3))
        while i < E ** 3:
            f = b[p]; p += 1; oc = 255; n, w = 1, 0
            if f & 64: oc = b[p]; p += 1
            if f & 128:
                c = b[p]; p += 1
                if c: n = c + 1
                else: w = b[p]; p += 1
            m[i:i + n] = f & 63; o[i:i + n] = oc if f & 63 else 0; l[i:i + n] = w; i += n
        assert i == E ** 3; R[tuple(cur)] = tuple(v.reshape(E, E, E) for v in (m, o, l))
    return R

if __name__ == "__main__":
    BL, MJ, RU, SAI = sys.argv[1:5]; M, O, L = (np.zeros((7 * 32, NZ, NX), np.uint8) for _ in range(3))
    for tx in range(4):
        for tz in range(4):
            b = open(f"{BL}/b_{tx}_{tz}.bin", "rb").read(); a = 258 * 258 * 2; w = a + 65536 * 2
            colunas((np.frombuffer(b[:a], "<u2").reshape(258, 258).astype(np.float64), np.frombuffer(b[a:w], "<u2").reshape(256, 256).astype(np.float64), np.frombuffer(b[w:], np.uint8).reshape(256, 256).copy()), M, O, L, 16, tx, tz, IDX)
    print("antes das cavernas", int(np.count_nonzero(M)))
    for n, c in enumerate(json.load(open(MJ))["cavernas"], 1):
        r = open(f"{RU}/cav{n}.bin", "rb").read(); k = np.frombuffer(r[:24], "<i4"); caverna(M, O, L, np.array(c["esferas"], float), k[:3].copy(), k[3:].copy(), np.frombuffer(r[24:], "<f4").copy())
    print("celulas", int(np.count_nonzero(M)), "| topo", int(np.argwhere(M.any((1, 2))).max()), "de", M.shape[0]); S = smooth(M, O, L); F = fisica(M, (-64, -4, -64))
    open(f"{SAI}/SmoothGrid.bin", "wb").write(S); open(f"{SAI}/PhysicsGrid.bin", "wb").write(F); print("SmoothGrid", len(S), "PhysicsGrid", len(F))
    R = le(S); dif = 0
    for (x, y, z), (m, o, l) in R.items():
        s = np.s_[(y + 1) * 32:(y + 2) * 32, (z + 16) * 32:(z + 17) * 32, (x + 16) * 32:(x + 17) * 32]; dif += int((m != M[s]).sum() + ((o != O[s]) & (m > 0)).sum() + ((l != L[s]) & (m > 1) & (o < 255)).sum())
    print("relido:", len(R), "blocos,", sum(int(np.count_nonzero(v[0])) for v in R.values()), "celulas,", dif, "diferencas")
