"""Katana Lunar: o fio so aparece inteiro sob luar."""
# IDEIA     a guarda e uma lua minguante aberta; as fases da lua correm acesas pela lamina e o coelho da lua vigia, pendurado no cordao
# SILHUETA  lamina longa e curva, arco de lua enorme no lugar da guarda, coelho balancando no fim do cabo
# CORES     60 aco azulado #7f8fb4 | 30 lilas #5a4a8c, marfim | 10 luar #bfe9ff
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("KatanaLunar", "fantasia", 5); N = "KatanaLunar"; Z = 1.62
LUA = metal("#c9cfe6", "#ffffff", "#7d86ad"); SEDA = tinta("couro", "#5a4590"); CREME = tinta("tecido", "#eae2ee")
L = lamina("lam", 3.75, .50, .17, "katana", fio=.40, sulco=0, arquear=-.42, pos=(0, 0, Z), tinta=metal("#4d5c8e", "#eaf5ff", "#39456e"))
# fases da lua ao longo da lamina, dos dois lados
for i, (t, d) in enumerate(((.30, -.5), (.41, -.05), (.52, 0), (.63, .05), (.74, .5))):
    z = Z + 3.75 * t; x = meio(L, z)[0] + .015; r = .085; gr = 2 * abs(superficie(L, (x, -9, z), (x, 9, z))[0][1]) + .024
    s_ = 1 if d < 0 else -1; fase = [(s_ * r * math.sin(math.pi * k / 7), r * math.cos(math.pi * k / 7)) for k in range(8)] + [(s_ * r * abs(d) * math.sin(math.pi * k / 7), r * math.cos(math.pi * k / 7)) for k in range(6, 0, -1)]; fase = fase if s_ > 0 else fase[::-1]
    if abs(d) < .01: fase = [(r * math.cos(math.tau * k / 12), r * math.sin(math.tau * k / 12)) for k in range(12)]
    placa(f"fase{i}", fase, gr, centro=False, bisel=.008, pos=(x, 0, z), rot=(0, -9, 0), tinta=acesa("#c9eeff"), grupo=N + "Luz")
torno("hab", [(.13, 0), (.15, .05), (.13, .26)], 8, pos=(.0, 0, Z - .02), tinta=OURO, esc=(1.55, .9, 1))
# guarda: lua minguante inteira, deitada em volta da lamina
a0, a1 = math.radians(-58), math.radians(238); ext = [(.80 * math.cos(a), .80 * math.sin(a)) for a in np.linspace(a0, a1, 20)]; inn = [(.60 * math.cos(a) + .02, .60 * math.sin(a) - .14) for a in np.linspace(a1 - .30, a0 + .30, 16)]
placa("lua", [(*ext[0], 1)] + ext[1:-1] + [(*ext[-1], 1)] + inn, .20, centro=False, bisel=.045, fio=.10, pos=(0, 0, Z + .22), rot=(0, 24, 0), tinta=LUA)
for i, (a, r) in enumerate(((100, .07), (128, .05), (70, .055), (160, .045))): q = graus(a + -24, .715); verso(torno(f"crt{i}", [(r, 0), (r * .9, .035), (r * .55, .03), (.004, .012)], 9, pos=(q.x, -.10, Z + .22 + q.y - .01), rot=(90, 0, 0), bisel=.006, tinta=LUA))
torno("tsuba", [(.28, 0), (.36, .05), (.34, .12), (.22, .15)], 14, pos=(0, 0, Z - .18), tinta=ESCURO); aro("tsu2", .37, .07, .03, lados=14, pos=(0, 0, Z - .12), tinta=OURO)
for s in (1, -1): garra(f"nv{s}", (s * .22, 0, Z - .10), (s * .60, 0, Z - .18), .075, (0, 0, -.14), n=6, tinta=LUA)
# cabo de marfim com cordao trancado em losangos
torno("cab", [(.155, .22), (.175, .80), (.16, 1.46)], 10, suave=2, tinta=CREME)
trancado("tr", [.168, .188, .174], .26, 1.44, 4, .11, lados=8, tinta=SEDA)
for i, z in enumerate((.50, .84, 1.16)): verso(placa(f"men{i}", "lua", .05, tam=(.15, None), bisel=.01, pos=(0, -.20, z), tinta=OURO))
torno("kas", [(.17, 0), (.20, .05), (.19, .20), (.16, .26)], 10, pos=(0, 0, .02), tinta=OURO); aro("fuchi", .18, .12, .035, lados=10, pos=(0, 0, 1.43), tinta=OURO)
# cordao, coelho da lua e borla
corda("crd", [(.16, -.08, .12), (.38, -.16, .02), (.50, -.14, -.22), (.50, -.14, -.38)], .035, tinta=tinta("corda", "#a98be0"))
co = Vector((.50, -.14, -.60)); organico("coelho", [bola(co, (.16, .13, .17)), bola(co + Vector((0, -.05, .19)), (.115, .11, .105)), capsula(co + Vector((.05, 0, .26)), co + Vector((.10, .05, .46)), .045, .03), capsula(co + Vector((-.05, 0, .26)), co + Vector((-.09, .07, .44)), .045, .03), bola(co + Vector((0, .13, -.06)), .05), bola(co + Vector((.07, -.10, -.12)), .05), bola(co + Vector((-.07, -.10, -.12)), .05)], mistura=.03, triangulos=420, tinta=tinta("pele", "#f5f1fb"))
for s in (1, -1): gema(f"olho{s}", .022, .02, 6, pos=co + Vector((s * .05, -.155, .21)), tinta=tinta("olho", "#5a3f8c"))
torno("borla", [(.02, 0), (.07, -.03), (.10, -.34), (.03, -.40)][::-1], 9, pos=(.50, -.14, -.76), tinta=tinta("pelo", "#9a7bd6", cor2="#e6d8ff"))
pegada(N, 1.08); pegada(N, .52, "Esquerda"); rastro(N, (-.01, 0, Z + .6), (-.40, 0, Z + 3.7)); efeito(N, "Luar", (-.07, 0, Z + 1.6)); pivo(N, (0, 0, 1.08)); pivo(N + "Luz", (0, 0, 1.08))
fecha(PASTA, "alto", [(.05, 0, Z, 2.2), (.15, 0, -.3, 1.6)], clarao=.3, neons={N + "Luz": "#c9eeff"})
