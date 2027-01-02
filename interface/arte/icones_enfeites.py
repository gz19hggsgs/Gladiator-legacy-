"""Enfeites da tela de equipamentos: pedestal de pedra roxa com filete de ouro e elmo dourado com louros."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estojo import *
novo("Enfeites", "fantasia", 31); LILAS = tinta("pedra", "#5d4878", rachaduras=1); LILAS2 = tinta("pedra", "#483662", rachaduras=.5)
def louro(p, s, r, x0, y, z0, a0, a1, n, k, tinta_, gr=.05):
    """ramo em arco com pares de folhas. s = lado, r = raio, a = graus a partir de cima"""
    tubo(p + f"lt{s}", [(x0 + s * math.sin(math.radians(a0 + (a1 - a0) * i / 8)) * r, y, math.cos(math.radians(a0 + (a1 - a0) * i / 8)) * r + z0) for i in range(9)], gr, n=14, lados=6, tinta=tinta_)
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * (i + .35) / n)
        for q in (1, -1): f = placa(p + f"lf{s}{i}{q}", [(0, 0, 1), (.25 * k, .40 * k), (.04 * k, .88 * k, 1), (-.21 * k, .42 * k)], .14 * k, centro=False, suave=3, bisel=.04 * k, tinta=tinta_); mover(f, rot=(0, s * (math.degrees(a) - 90 + 40 * q), 0), pos=(x0 + s * math.sin(a) * r, y - .06 * k * q, math.cos(a) * r + z0))
# a camera e a mesma da janela 3D do jogo: 9 graus para baixo, lente de 30 graus
with icone("Pedestal", 0, (0, -1, .1584), .995, 2, 67.18) as p:
    torno(p + "base", [(3.06, 0), (3.14, .08), (3.14, .30), (2.98, .80)], 48, bisel=.05, tinta=LILAS2); torno(p + "tampo", [(2.94, .78), (3.02, .88), (3.02, 1.08), (2.92, 1.18)], 48, bisel=.05, tinta=LILAS)
    def frente(a, z, r): a = math.radians(a); return (math.sin(a) * r, -math.cos(a) * r, z)
    ponto = lambda a, z: frente(a, z, 3.14 - max(0, z - .30) * .292)
    L = [ponto(a, .60) for a in range(-180, -43, 6)] + [ponto(-38, .32), ponto(-30, .24)] + [ponto(a, .24) for a in range(-24, 25, 6)] + [ponto(30, .24), ponto(38, .32)] + [ponto(a, .60) for a in range(44, 181, 6)]
    tubo(p + "filete", L, .042, n=220, lados=6, tinta=OURO); tubo(p + "filete2", [frente(a, .84, 2.95) for a in range(-180, 181, 6)], .035, n=160, lados=6, tinta=OURO)
    for s in (1, -1): louro(p, s, .33, 0, -3.19, .50, 160, 24, 7, .20, OURO, .022)
with icone("ElmoOuro", 0, (0, -1, .05), .97, 1) as p:
    OU2 = tinta("ouro", "#d99a34"); L = [torno(p + "h", [(1.02, -.95), (1.16, -.2), (1.14, .55), (.86, 1.15), (.42, 1.45), (.03, 1.55)], 26, suave=6, tinta=OU2)]; escavar(L[0], [(-.80, .30, 1), (.80, .30, 1), (.74, -.16), (.24, -.22, 1), (.20, -1.2, 1), (-.20, -1.2, 1), (-.24, -.22, 1), (-.74, -.16)], (0, 0), fundo=.35, buraco="#1a1220")
    for s in (1, -1): placa(p + f"bo{s}", [(s * .26, -.28, 1), (s * .98, -.20), (s * 1.02, -.85), (s * .62, -1.62, 1), (s * .30, -1.35)], .26, centro=False, suave=3, bisel=.08, pos=(0, -1.0, 0), tinta=OU2); placa(p + f"so{s}", [(0, .20, 1), (s * .9, .62), (s * 1.22, .60, 1), (s * .95, .28), (s * .14, -.10, 1)], .24, centro=False, suave=3, bisel=.06, pos=(0, -1.12, .12), tinta=OURO); louro(p, s, 1.86, 0, .55, .05, 150, 26, 7, .92, OURO, .08)
    faixa(p + "fx", [(0, -1.20, .45), (0, -1.02, .98), (0, -.5, 1.42), (0, .3, 1.52)], .30, .14, tinta=OURO); gema(p + "j", .2, .16, 8, pos=(0, -1.28, .62), tinta=gem("#a65cff", .5)); placa(p + "cr", [(-.95, 1.05, 1), (-1.55, 1.15), (-1.45, 1.95), (-.75, 2.55), (.3, 2.65), (1.3, 2.2), (1.7, 1.2), (1.6, .2, 1), (1.05, .9), (.3, 1.5), (-.4, 1.45)], .74, centro=False, suave=4, bisel=.16, rot=(0, 0, 90), tinta=tinta("pelo", "#c98a2c", cor2="#ffdf8a", eixo="z"))
revela(PASTA)
