"""Motor de animacao do Gladiator Legacy: poses-chave -> esqueleto R15 quadro a quadro.
Eixos do Roblox: +X direita do personagem, +Y cima, -Z frente. Quem escreve a coreografia usa (direita, cima, frente).
A arma manda: a pose diz onde o punho esta e para onde a lamina aponta, e os bracos alcancam por conta (IK). Assim a mao nunca solta do cabo.
"""
import numpy as np
FPS = 60
# ---------- esqueleto: pai, C0, C1, tamanho (o mesmo boneco R15 em que os equipamentos foram medidos) ----------
OSSOS = [("LowerTorso", "HumanoidRootPart", (0, -1, 0), (0, -.2002, 0), (1.991, .401, 1.004)), ("UpperTorso", "LowerTorso", (0, .2003, 0), (0, -.849, 0), (1.943, 1.698, 1.004)), ("Head", "UpperTorso", (0, .849, 0), (0, -.5758, 0), (1.2, 1.2, 1.2))]
for l, s in (("Left", -1), ("Right", 1)):
    OSSOS += [(l + "UpperArm", "UpperTorso", (s * .9716, .5975, 0), (-s * .5005, .4189, 0), (1.001, 1.242, 1.002)), (l + "LowerArm", l + "UpperArm", (0, -.355, 0), (0, .2748, 0), (1.001, 1.118, 1.002)), (l + "Hand", l + "LowerArm", (0, -.532, 0), (0, .1316, 0), (.984, .316, 1.028)),
              (l + "UpperLeg", "LowerTorso", (s * .4979, -.2002, 0), (0, .4714, 0), (.993, 1.363, .973)), (l + "LowerLeg", l + "UpperLeg", (0, -.449, 0), (0, .413, 0), (.993, 1.301, .973)), (l + "Foot", l + "LowerLeg", (0, -.5965, 0), (0, .106, 0), (1.009, .312, 1.001))]
NOMES = [o[0] for o in OSSOS]; PAI = {o[0]: o[1] for o in OSSOS}; C0 = {o[0]: np.array(o[2], float) for o in OSSOS}; C1 = {o[0]: np.array(o[3], float) for o in OSSOS}; TAM = {o[0]: np.array(o[4], float) for o in OSSOS}
ALTO = 3.1921      # centro do HumanoidRootPart acima do chao
OMBRO = C0["RightUpperArm"]; COT = np.array([.5005, -.7739, 0]); ANTE = .8068; PALMA = .2816; COXA = .9204; CANELA = 1.0095; TORN = .262
# ---------- contas ----------
def rx(a): a = np.radians(np.asarray(a, float)); c, s, o, i = np.cos(a), np.sin(a), np.zeros_like(a), np.ones_like(a); return np.stack([i, o, o, o, c, -s, o, s, c], -1).reshape(a.shape + (3, 3))
def ry(a): a = np.radians(np.asarray(a, float)); c, s, o, i = np.cos(a), np.sin(a), np.zeros_like(a), np.ones_like(a); return np.stack([c, o, s, o, i, o, -s, o, c], -1).reshape(a.shape + (3, 3))
def rz(a): a = np.radians(np.asarray(a, float)); c, s, o, i = np.cos(a), np.sin(a), np.zeros_like(a), np.ones_like(a); return np.stack([c, -s, o, s, c, o, o, o, i], -1).reshape(a.shape + (3, 3))
def vz(M, v): return np.einsum("...ij,...j->...i", M, v)
def T(M): return np.swapaxes(M, -1, -2)
def norma(v): return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
def rv(v):      # vetor de giro -> matriz
    v = np.asarray(v, float); a = np.linalg.norm(v, axis=-1)[..., None, None]; k = v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12); z = np.zeros(v.shape[:-1])
    K = np.stack([z, -k[..., 2], k[..., 1], k[..., 2], z, -k[..., 0], -k[..., 1], k[..., 0], z], -1).reshape(v.shape[:-1] + (3, 3)); return np.eye(3) + np.sin(a) * K + (1 - np.cos(a)) * (K @ K)
def vr(M):      # matriz -> vetor de giro
    q = quat(M); q = np.where(q[..., :1] < 0, -q, q); s = np.linalg.norm(q[..., 1:], axis=-1); a = 2 * np.arctan2(s, q[..., 0]); return q[..., 1:] * (a / np.maximum(s, 1e-12))[..., None]
def quat(M):
    M = np.asarray(M, float); m = M.reshape(-1, 3, 3); q = np.empty((len(m), 4)); t = np.stack([m[:, 0, 0] + m[:, 1, 1] + m[:, 2, 2], m[:, 0, 0] - m[:, 1, 1] - m[:, 2, 2], m[:, 1, 1] - m[:, 0, 0] - m[:, 2, 2], m[:, 2, 2] - m[:, 0, 0] - m[:, 1, 1]], 1); k = t.argmax(1); r = np.sqrt(np.maximum(1 + t[np.arange(len(m)), k], 1e-12)); s = .5 / r
    a, b, c = m[:, 2, 1] - m[:, 1, 2], m[:, 0, 2] - m[:, 2, 0], m[:, 1, 0] - m[:, 0, 1]; d, e, f = m[:, 0, 1] + m[:, 1, 0], m[:, 0, 2] + m[:, 2, 0], m[:, 1, 2] + m[:, 2, 1]; h = r / 2
    for i, v in enumerate(((h, a * s, b * s, c * s), (a * s, h, d * s, e * s), (b * s, d * s, h, f * s), (c * s, e * s, f * s, h))): w = k == i; q[w] = np.stack(v, 1)[w]
    return q.reshape(M.shape[:-2] + (4,))
def giro(turn, lean, tilt): return ry(-np.asarray(turn, float)) @ rx(-np.asarray(lean, float)) @ rz(-np.asarray(tilt, float))      # vira a direita, inclina a frente, tomba a direita
W0 = np.array([[1., 0, 0], [0, 0, 1], [0, -1, 0]]); GR = W0      # lamina para a frente, fio para baixo (igual ao encaixe da mao do Roblox)
def lam(turn, up, fio=0): return ry(-np.asarray(turn, float)) @ rx(np.asarray(up, float)) @ rz(-np.asarray(fio, float)) @ W0      # fio: 0 corta para baixo, 90 para a esquerda, -90 para a direita
PUXA = 1.0      # studs que a corda do arco anda quando puxa = 1
def mira(turn, up, fio=0, tomba=0): return ry(-np.asarray(turn, float)) @ rz(-np.asarray(tomba, float)) @ rx(np.asarray(up, float)) @ rz(-np.asarray(fio, float)) @ W0      # lam com a arma deitada para o lado
def suave(x, s):      # alisa no tempo; s em quadros
    if s <= 0: return x
    n = int(np.ceil(s * 3)); k = np.exp(-.5 * (np.arange(-n, n + 1) / s) ** 2); k /= k.sum(); y = np.concatenate([np.repeat(x[:1], n, 0), x, np.repeat(x[-1:], n, 0)]); return np.stack([np.convolve(y[:, i], k, "valid") for i in range(x.shape[1])], 1)
def suaveciclo(x, s):
    n = int(np.ceil(s * 3)); k = np.exp(-.5 * (np.arange(-n, n + 1) / s) ** 2); k /= k.sum(); y = np.concatenate([x[-n - 1:-1], x, x[1:n + 1]]); return np.stack([np.convolve(y[:, i], k, "valid") for i in range(x.shape[1])], 1)
def nucleo(n, s, ciclo=False):
    i = np.arange(n); d = np.abs(i[:, None] - i[None]); d = np.minimum(d, (n - 1) - d) if ciclo else d; return np.exp(-.5 * (d / s) ** 2)
def espalha(v, W):
    """A correcao vale inteira no pior quadro e se desmancha suave nos vizinhos. Empurroes contrarios se anulam."""
    m = np.linalg.norm(v, axis=1)
    if m.max() < 1e-7: return v * 0
    return (W * m).max(1)[:, None] * (W @ v) / np.maximum(W @ m, 1e-9)[:, None]
def macio(s): s = np.clip(s, 0, 1); return s * s * (3 - 2 * s)
# ---------- canais: chaves no tempo, curva que so passa do ponto quando a proxima chave segue na mesma direcao ----------
def _tang(t, d, ciclo):      # d = diferenca entre chaves (n-1, k); tangente por chave
    n = len(t); h = np.diff(t); v = d / h[:, None]; m = np.zeros((n, d.shape[1]))
    def une(a, b, ha, hb):
        na, nb = np.linalg.norm(a), np.linalg.norm(b)
        if na < 1e-9 or nb < 1e-9: return a * 0
        c = a @ b / (na * nb)
        if c <= 0: return a * 0
        r = (a * hb + b * ha) / (ha + hb); nr = np.linalg.norm(r); lim = 2.4 * min(na, nb) * c ** .5; return r * min(1, lim / max(nr, 1e-9))
    for i in range(1, n - 1): m[i] = une(v[i - 1], v[i], h[i - 1], h[i])
    if ciclo: m[0] = m[-1] = une(v[-1], v[0], h[-1], h[0])
    return m
def canal(ch, ts, rot=False, ciclo=False):
    t = np.array([c[0] for c in ch], float); V = [np.asarray(c[1], float) for c in ch]; ts = np.clip(ts, t[0], t[-1])
    if len(t) == 1: return np.repeat(V[0][None], len(ts), 0)
    i = np.clip(np.searchsorted(t, ts, "right") - 1, 0, len(t) - 2); h = np.diff(t)[i]; s = (ts - t[i]) / h
    if not rot:
        V = np.stack(V); m = _tang(t, np.diff(V, axis=0), ciclo); s, h = s[:, None], h[:, None]; return (2 * s ** 3 - 3 * s ** 2 + 1) * V[i] + (s ** 3 - 2 * s ** 2 + s) * h * m[i] + (-2 * s ** 3 + 3 * s ** 2) * V[i + 1] + (s ** 3 - s ** 2) * h * m[i + 1]
    V = np.stack(V); d = vr(V[1:] @ T(V[:-1])); m = _tang(t, d, ciclo); A, D = V[i], V[i + 1]; hh = h[:, None]; B = rv(m[i] * hh / 3) @ A; C = rv(-m[i + 1] * hh / 3) @ D; s = s[:, None]
    def mix(a, b): return rv(vr(b @ T(a)) * s) @ a
    ab, bc, cd = mix(A, B), mix(B, C), mix(C, D); return mix(mix(ab, bc), mix(bc, cd))
# ---------- pernas e bracos ----------
def perna(H, A, frente):
    """H quadril, A tornozelo, frente = para onde o joelho dobra. Devolve giro da coxa e da canela."""
    d = A - H; D = np.clip(np.linalg.norm(d, axis=-1), .35, COXA + CANELA - 1e-4); u = norma(d); f = norma(frente - (frente * u).sum(-1, keepdims=True) * u); a = np.arccos(np.clip((COXA ** 2 + D ** 2 - CANELA ** 2) / (2 * COXA * D), -1, 1))[..., None]
    K = H + COXA * (np.cos(a) * u + np.sin(a) * f); lado = np.cross(f, -u)      # eixo x do osso: direita
    def osso(a, b): y = norma(a - b); x = norma(lado - (lado * y).sum(-1, keepdims=True) * y); return np.stack([x, y, np.cross(x, y)], -1)
    return osso(H, K), osso(K, H + u * D[..., None]), K
ALC = np.sqrt(COT[0] ** 2 + (-COT[1] + ANTE) ** 2)
def alcance(D): c = (D ** 2 - COT @ COT - ANTE ** 2) / (2 * -COT[1] * ANTE); return np.arccos(np.clip(c, -1, 1))
def braco(S, W, Rp, lado, sobe):
    """S ombro, W punho, Rp giro do peito, lado 1 direita / -1 esquerda, sobe = graus que o cotovelo abre para fora. Devolve giro do braco e do antebraco."""
    d = W - S; D = np.clip(np.linalg.norm(d, axis=-1), .55, ALC - 1e-3); b = alcance(D); P = np.stack([np.full_like(b, lado * COT[0]), COT[1] - ANTE * np.cos(b), -ANTE * np.sin(b)], -1); u = norma(d); uc = vz(T(Rp), u)
    wd, wu = np.maximum(0, -uc[..., 1]) ** 2, np.maximum(0, uc[..., 1]) ** 2; p = vz(Rp, np.stack([np.full_like(wd, lado * .35), -1 + .9 * wd, .15 + .9 * wd - 1.0 * wu], -1)); p = norma(p - (p * u).sum(-1, keepdims=True) * u)
    sobe = np.asarray(sobe, float); p = vz(rv(u * np.radians(sobe * -lado)[..., None]), p)      # girar para fora
    # base do braco: P -> u, cotovelo (-z do dobro) -> p
    k = norma(P); z = np.broadcast_to(np.array([0., 0, 1]), k.shape); e = norma(z - (z * k).sum(-1, keepdims=True) * k); A = np.stack([k, e, np.cross(k, e)], -1); B = np.stack([u, p, np.cross(u, p)], -1); Ru = B @ T(A); return Ru, Ru @ rx(np.degrees(b))
def torce(Rl, Rh, parte=.55):
    """Reparte a torcao da mao com o antebraco, como no corpo de verdade. Devolve o antebraco torcido e o angulo que sobra no punho."""
    q = quat(T(Rl) @ Rh); q = np.where(q[..., :1] < 0, -q, q); a = 2 * np.arctan2(q[..., 2], q[..., 0]); a = (a + np.pi) % (2 * np.pi) - np.pi
    if a.ndim == 1 and len(a) > 2: a = np.unwrap(a); a -= 2 * np.pi * np.round(a.mean() / (2 * np.pi))      # sem dar a volta inteira de um quadro para o outro
    R2 = Rl @ ry(np.degrees(a * parte)); r = vr(T(R2) @ Rh); return R2, np.degrees(np.linalg.norm(r, axis=-1))
def caixa(P, M, c, t, folga=0.):
    """Quanto cada ponto entrou na caixa (N,K,3): vetor que tira ele dali."""
    l = (P - c[:, None]) @ M; h = t / 2 + folga; v = np.zeros_like(l); n, k = np.nonzero((np.abs(l) < h).all(-1))
    if len(n):
        x = l[n, k]; f = h - np.abs(x); e = f.argmin(1); i = np.arange(len(n)); w = np.zeros_like(x); w[i, e] = f[i, e] * np.where(x[i, e] >= 0, 1, -1); v[n, k] = np.einsum("mij,mj->mi", M[n], w)
    return v
# ---------- corretor: todos os contatos do clipe resolvidos juntos, com a correcao escrita em poucas curvas suaves ----------
VIES = {"Head": (1.15, 1.15, 1., 2.5, 1.5, 1.), "UpperTorso": (1.15, 1.15, 1.7, 2.2, 1.7, 1.), "LowerTorso": (1.1, 1.1, 2.2, 2.2, 1.6, 1.)}      # preco de sair por +x, -x, +y, -y, +z (costas), -z (frente)
def saida(P, M, c, t, folga, W, vies=(1., 1., 2.2, 2.2, 1.25, 1.), fora=None, lembra=None):
    """Por qual face da caixa a arma inteira sai mais barato; todos os pontos saem por ela. Devolve distancia e normal por ponto."""
    l = (P - c[:, None]) @ M; h = t / 2 + folga; al = h - np.abs(l); d = (al > 0).all(-1)
    if fora is not None: d &= ~fora
    if not d.any(): return None
    need = np.concatenate([h - l, h + l], -1)[..., [0, 3, 1, 4, 2, 5]]; custo = np.where(d[..., None], need, 0).max(1) * np.array(vies); tem = d.any(1); custo = W[:, tem] @ custo[tem] + 1e-9 * np.arange(6)
    if lembra is not None:      # guarda a escolha entre as voltas, para nao ficar indo e vindo
        if "c" in lembra: custo = custo + .8 * lembra["c"]
        lembra["c"] = custo
    f = custo.argmin(1); i = np.arange(len(f)); eixo = f // 2; sinal = np.where(f % 2 == 0, 1., -1.); n = M[i, :, eixo] * sinal[:, None]
    return np.where(d, need[i, :, f], 0), n, np.where(d, al.min(-1), 0).max(1)
def curvas(N, passo, ciclo):
    """Base de B-splines cubicas: N quadros x K curvas."""
    K = max(4, int(round((N - 1) / passo))) if ciclo else max(2, int(round((N - 1) / passo)) + 1); x = np.arange(N) / (N - 1) * (K if ciclo else K - 1); k = np.arange(K) if ciclo else np.arange(-1, K + 1); d = x[:, None] - k[None]
    if ciclo: d = (d + K / 2) % K - K / 2
    a = np.abs(d); B = np.where(a < 1, 2 / 3 - a ** 2 + a ** 3 / 2, np.where(a < 2, (2 - a) ** 3 / 6, 0)); B /= B.sum(1, keepdims=True); n = B.shape[1]; D = np.eye(n) * -2 + np.eye(n, k=1) + np.eye(n, k=-1)
    if ciclo: D[0, -1] = D[-1, 0] = 1
    else: D = D[1:-1]
    return B, D.T @ D
def resolve_contatos(B, L, x, A, b, mu, kappa, freio=.3, firme=1.):
    """Passo de Gauss-Newton. A (N,6,6), b (N,6) por quadro; x (K,6) atual."""
    K = B.shape[1]; H = np.einsum("nij,nk->nkij", A, B).reshape(len(B), -1); H = (B.T @ H).reshape(K, K, 6, 6).transpose(0, 2, 1, 3).reshape(K * 6, K * 6); E = np.array([1, 1, 1, .5, .5, .5]); R = np.kron(kappa * L, np.diag(E)) + np.kron(mu * (B.T @ B), np.diag([1, 1, 1, 2 * firme, 2 * firme, 2 * firme])); g = (B.T @ b).reshape(-1) - R @ x.reshape(-1); return np.linalg.solve(H + R + np.kron(freio * (B.T @ B) + np.eye(K) * 1e-6, np.diag([1, 1, 1, 1.6, 1.6, 1.6])), g).reshape(K, 6)
def desliza(custo, preco):
    """Melhor caminho da segunda mao no cabo (programacao dinamica). custo (N, estados)."""
    N, K = custo.shape; i = np.arange(K); tr = preco * (i[:, None] - i[None]) ** 2; F = custo[0].copy(); ant = np.zeros((N, K), int)
    for n in range(1, N): s = F[None] + tr; ant[n] = s.argmin(1); F = s[i, ant[n]] + custo[n]
    r = np.empty(N, int); r[-1] = F.argmin()
    for n in range(N - 1, 0, -1): r[n - 1] = ant[n, r[n]]
    return r
