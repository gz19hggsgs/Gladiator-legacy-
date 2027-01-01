"""Mapa do Gladiator Legacy: tudo que define o mundo fica aqui. Mesma semente = mesmo mapa.
Eixos do Roblox: X = leste, Z = sul, Y = altura. Centro em (0, 0)."""
SEMENTE = 7141
LADO = 4096          # studs
CEL = 4              # studs por voxel
N = LADO // CEL
Y_MIN = -64          # base do terreno solido

# nome: (x, z, raio)
CIDADES = {
    "Arena": (0, 0, 280),
    "Valdora": (350, 1150, 210),
    "Silverbrook": (-950, 880, 210),
    "Ironhold": (450, -1180, 200),
    "Stonehaven": (1250, -350, 200),
    "Eldoria": (-1150, -650, 200),
    "Ravenwood": (1150, 650, 200),
}
MASMORRAS = {
    "Masmorra01": (-1620, -1500, 70), "Masmorra02": (60, -1790, 70), "Masmorra03": (1180, -1560, 70),
    "Masmorra04": (1760, -830, 70), "Masmorra05": (1800, 330, 70), "Masmorra06": (1560, 1400, 70),
    "Masmorra07": (640, 1770, 70), "Masmorra08": (-1260, 1640, 70), "Masmorra09": (-1790, 620, 70),
    "Masmorra10": (-1800, -420, 70),
}
RESERVAS = {**CIDADES, **MASMORRAS}

# lagos: nome: (x, z, raio x, raio z, nivel ou None = acompanha o relevo, profundidade)
LAGOS = {
    "LagoEspelho": (-430, 1290, 285, 215, 34, 26),
    "LagoDaCoroa": (-260, -1590, 115, 85, 268, 18),
    "LagoaDosJuncos": (1560, 880, 95, 75, None, 10),
    "LagoaVelha": (-1480, 120, 90, 110, None, 10),
}

# rios, da nascente para a foz. meia largura na nascente e na foz; queda = profundidade de desfiladeiro
# que o rio aguenta antes de virar cachoeira; foz = lago, rio ou nivel
RIOS = {
    "RioAurin": dict(pontos=[(-260, -1560), (-330, -1380), (-480, -1230), (-640, -1060), (-610, -800), (-690, -560),
                             (-590, -290), (-500, -40), (-540, 220), (-660, 480), (-600, 760), (-500, 1000), (-450, 1180)],
                     larg=(11, 25), queda=42, maior=122, foz="LagoEspelho", meandro=44),
    "RioAurinSul": dict(pontos=[(-520, 1400), (-640, 1540), (-700, 1690), (-780, 1840), (-800, 2047)],
                        larg=(24, 30), queda=60, foz=24, meandro=14),
    "RioPrata": dict(pontos=[(1690, -1080), (1500, -960), (1240, -820), (960, -690), (720, -560), (430, -500), (120, -470),
                             (-180, -440), (-400, -330), (-590, -290)],
                     larg=(6, 15), queda=34, foz="RioAurin", meandro=46),
    "RiachoDaBruma": dict(pontos=[(1560, 880), (1430, 1010), (1180, 1080), (930, 1200), (760, 1420), (480, 1500), (160, 1470),
                                  (-120, 1380), (-260, 1330)],
                          larg=(6, 12), queda=26, foz="LagoEspelho", meandro=26),
    "RiachoVelho": dict(pontos=[(-1480, 120), (-1290, 190), (-1080, 330), (-900, 420), (-660, 480)],
                        larg=(5, 9), queda=24, foz="RioAurin", meandro=32),
    "RiachoDoPico": dict(pontos=[(960, -1740), (900, -1560), (800, -1380), (830, -1180), (760, -960), (720, -760), (720, -560)],
                         larg=(4, 8), queda=34, foz="RioPrata", meandro=26),
    "RiachoDasPedras": dict(pontos=[(-1560, -980), (-1400, -900), (-1420, -640), (-1280, -380), (-1010, -330), (-690, -560)],
                            larg=(4, 7), queda=24, foz="RioAurin", meandro=14),
}

# agulhas e rochedos isolados: (x, z, raio, altura)
ROCHEDOS = [
    (690, 130, 46, 96), (752, 188, 34, 70), (640, 205, 28, 52), (735, 72, 24, 44),
    (-250, 640, 40, 58), (-205, 690, 26, 36),
    (-1190, -60, 48, 84), (-1130, -18, 30, 50),
    (980, 210, 36, 66), (1500, -60, 52, 104), (1560, -20, 30, 62),
    (160, 620, 24, 30), (-880, 1330, 40, 72), (-930, 1290, 26, 44), (1010, 1480, 44, 80),
]

# serras e colinas do interior: (x, z, meio comprimento, meia largura, giro em graus, altura)
COLINAS = [
    (170, -830, 340, 150, 8, 135), (-930, -130, 270, 130, -32, 130), (1400, 160, 320, 170, 64, 185), (150, 640, 330, 125, 14, 88),
    (790, -130, 230, 140, -24, 82), (-1260, 1270, 290, 190, 22, 150), (760, 960, 190, 120, 40, 96), (-250, -960, 210, 120, 82, 98),
    (690, 430, 170, 130, 5, 66), (-240, 800, 150, 90, -20, 52), (1120, -1010, 240, 120, 30, 120), (-1330, -1180, 260, 150, -18, 140), (-700, 130, 0, 0, 0, 0),
]
