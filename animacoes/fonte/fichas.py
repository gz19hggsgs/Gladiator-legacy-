"""Uma ficha por equipamento: peso, posturas, onde fica guardado, combo, golpe pesado, defesa, contra-ataque e inspecao."""
from corpo_a_corpo import *
U, D2, H, M = GO.UMA, GO.DUAS, GO.HASTE, GO.PESADA; FICHAS = {}
def ficha(*ids):
    def f(fn):
        for i in ids: FICHAS[i] = fn
        return fn
    return f
def com(g, **k): r = copy.deepcopy(g); [r[a].update(b) if a in ("prep", "bate", "passa") else r.update({a: b}) for a, b in k.items()]; return r
# lugares de guardar (parte do corpo, lugar do punho, giro da arma)
COSTAS_D = ("UpperTorso", (.82, 1.0, .86), eixo3((-.72, -.69, 0), (0, 0, 1)))      # cabo por cima do ombro direito, lamina para baixo
QUADRIL_D = ("LowerTorso", (1.28, .3, -.35), eixo3((.05, -.62, .78), (1, 0, 0)))
LOMBAR = ("LowerTorso", (1.25, .35, .8), eixo3((-1, -.12, .02), (0, 1, 0)))
CINTO_E = (-1.18, -.92, .3)
# ------------------------------------------------- 1 espadas de uma mao
@ficha("GladioRecruta")
def _(a):
    G = pose((24, 6, 0), (.98, -.38, 1.08), (-12, 58, 0), (-1.1, -.5, .8)); return dict(peso=2, guarda=G, descanso=pose((6, 1, 2), (1.42, -1.12, .4), (6, -34, 0), CINTO_E, cima=-.1, larg=.5, comp=.28),
        andar=dict(p=(4, 1, 0), mD=(1.42, -.98, .45), aD=(4, -18, 0), hE=(-1.45, -1.05, .2), solta=dict(D=.45, E=1)), correr=dict(p=(6, 2, 0), mD=(1.4, -.55, .6), aD=(14, 30, 0), hE=(-1.35, -.6, .35), solta=dict(D=.7, E=1)),
        defesa=pose((34, 4, 0), (.5, .35, 1.35), (-62, 24, 0), (-1.0, -.1, 1.0), cima=-.45, cD=30), combo=["estocada", "diagonal", "reves"], pesado=com(U["salto"], racha=False), contra="estocada", coldre={"D": QUADRIL_D},
        equipar=dict(p=(14, 6, 6), meio=dict(p=(30, 0, 0), mD=(1.35, .35, .7), aD=(20, 96, 0))), inspecionar=[(.5, dict(p=(-8, 4, 0), mD=(.55, .05, 1.25), aD=(-62, 62, 0), c=(-6, 10, 0))), (1.0, dict(mD=(.55, .1, 1.25), aD=(-70, 74, 90), c=(-4, 6, 6))), (1.5, dict(mD=(.6, .05, 1.25), aD=(-40, 70, -60), hE=(.0, .25, 1.35), c=(-2, 8, -4))), (2.0, dict(mD=(.75, -.1, 1.3), aD=(-5, 40, 0), hE=(-1.1, -.6, .6), c=(0, 4, 0)))])
@ficha("KopeshSol")
def _(a):
    G = pose((30, 4, 2), (1.15, .25, .85), (10, 92, 0), (-.95, -.1, 1.1)); return dict(peso=2.5, guarda=G, descanso=pose((-6, 0, -2), (1.12, -.02, .78), (8, 130, 0), CINTO_E, cima=-.1, larg=.5, comp=.3),
        andar=dict(p=(-4, 1, 0), mD=(1.12, -.02, .78), aD=(8, 128, 0), hE=(-1.45, -1.05, .2), solta=dict(D=.08, E=1)), correr=dict(p=(10, 2, 0), mD=(1.5, -.75, .25), aD=(150, -8, 0), hE=(-1.35, -.6, .35), solta=dict(D=.35, E=1)),
        defesa=pose((30, 2, 0), (.45, .5, 1.3), (-74, 12, 40), (-1.0, .1, 1.05), cima=-.45, cD=30), combo=["horizontal", "gancho", "diagonal", "giro"], pesado=com(U["alto"], racha=False, chao=True), contra="gancho", coldre={"D": ("UpperTorso", (.9, .95, .8), eixo3((-.62, -.78, 0), (0, 0, 1)))},
        equipar=dict(p=(20, 2, 4), com=dict(cD=40), meio=dict(p=(-14, 4, 0), mD=(.7, .55, 1.2), aD=(-20, 70, 0))), inspecionar=[(.5, dict(p=(10, 0, 0), mD=(.9, .35, 1.2), aD=(-10, 84, 90), c=(6, -6, 0))), (1.1, dict(mD=(.9, .7, 1.1), aD=(-10, 88, -90), c=(6, -16, 0), hE=(-1.2, -.5, .6))), (1.7, dict(mD=(.75, .2, 1.3), aD=(-60, 30, 0), hE=(-.3, .2, 1.4), c=(-4, 6, 4))), (2.2, dict(mD=(1.1, .3, .95), aD=(0, 100, 0), c=(0, 2, 0)))])
# ------------------------------------------------- 2 espadas de duas maos
CABO2 = dict(wE=1)
@ficha("LaminaPrimeiro")
def _(a):
    G = pose((14, 7, 0), (.35, -.42, 1.12), (-4, 50, 0), **CABO2); return dict(lib="DUAS", peso=3.5, guarda=G, descanso=pose((4, 4, 0), (.3, -.2, 1.15), (8, -46, 0), cima=-.12, larg=.55, comp=.3, **CABO2),
        andar=dict(p=(10, 2, 0), mD=(.75, -.05, .95), aD=(18, 122, 0), wE=1), correr=dict(p=(14, 3, 0), mD=(.9, -.55, .9), aD=(72, 12, 20), wE=1),
        defesa=pose((18, 2, 0), (.55, .45, 1.2), (-70, 14, 0), cima=-.5, cD=25, **CABO2), combo=["diagonal", "horizontal", "alto"], pesado=com(D2["salto"], racha=True), contra="estocada", coldre={"D": COSTAS_D},
        equipar=dict(p=(16, 2, 4), com=dict(cD=40), meio=dict(p=(0, -6, 0), mD=(.45, 1.1, .8), aD=(0, 88, 0), wE=1)), inspecionar=[(.6, dict(p=(0, 0, 0), mD=(.25, -.1, 1.2), aD=(0, 88, 0), c=(0, -8, 0))), (1.3, dict(mD=(.25, .1, 1.2), aD=(0, 90, 90), c=(0, -18, 0))), (2.0, dict(mD=(.25, .0, 1.25), aD=(-50, 30, 0), c=(-14, 6, 0))), (2.5, dict(mD=(.3, -.2, 1.15), aD=(0, 40, 0), c=(0, 4, 0)))])
@ficha("MandibulaLeviata")
def _(a):
    G = pose((40, 6, 2), (.95, -.05, .95), (58, 74, 0), **CABO2); return dict(lib="DUAS", peso=3.5, guarda=G, descanso=pose((-4, 2, 2), (1.0, -.05, .82), (14, 130, 0), CINTO_E, cima=-.12, larg=.55, comp=.3),
        andar=dict(p=(0, 2, 0), mD=(1.0, -.05, .82), aD=(14, 128, 0), hE=(-1.45, -1.05, .2), solta=dict(D=.06, E=.9)), correr=dict(p=(20, 4, 0), mD=(1.1, -.75, .75), aD=(128, -6, 0), wE=1),
        defesa=pose((26, 4, 0), (.5, .1, 1.3), (-40, 58, 0), cima=-.5, **CABO2), combo=["horizontal", "reves", "sobe", "giro"], pesado=com(D2["alto"], racha=True, chao=True, pulo=.7), contra="reves", coldre={"D": ("UpperTorso", (.85, 1.0, .9), eixo3((-.78, -.63, 0), (0, 0, -1)))},
        equipar=dict(p=(20, 2, 4), com=dict(cD=40), meio=dict(p=(36, 2, 4), mD=(1.15, .7, .5), aD=(60, 60, 0), wE=.6)), inspecionar=[(.6, dict(p=(-10, 4, 0), mD=(.3, -.1, 1.25), aD=(-78, 24, 0), wE=1, c=(-12, 8, 0))), (1.2, dict(mD=(.3, .1, 1.25), aD=(-80, 34, 70), c=(-12, 4, 6))), (1.7, dict(mD=(.45, .2, 1.3), aD=(-60, 50, -40), c=(-16, 0, -6))), (2.4, dict(p=(10, 0, 0), mD=(.8, .4, 1.0), aD=(20, 90, 0), wE=.5, c=(0, 0, 0)))])
# ------------------------------------------------- 3 katanas
@ficha("KatanaLunar")
def _(a):
    G = pose((10, 5, 0), (.3, -.45, 1.15), (-3, 42, 0), larg=.55, **CABO2); return dict(lib="DUAS", peso=2, guarda=G, descanso=pose((10, 2, 0), (1.38, -1.05, .35), (150, -24, 0), CINTO_E, cima=-.1, larg=.45, comp=.3),
        andar=dict(p=(10, 1, 0), mD=(1.42, -1.0, .3), aD=(152, -20, 0), hE=(-1.3, -.85, .4), solta=dict(D=.15, E=.5)), correr=dict(p=(16, 4, 0), mD=(1.45, -.85, .1), aD=(160, 2, 0), hE=(-1.3, -.5, .5), solta=dict(D=.15, E=.6)),
        defesa=pose((22, 2, 0), (.6, .55, 1.15), (-76, -4, 20), cima=-.45, cD=30, **CABO2), combo=["saque", "diagonal", "reves", "estocada", "horizontal"], ritmo=.88, pesado=com(D2["saque"], fundo=.9), contra="sobe", coldre={"D": COSTAS_D},
        equipar=dict(p=(16, 0, 4), com=dict(cD=42), meio=dict(p=(-10, 6, 0), mD=(.5, .5, 1.3), aD=(-10, 30, 0), wE=.8)), inspecionar=[(.26, dict(mD=(1.5, -.5, .8), aD=(30, 0, 0))), (.6, dict(p=(-6, 2, 0), mD=(.45, .2, 1.25), aD=(-80, 10, 0), wE=.0, hE=(-.9, .1, 1.1), c=(-10, 2, 0))), (1.1, dict(mD=(.45, .3, 1.25), aD=(-82, 14, 88), hE=(-.5, .35, 1.3), c=(-10, -2, 0))), (1.8, dict(mD=(.45, .3, 1.25), aD=(-82, 14, 88), hE=(-1.25, .5, 1.1), c=(-26, -2, 0))), (2.3, dict(p=(6, 2, 0), mD=(.9, .0, 1.1), aD=(-10, 60, 0), hE=(-1.2, -.5, .6), c=(0, 2, 0)))])
@ficha("KatanaOni")
def _(a):
    G = pose((34, 4, 2), (.9, .2, .9), (40, 98, 0), larg=.7, comp=.6, cima=-.4, **CABO2); return dict(lib="DUAS", peso=2.5, guarda=G, descanso=pose((-10, 2, -3), (1.08, .02, .8), (2, 134, 0), CINTO_E, cima=-.14, larg=.62, comp=.2),
        andar=dict(p=(-6, 3, 0), mD=(1.08, .02, .8), aD=(2, 132, 0), hE=(-1.5, -1.0, .2), solta=dict(D=.06, E=1.1)), correr=dict(p=(24, 6, 0), mD=(1.2, -.7, .6), aD=(140, -4, 0), wE=.0, hE=(-1.3, -.4, .6), solta=dict(D=.1, E=.7)),
        defesa=pose((30, 5, 0), (.45, .2, 1.35), (-50, 40, 0), cima=-.55, **CABO2), combo=["diagonal", "sobe", "giro", "alto"], pesado=com(D2["salto"], racha=True, pulo=1.4), contra="horizontal", coldre={"D": LOMBAR},
        equipar=dict(p=(34, 8, 6), meio=dict(p=(50, 2, 6), mD=(1.5, .2, .6), aD=(96, 20, 90), wE=0)), inspecionar=[(.5, dict(p=(6, 2, 0), mD=(.7, .3, 1.25), aD=(-30, 84, 0), c=(4, -4, 0))), (1.0, dict(mD=(.65, .25, 1.25), aD=(-34, 80, 170), c=(2, 2, 10))), (1.35, dict(mD=(.75, .25, 1.15), aD=(-34, 80, 180), c=(2, 2, -10), hE=(-1.3, -.6, .7))), (2.0, dict(p=(-12, -6, 0), mD=(1.05, .55, .85), aD=(10, 110, 0), c=(-4, -12, 0)))])
dd = GO.dd; PR = GO.PAR
def g2(p, D, E=None, lead="E", larg=.66, comp=.5, cima=-.32, **k): d = base(lead, larg, comp); d["q"] = (0, cima, 0, p[0] * .5, p[1] * .4, 0); d.update(dd(p, D, E, **k)); d["_pe"] = lead; return d
def lados(onde, pos, Y, X, fora=0.): return {"D": (onde, pos, eixo3(Y, X)), "E": (onde, (-pos[0], pos[1], pos[2] + fora), eixo3((-Y[0], Y[1], Y[2]), X))}
XCOSTAS = lados("UpperTorso", (.78, 1.0, .78), (-.62, -.78, 0), (0, 0, 1), .3); QUADRIS = lados("LowerTorso", (1.25, .32, -.3), (.05, -.62, .78), (1, 0, 0)); QUADRIS_CIMA = lados("LowerTorso", (1.28, -.35, .25), (.12, .86, .5), (1, 0, 0))
# ------------------------------------------------- 4 espadas duplas
@ficha("AsasFenix")
def _(a):
    G = g2((0, 8, 0), ((1.25, .55, .75), (38, 104)), lead="E", cD=35, cE=35); return dict(lib="PAR", peso=2, guarda=G, descanso=g2((4, 0, 0), ((1.45, -1.12, .35), (28, -38)), lead="E", larg=.5, comp=.28, cima=-.1),
        andar=dd((2, 1, 0), ((1.45, -1.0, .35), (24, -30)), solta=dict(D=.4, E=.4)), correr=dd((0, 8, 0), ((1.5, -.75, -.35), (158, 6)), solta=dict(D=.08, E=.08)), salto=dd((0, 2, 0), ((1.5, .1, .3), (120, 20))),
        defesa=g2((0, 4, 0), ((.42, .2, 1.45), (-44, 52)), ((.42, .05, 1.2), (-44, 52)), cima=-.5), combo=["x", "abre", "diag_d", "diag_e", "giro2"], ritmo=.92, pesado=com(PR["salto2"], pulo=1.6), contra="abre", coldre=XCOSTAS,
        equipar=dict(p=(0, 2, 0), com=dict(cD=40, cE=40), meio=dd((0, -12, 0), ((1.4, .9, .5), (60, 50)))), inspecionar=[(.5, dd((0, 0, 0), ((.9, .1, 1.2), (-18, 80)), c=(0, 0, 0))), (1.0, dd((0, -6, 0), ((1.35, .7, .7), (62, 60)), c=(0, -14, 0))), (1.6, dd((0, -8, 0), ((1.5, .9, .4), (86, 30)), c=(0, -18, 0))), (2.1, dd((0, 6, 0), ((.5, -.1, 1.35), (-46, 46)), ((.5, -.3, 1.15), (-46, 46)), c=(0, 8, 0)))])
@ficha("IrmasJade")
def _(a):
    G = g2((26, 5, 0), ((1.1, .35, .8), (20, 96)), ((.85, -.35, 1.25), (-6, 30)), lead="E"); return dict(lib="PAR", peso=1.5, guarda=G, descanso=g2((0, 1, 0), ((1.42, -1.08, .1), (160, -16)), lead="E", larg=.42, comp=.2, cima=-.08),
        andar=dd((0, 1, 0), ((1.42, -1.02, .1), (160, -14)), solta=dict(D=.2, E=.2)), correr=dd((0, 7, 0), ((1.48, -.85, -.25), (168, 4)), solta=dict(D=.1, E=.1)),
        defesa=g2((14, 3, 0), ((.55, .5, 1.3), (-70, 20)), ((.8, -.3, 1.2), (-20, 66)), cima=-.45), combo=["alterna", "alterna_e", "sobe_d", "tesoura"], ritmo=.95, pesado=com(PR["giro2"], fundo=.3), contra="diag_e", coldre=QUADRIS,
        equipar=dict(p=(0, 6, 0), via=dd((0, 4, 0), ((1.55, -.6, .5), (30, 20))), meio=dd((0, 4, 0), ((.95, .2, 1.25), (-10, 60)), ((.95, .0, 1.2), (-10, 60)))), inspecionar=[(.5, dd((-10, 2, 0), ((.55, .25, 1.35), (-50, 50)), ((1.3, -.7, .5), (20, 0)), c=(-8, 2, 0))), (1.1, dd((-10, 2, 0), ((.55, .25, 1.35), (-52, 54, 90)), ((1.3, -.7, .5), (20, 0)), c=(-8, 0, 8))), (1.6, dd((10, 2, 0), ((1.3, -.7, .5), (20, 0)), ((.55, .25, 1.35), (-50, 50)), c=(8, 2, 0))), (2.15, dd((0, 2, 0), ((.55, .15, 1.5), (-30, 62)), ((.05, -.1, 1.5), (-30, 62)), c=(0, 4, 0))), (2.5, dd((0, 2, 0), ((1.35, -.45, 1.0), (30, 30)), ((1.35, -.45, 1.0), (30, 30)), c=(0, 3, 0)))])
# ------------------------------------------------- 5 machados
CINTURA_M = ("LowerTorso", (1.3, -.1, .55), eixo3((-.25, .9, .35), (.2, 0, 1)))
@ficha("MachadoCrescente")
def _(a):
    G = pose((28, 6, 2), (1.15, .1, .95), (4, 84, 0), (-1.0, -.2, 1.0)); return dict(peso=2.5, guarda=G, descanso=pose((6, 1, 2), (1.42, -1.1, .35), (14, -38, 0), CINTO_E, cima=-.1, larg=.52, comp=.28),
        andar=dict(p=(4, 1, 0), mD=(1.42, -1.0, .4), aD=(10, -24, 0), hE=(-1.45, -1.05, .2), solta=dict(D=.35, E=1)), correr=dict(p=(12, 3, 0), mD=(1.5, -.35, .5), aD=(40, 60, 0), hE=(-1.35, -.6, .35), solta=dict(D=.5, E=1)),
        defesa=pose((30, 3, 0), (.55, .2, 1.4), (-56, 40, 0), (-.55, .35, 1.3), cima=-.5, cD=30), combo=["diagonal", "reves", "alto"], pesado=com(U["giro"], fundo=.35), contra="gancho", coldre={"D": CINTURA_M},
        equipar=dict(p=(20, 4, 6), meio=dict(p=(34, -2, 4), mD=(1.45, .6, .5), aD=(40, 96, 0))), inspecionar=[(.5, dict(p=(-6, 4, 0), mD=(.5, .1, 1.3), aD=(-58, 50, 0), hE=(-.65, .25, 1.3), c=(-6, 6, 0))), (1.2, dict(mD=(.5, .15, 1.3), aD=(-60, 54, 88), c=(-8, 2, 8))), (1.7, dict(mD=(.9, .0, 1.2), aD=(-4, 70, 0), gD=(0, 0, 0, 0, 0, 0), hE=(-1.2, -.5, .6), c=(0, 2, 0))), (2.1, dict(mD=(1.0, .3, 1.1), aD=(0, 86, 0), gD=(0, 0, 0, 0, 360, 0), c=(0, -4, 0))), (2.4, dict(mD=(1.1, .0, 1.0), aD=(0, 70, 0), gD=(0, 0, 0, 0, 360, 0)))])
@ficha("MachadoRaiz")
def _(a):
    G = pose((20, 12, 0), (1.05, -.5, 1.05), (20, 34, 0), (-.95, -.5, 1.05), larg=.78, cima=-.5); return dict(peso=3, guarda=G, descanso=pose((-4, 4, -2), (1.12, .0, .8), (4, 132, 0), CINTO_E, cima=-.14, larg=.6, comp=.25),
        andar=dict(p=(-4, 4, 0), mD=(1.12, .0, .8), aD=(4, 130, 0), hE=(-1.5, -1.0, .25), solta=dict(D=.06, E=1.1)), correr=dict(p=(16, 8, 0), mD=(1.5, -.95, .15), aD=(70, -24, 0), hE=(-1.35, -.5, .4), solta=dict(D=.3, E=1)),
        defesa=pose((34, 8, 0), (.6, .1, 1.35), (-34, 62, 0), (-.6, -.05, 1.3), cima=-.6, larg=.75), combo=["horizontal", "sobe", "diagonal", "salto"], pesado=com(U["alto"], racha=True, chao=True, pulo=.8), contra="reves", coldre={"D": ("UpperTorso", (.7, -.75, .95), eixo3((-.45, .89, 0), (0, 0, 1)))},
        equipar=dict(p=(26, 6, 6), meio=dict(p=(20, 14, 0), mD=(1.3, -.9, .7), aD=(10, -30, 0))), inspecionar=[(.5, dict(p=(6, 4, 0), mD=(.8, .1, 1.25), aD=(-20, 76, 0), c=(4, 2, 0))), (.95, dict(mD=(.8, -.1, 1.25), aD=(-20, 70, 0), c=(4, 10, 0))), (1.2, dict(mD=(.8, .25, 1.2), aD=(-20, 80, 0), c=(4, -4, 0))), (1.7, dict(mD=(.65, .1, 1.3), aD=(-50, 40, 60), hE=(-.3, .2, 1.4), c=(-4, 4, 6))), (2.3, dict(p=(-4, 4, 0), mD=(1.05, .2, .95), aD=(4, 110, 0), hE=(-1.25, -.7, .5), c=(0, 2, 0)))])
# ------------------------------------------------- 6 machados duplos
@ficha("MachadinhasCorvo")
def _(a):
    G = g2((18, 7, 0), ((1.1, .05, .95), (6, 78)), ((.9, -.1, 1.25), (-6, 64)), lead="E"); return dict(lib="PAR", peso=1.5, guarda=G, descanso=g2((4, 2, 0), ((1.42, -1.12, .35), (12, -30)), lead="E", larg=.5, comp=.25, cima=-.1),
        andar=dd((2, 2, 0), ((1.42, -1.0, .35), (10, -20)), solta=dict(D=.5, E=.5)), correr=dd((0, 9, 0), ((1.42, -.35, .5), (20, 50)), solta=dict(D=.7, E=.7)),
        defesa=g2((0, 5, 0), ((.48, .25, 1.4), (-34, 66)), ((.48, .1, 1.18), (-34, 66)), cima=-.5), combo=["diag_d", "diag_e", "sobe_d", "x"], ritmo=.92, pesado=com(PR["salto2"], pulo=1.5), contra="tesoura", coldre=QUADRIS_CIMA,
        equipar=dict(p=(0, 6, 0), meio=dd((0, 0, 0), ((1.3, .5, .8), (20, 90)))), inspecionar=[(.5, dd((0, 2, 0), ((.9, .05, 1.2), (-10, 70)), c=(0, 4, 0))), (.95, dd((0, 0, 0), ((.9, .4, 1.15), (-10, 80)), c=(0, -4, 0), gD=(0, .2, 0, 360, 0, 0))), (1.25, dd((0, 3, 0), ((.9, .0, 1.2), (-10, 64)), c=(0, 4, 0), gD=(0, 0, 0, 360, 0, 0), gE=(0, 0, 0))), (1.7, dd((0, 0, 0), ((.9, .1, 1.2), (-10, 70)), ((.9, .4, 1.15), (-10, 80)), c=(0, -4, 0), gD=(0, 0, 0, 360, 0, 0), gE=(0, .2, 0, 360, 0, 0))), (2.05, dd((0, 3, 0), ((1.0, -.1, 1.1), (0, 60)), c=(0, 4, 0), gD=(0, 0, 0, 360, 0, 0), gE=(0, 0, 0, 360, 0, 0)))])
@ficha("LabrisMinotauro")
def _(a):
    G = g2((0, 14, 0), ((1.35, -.35, .95), (34, 50)), lead="E", larg=.85, comp=.45, cima=-.55); return dict(lib="PAR", peso=3, guarda=G, descanso=g2((-4, 3, 0), ((1.1, .0, .82), (8, 130)), lead="E", larg=.66, comp=.2, cima=-.16),
        andar=dd((0, 4, 0), ((1.12, .0, .82), (8, 128)), solta=dict(D=.06, E=.06)), correr=dd((0, 16, 0), ((1.5, -.6, .3), (64, 10)), solta=dict(D=.3, E=.3)),
        defesa=g2((0, 8, 0), ((.55, .15, 1.45), (-30, 72)), ((.55, .0, 1.2), (-30, 72)), cima=-.65, larg=.85), combo=["tesoura", "diag_d", "salto2"], pesado=com(PR["giro2"], fundo=.35), contra="estoca2", coldre=lados("UpperTorso", (.9, -.7, .98), (-.5, .87, 0), (0, 0, 1), .42),
        equipar=dict(p=(0, 10, 0), com=dict(cD=20, cE=20), via=dd((0, 8, 0), ((1.62, -.35, .25), (35, 40))), meio=dd((0, 20, 0), ((1.4, -.8, .8), (20, -20)))), inspecionar=[(.5, dd((0, 4, 0), ((1.0, -.1, 1.15), (0, 76)), c=(0, 4, 0))), (.9, dd((0, 10, 0), ((.6, .1, 1.35), (-20, 80)), c=(0, 10, 0))), (1.05, dd((0, 8, 0), ((.9, .1, 1.3), (-8, 80)), c=(0, 4, 0))), (1.3, dd((0, 10, 0), ((.6, .1, 1.35), (-20, 80)), c=(0, 10, 0))), (2.0, dd((0, -14, 0), ((1.45, .8, .5), (50, 84)), c=(0, -22, 0), cD=30, cE=30)), (2.5, dd((0, 0, 0), ((1.15, .1, .95), (10, 104)), c=(0, 0, 0)))])
# ------------------------------------------------- 7 adagas
AD = dict(U)
@ficha("PresaSerpente")
def _(a):
    V = dict(gD=(0, 0, 0, 180, 0, 0)); G = pose((30, 10, 0), (.95, .1, 1.1), (10, 112, 0), (-.85, .2, 1.3), larg=.7, comp=.5, cima=-.55, **V)      # lamina para baixo, na pegada de faca
    def st(p1, m1, a1, p2, m2, a2, p3, m3, a3, **k): return GO.g(GO.P(p1, m1, a1, o=(-.7, .2, 1.2), **V), GO.P(p2, m2, a2, o=(-1.3, -.2, .6), **V), GO.P(p3, m3, a3, o=(-1.45, -.3, .3), **V), **k)
    L = dict(risca=st((50, 4, 4), (1.4, .45, .6), (70, 120, 70), (-6, 10, 0), (.75, .3, 1.5), (20, 168, 84), (-52, 12, -4), (-.05, .1, 1.2), (-50, 178, 84), pe="D"), volta=st((-52, 8, -4), (-.2, .2, 1.15), (-60, 120, -84), (0, 8, 0), (.75, .3, 1.5), (-20, 168, -84), (48, 2, 4), (1.45, .35, .7), (40, 172, -84), pe="E"),
             crava=st((26, -12, 4), (.95, 1.35, .45), (4, 100, 0), (-14, 22, 0), (.6, .15, 1.5), (0, 52, 0), (-18, 30, 0), (.5, -.45, 1.35), (0, 32, 0), pe="D"), sobe=st((40, 20, 6), (1.3, -.8, .6), (10, 150, 180), (-6, 4, 0), (.75, .2, 1.5), (0, 196, 180), (-26, -10, -4), (.6, 1.0, 1.05), (-10, 250, 180), pe="D"), bote=st((20, 24, 0), (1.1, -.3, .7), (20, 120, 0), (-16, 26, 0), (.65, .2, 1.6), (0, 62, 0), (-20, 32, 0), (.5, -.3, 1.45), (0, 40, 0), pe="D", pulo=.55, fundo=.45))
    return dict(lib=L, peso=1, guarda=G, descanso=pose((14, 3, 0), (1.35, -.95, .45), (20, 60, 0), CINTO_E, cima=-.14, larg=.5, comp=.3, **V), andar=dict(p=(8, 5, 0), mD=(1.35, -.8, .5), aD=(20, 70, 0), hE=(-1.4, -.9, .3), solta=dict(D=.4, E=.8), **V), correr=dict(p=(4, 16, 0), mD=(1.48, -.7, -.3), aD=(20, 20, 0), hE=(-1.48, -.7, -.3), solta=dict(D=.15, E=.15), **V),
        defesa=pose((34, 6, 0), (.5, .35, 1.4), (-30, 100, 60), (-.75, -.1, 1.25), cima=-.6, larg=.7, **V), combo=["risca", "volta", "crava", "sobe", "bote"], pesado=com(L["bote"], pulo=1.0), contra="volta", coldre={"D": ("LowerTorso", (1.0, .35, .72), eixo3((-.96, -.2, .12), (0, 0, 1)))},
        equipar=dict(p=(24, 4, 4), meio=dict(p=(0, 4, 0), mD=(.9, .3, 1.3), aD=(0, 90, 0), gD=(0, 0, 0, 540, 0, 0))), inspecionar=[(.4, dict(p=(4, 2, 0), mD=(.85, .0, 1.3), aD=(0, 80, 0), gD=(0, 0, 0, 180, 0, 0), c=(4, 6, 0))), (.8, dict(mD=(.85, .1, 1.3), aD=(0, 90, 0), gD=(0, .1, 0, 540, 0, 0), c=(4, 4, 0))), (1.2, dict(mD=(.85, .1, 1.3), aD=(0, 90, 0), gD=(0, .1, 0, 900, 0, 0))), (1.6, dict(mD=(.7, .15, 1.3), aD=(-50, 130, 0), gD=(0, 0, 0, 900, 0, 0), c=(-4, 4, 6))), (2.1, dict(mD=(1.1, -.4, 1.0), aD=(0, 70, 0), gD=(0, 0, 0, 900, 0, 0), c=(0, 2, 0)))], gira_fim=True)
@ficha("EspinhoRosa")
def _(a):
    G = pose((-34, 2, 0), (1.05, .1, 1.35), (-2, 22, 0), (-1.25, .2, -.35), lead="D", larg=.5, comp=.62, cima=-.34); o = (-1.3, .25, -.4)      # esgrima: lado direito na frente, mao de tras erguida
    def es(alt, lad=0, **k): return GO.g(GO.P((-26, 0, 0), (1.05, .0, .95), (lad, 6, 0), o=(-1.3, .6, -.1), c=(0, 2, 0)), GO.P((-58, 9, 0), (1.15, .25 + alt, 1.62), (lad * .2, alt * 20, 0), o=(-1.5, .1, -.6)), GO.P((-60, 10, 0), (1.15, .22 + alt, 1.62), (0, alt * 20 - 2, 0), o=(-1.5, .05, -.65)), pe="D", fundo=.42, **k)
    L = dict(U, toque=es(0), alta=es(.35, 4), baixa=es(-.45, -4), risco=GO.g(GO.P((-56, 4, 0), (.3, .2, 1.3), (-86, 20, -80), o=o), GO.P((-24, 5, 0), (1.05, .25, 1.5), (-4, 8, -84), o=o), GO.P((4, 2, 0), (1.5, .35, .9), (60, 22, -84), o=o), pe="D", leve=True), flecha=es(.1, 0, pulo=.35))
    return dict(lib=L, peso=1, guarda=G, descanso=pose((-10, 0, 0), (1.25, -1.0, .6), (-4, -44, 0), (-1.0, -.72, -.62), lead="D", larg=.38, comp=.22, cima=-.05), andar=dict(p=(-8, 0, 0), mD=(1.35, -.9, .5), aD=(0, -32, 0), hE=(-1.0, -.72, -.62), solta=dict(D=.3, E=0)), correr=dict(p=(-6, 3, 0), mD=(1.45, -.6, .45), aD=(10, 20, 0), hE=(-1.35, -.6, .35), solta=dict(D=.6, E=1)),
        defesa=pose((-30, 0, 0), (.75, .3, 1.35), (-24, 66, 0), (-1.3, .3, -.3), lead="D", comp=.6, cima=-.4), combo=["toque", "alta", "baixa", "risco", "flecha"], pesado=com(es(.05, 0), fundo=.62), contra="toque", coldre={"D": ("LowerTorso", (1.25, .35, -.4), eixo3((.05, -.7, .7), (1, 0, 0)))},
        equipar=dict(p=(14, 4, 4), meio=dict(p=(-20, 0, 0), mD=(.75, .3, 1.35), aD=(0, 88, 0), hE=(-1.2, .0, .2))), inspecionar=[(.5, dict(p=(-16, 0, 0), mD=(.6, .15, 1.35), aD=(0, 88, 0), hE=(-1.2, -.5, .4), c=(0, 6, 0))), (1.0, dict(mD=(.6, .35, 1.3), aD=(0, 92, 0), c=(0, 10, 4))), (1.7, dict(mD=(.6, .35, 1.3), aD=(0, 92, 0), c=(0, -2, 0), hE=(-.35, .35, 1.3))), (2.1, dict(mD=(1.3, -.1, 1.1), aD=(40, 10, 0), hE=(-1.2, .2, .2), c=(6, 6, 0))), (2.5, dict(mD=(1.2, -.7, .9), aD=(0, -20, 0), c=(0, 10, 0), p=(-16, 14, 0)))])
# ------------------------------------------------- 8 foices
@ficha("FoiceBarqueiro")
def _(a):
    G = pose((-10, 8, 0), (.62, .05, 1.1), (86, 62, 0), larg=.85, comp=.5, cima=-.45, wE=1); return dict(lib="HASTE", alonga=1, peso=3, larg=.85, guarda=G, descanso=pose((-6, 2, 0), (1.25, -.05, .85), (20, 86, 0), CINTO_E, cima=-.1, larg=.52, comp=.25),
        andar=dict(p=(-6, 3, 0), mD=(1.25, -.05, .85), aD=(14, 88, 0), hE=(-1.45, -1.0, .2), solta=dict(D=.12, E=1)), correr=dict(p=(8, 8, 0), mD=(.95, -.25, 1.05), aD=(96, 30, 0), wE=1),
        defesa=pose((-6, 4, 0), (.75, .35, 1.3), (82, 24, 0), cima=-.55, larg=.85, wE=1), combo=["varre", "varre_volta", "alto"], pesado=com(H["giro"], fundo=.3), contra="varre_volta", coldre={"D": ("UpperTorso", (.15, .3, .95), eixo3((.4, .92, 0), (0, 0, 1)))}, balanca=.8,
        equipar=dict(p=(18, 2, 4), sobe=.75, com=dict(cD=40), meio=dict(p=(-20, 0, 0), mD=(.8, .5, 1.1), aD=(40, 84, 0), wE=.5)), inspecionar=[(.6, dict(p=(-4, 2, 0), mD=(.5, -.1, 1.25), aD=(30, 88, 0), wE=1, c=(6, -10, 0))), (1.3, dict(mD=(.5, .05, 1.25), aD=(-30, 88, 60), c=(2, -16, 0))), (2.1, dict(p=(8, 8, 0), mD=(.8, .0, 1.2), aD=(70, 50, 0), c=(20, -4, 0))), (2.7, dict(p=(-6, 2, 0), mD=(1.1, .0, 1.0), aD=(20, 84, 0), wE=.3, c=(0, 2, 0)))])
@ficha("FoiceLouva")
def _(a):
    G = pose((-34, 16, 0), (.9, .65, .95), (40, 78, 0), larg=.7, comp=.7, cima=-.7, lead="D", cD=50, wE=1); return dict(lib="HASTE", alonga=1, peso=2, larg=.75, guarda=G, descanso=pose((10, 0, 0), (.95, .0, .85), (30, 118, 0), CINTO_E, cima=-.1, larg=.45, comp=.3),
        andar=dict(p=(6, 2, 0), mD=(.95, .0, .85), aD=(30, 116, 0), hE=(-1.45, -1.0, .2), solta=dict(D=.06, E=.9)), correr=dict(p=(20, 14, 0), mD=(1.3, -.7, .6), aD=(150, 10, 0), hE=(-1.3, -.3, .6), solta=dict(D=.1, E=.8)),
        defesa=pose((-20, 8, 0), (.85, .55, 1.2), (66, 40, 0), cima=-.7, larg=.75, wE=1), combo=["alto", "varre", "sobe", "varre_volta", "salto"], ritmo=.95, pesado=com(H["salto"], pulo=1.5), contra="sobe", coldre={"D": ("UpperTorso", (.1, .25, .95), eixo3((-.42, .9, 0), (0, 0, -1)))},
        equipar=dict(p=(18, 2, 4), sobe=.5, com=dict(cD=40), meio=dict(p=(-30, 10, 0), mD=(1.0, .9, .9), aD=(60, 60, 0), wE=.6)), inspecionar=[(.5, dict(p=(0, 2, 0), mD=(.55, .1, 1.25), aD=(40, 84, 0), wE=.9, c=(8, -12, 0))), (1.0, dict(mD=(.55, .1, 1.25), aD=(-60, 84, 0), c=(-8, -12, 10))), (1.5, dict(mD=(.55, .2, 1.25), aD=(-160, 86, 0), c=(0, -14, -10))), (2.2, dict(mD=(.8, .1, 1.1), aD=(-330, 96, 0), wE=.3, c=(0, 0, 0)))])
# ------------------------------------------------- 9 lancas
COSTAS_H = lambda y=.25, lado=1: {"D": ("UpperTorso", (.15 * lado, y, .85), eixo3((.45 * lado, .89, 0), (0, 0, 1)))}
@ficha("LancaTempestade")
def _(a):
    G = pose((-56, 6, 0), (1.05, -.3, 1.3), (-4, 12, 0), lead="D", larg=.6, comp=.68, cima=-.42, wE=1); E_ = H["estocada"]; return dict(lib="HASTE", alonga=1, peso=2, larg=.62, guarda=G, descanso=pose((4, 0, 0), (1.5, -.25, .55), (0, 90, 0), CINTO_E, cima=-.06, larg=.45, comp=.2),
        andar=dict(p=(2, 1, 0), mD=(1.5, -.3, .5), aD=(4, 84, 0), hE=(-1.45, -1.05, .2), solta=dict(D=.15, E=1)), correr=dict(p=(4, 6, 0), mD=(1.5, -.75, .35), aD=(0, 8, 0), hE=(-1.35, -.6, .35), solta=dict(D=.25, E=1)),
        defesa=pose((-40, 2, 0), (.95, .25, 1.35), (-30, 50, 0), lead="D", cima=-.5, larg=.65, wE=1), combo=["estocada", "estocada_alta", "estocada_baixa", "giro"], ritmos=[.8, .8, .85, 1], pesado=com(H["estocada_alta"], fundo=.75, pulo=.5), contra="estocada", coldre=COSTAS_H(),
        equipar=dict(p=(18, 2, 4), sobe=.85, com=dict(cD=40), meio=dict(p=(0, -4, 0), mD=(1.1, .9, .7), aD=(20, 80, 0), wE=0)), inspecionar=[(.5, dict(p=(0, 0, 0), mD=(.75, .0, 1.25), aD=(0, 88, 0), hE=(-.9, -.3, .9), c=(4, -8, 0))), (1.0, dict(mD=(.75, .2, 1.25), aD=(0, 90, 0), c=(4, -20, 0))), (1.6, dict(p=(-20, 2, 0), mD=(.8, .0, 1.35), aD=(-50, 10, 0), wE=.9, c=(-10, 4, 0))), (2.2, dict(p=(0, 0, 0), mD=(1.2, .0, 1.0), aD=(0, 80, 0), wE=0, c=(0, 0, 0)))])
@ficha("LancaBambu")
def _(a):
    G = pose((-20, 6, 0), (.8, -.1, 1.15), (60, 34, 0), lead="E", larg=.75, comp=.5, cima=-.45, wE=1); return dict(lib="HASTE", alonga=1, peso=2, larg=.72, guarda=G, descanso=pose((-4, 2, 0), (.55, .1, 1.12), (4, 92, 0), cima=-.1, larg=.45, comp=.2, wE=1),
        andar=dict(p=(-4, 3, 0), mD=(1.45, -.15, .6), aD=(0, 82, 0), hE=(-1.45, -1.05, .2), solta=dict(D=.35, E=1)), correr=dict(p=(0, 9, 0), mD=(.75, -.4, 1.1), aD=(80, 8, 0), wE=1),
        defesa=pose((0, 4, 0), (.7, .4, 1.3), (88, 4, 0), cima=-.5, larg=.75, wE=1), combo=["cabo", "varre", "varre_volta", "giro", "estocada"], ritmo=.9, pesado=com(H["salto"], pulo=1.3, racha=True), contra="cabo", coldre=COSTAS_H(.25, -1),
        equipar=dict(p=(18, 2, 4), sobe=.85, com=dict(cD=40), meio=dict(p=(0, 0, 0), mD=(.7, .5, 1.3), aD=(180, 90, 0), wE=0)), inspecionar=[(.4, dict(p=(0, 0, 0), mD=(.55, .1, 1.35), aD=(90, 20, 0), gD=(0,), wE=0, hE=(-1.1, -.2, .8), c=(0, 2, 0))), (.8, dict(mD=(.55, .15, 1.45), aD=(0, 90, 0), gD=(0, 0, 0, 0, 0, 180))), (1.2, dict(mD=(.55, .15, 1.45), aD=(0, 90, 0), gD=(0, 0, 0, 0, 0, 360))), (1.6, dict(mD=(.55, .1, 1.35), aD=(0, 90, 0), gD=(0, 0, 0, 0, 0, 540))), (2.0, dict(mD=(.55, .1, 1.3), aD=(0, 90, 0), gD=(0, 0, 0, 0, 0, 720), c=(0, 6, 0))), (2.5, dict(p=(0, 16, 0), mD=(.55, .1, 1.2), aD=(0, 92, 0), gD=(0, 0, 0, 0, 0, 720), wE=.7, c=(0, 18, 0)))], gira_fim=True)
# ------------------------------------------------- 10 alabardas
@ficha("AlabardaReal")
def _(a):
    G = pose((-32, 4, 0), (.85, -.2, 1.3), (4, 46, 0), lead="D", larg=.66, comp=.6, cima=-.38, wE=1); return dict(lib="HASTE", alonga=1, peso=3, larg=.7, guarda=G, descanso=pose((0, -2, 0), (1.42, -.2, .62), (0, 90, 0), (-1.5, -1.3, .05), cima=-.03, larg=.4, comp=.02),
        andar=dict(p=(0, -1, 0), mD=(1.35, -.05, .75), aD=(4, 90, 0), hE=(-1.5, -1.1, .2), solta=dict(D=.03, E=1.1)), correr=dict(p=(-8, 6, 0), mD=(.9, -.3, 1.1), aD=(70, 24, 0), wE=1),
        defesa=pose((-30, 2, 0), (.9, .3, 1.35), (-20, 62, 0), lead="D", cima=-.5, larg=.7, wE=1), combo=["estocada", "alto", "varre"], pesado=com(H["alto"], racha=True, fundo=.3), contra="estocada_alta", coldre=COSTAS_H(.3),
        equipar=dict(p=(18, 2, 4), sobe=.85, com=dict(cD=40), meio=dict(p=(0, -4, 0), mD=(1.05, .7, .9), aD=(0, 90, 0), wE=0)), inspecionar=[(.5, dict(p=(0, 0, 0), mD=(.5, .0, 1.25), aD=(0, 90, 0), wE=.9, c=(0, -10, 0))), (1.1, dict(mD=(.5, .25, 1.25), aD=(0, 90, 0), c=(0, -18, 0))), (1.6, dict(mD=(.5, .1, 1.25), aD=(0, 90, 180), c=(0, -10, 6))), (2.3, dict(mD=(.5, .0, 1.25), aD=(0, 90, 360), c=(0, 4, 0)))])
@ficha("AlabardaObsidiana")
def _(a):
    G = pose((26, 10, 0), (1.05, -.25, 1.15), (110, 34, 0), lead="E", larg=.85, comp=.5, cima=-.55, wE=1); return dict(lib="HASTE", alonga=1, peso=3, larg=.85, guarda=G, descanso=pose((-6, 3, 0), (1.1, .0, .82), (16, 126, 0), CINTO_E, cima=-.12, larg=.6, comp=.22),
        andar=dict(p=(-4, 4, 0), mD=(1.1, .0, .82), aD=(16, 124, 0), hE=(-1.5, -1.0, .25), solta=dict(D=.05, E=1.1)), correr=dict(p=(22, 10, 0), mD=(1.25, -.5, .9), aD=(124, 8, 0), wE=1),
        defesa=pose((10, 6, 0), (.85, .35, 1.3), (80, 20, 0), cima=-.6, larg=.85, wE=1), combo=["varre", "sobe", "giro", "salto"], pesado=com(H["salto"], racha=True, pulo=1.5), contra="varre", coldre=COSTAS_H(.3, -1),
        equipar=dict(p=(18, 2, 4), sobe=.85, com=dict(cD=40), meio=dict(p=(40, 4, 4), mD=(1.3, .5, .8), aD=(100, 50, 0), wE=.5)), inspecionar=[(.6, dict(p=(-16, 6, 0), mD=(.9, .0, 1.3), aD=(-60, 12, 0), wE=.9, c=(-10, 6, 0))), (1.3, dict(mD=(.9, .1, 1.3), aD=(-60, 16, 80), c=(-12, 2, 8))), (1.9, dict(mD=(.9, .2, 1.3), aD=(-50, 30, -60), c=(-10, -2, -8))), (2.5, dict(p=(0, 2, 0), mD=(1.0, .2, 1.0), aD=(10, 100, 0), wE=.3, c=(0, 0, 0)))])
# ------------------------------------------------- 11 martelos de guerra
@ficha("MarteloColosso")
def _(a):
    G = pose((18, 12, 2), (.55, -.45, 1.2), (34, 24, 0), larg=.85, comp=.55, cima=-.5, wE=1); return dict(lib="PESADA", alonga=1, peso=5, larg=.85, guarda=G, descanso=pose((0, 12, 0), (.2, -.35, 1.15), (0, -88, 0), cima=-.14, larg=.62, comp=.12, wE=1),
        andar=dict(p=(8, 8, 0), mD=(.9, -.05, .88), aD=(20, 126, 0), wE=1), correr=dict(p=(14, 12, 0), mD=(.75, -.45, 1.1), aD=(70, 16, 0), wE=1),
        defesa=pose((10, 8, 0), (.55, .1, 1.3), (-24, 64, 0), cima=-.62, larg=.85, wE=1), combo=["varre", "varre_volta", "esmaga"], pesado=com(M["salto"], pulo=1.1), contra="cabeca", coldre={"D": ("UpperTorso", (.62, -.35, 1.15), eixo3((-.38, .92, 0), (1, 0, 0)))},
        equipar=dict(p=(24, 6, 6), com=dict(cD=20), meio=dict(p=(10, 22, 4), mD=(.8, -.7, 1.0), aD=(30, -24, 0), wE=.8)), inspecionar=[(.8, dict(p=(6, 2, 0), mD=(.45, -.15, 1.25), aD=(0, 74, 0), c=(0, -4, 0))), (1.5, dict(mD=(.45, .0, 1.25), aD=(0, 82, 60), c=(0, -12, 6))), (2.1, dict(mD=(.45, -.1, 1.25), aD=(0, 78, -40), c=(0, -8, -6))), (2.8, dict(p=(0, 14, 0), mD=(.3, -.3, 1.2), aD=(0, 10, 0), c=(0, 8, 0)))])
@ficha("MarteloTaiko")
def _(a):
    G = pose((40, 8, 4), (.95, -.05, .95), (70, 66, 0), larg=.85, comp=.55, cima=-.55, wE=1); return dict(lib="PESADA", alonga=1, peso=4, larg=.85, guarda=G, descanso=pose((-4, 2, 0), (1.0, .0, .85), (14, 128, 0), CINTO_E, cima=-.14, larg=.6, comp=.24),
        andar=dict(p=(-2, 4, 0), mD=(1.0, .0, .85), aD=(14, 126, 0), hE=(-1.5, -1.0, .25), solta=dict(D=.05, E=1.1)), correr=dict(p=(26, 10, 0), mD=(1.05, -.55, .95), aD=(118, 6, 0), wE=1),
        defesa=pose((6, 6, 0), (.6, .35, 1.3), (-60, 20, 0), cima=-.6, larg=.85, wE=1), combo=["diagonal", "sobe", "giro", "esmaga"], ritmos=[1, .9, 1, 1], pesado=com(M["esmaga"], pulo=.9), contra="varre", coldre={"D": ("UpperTorso", (.6, -.5, 1.25), eixo3((-.4, .91, 0), (1, 0, 0)))},
        equipar=dict(p=(24, 6, 6), com=dict(cD=20), meio=dict(p=(46, 4, 6), mD=(1.15, .3, .8), aD=(90, 40, 0), wE=.8)), inspecionar=[(.6, dict(p=(-10, 6, 0), mD=(.35, -.35, 1.3), aD=(-60, 30, 0), wE=0, hE=(-1.0, .5, .9), c=(-14, 6, 0))), (.85, dict(hE=(-.95, .1, 1.35), c=(-14, 10, 0))), (1.05, dict(hE=(-1.0, .55, .95), c=(-14, 4, 0))), (1.25, dict(hE=(-.95, .1, 1.35), c=(-14, 10, 0))), (1.4, dict(hE=(-1.0, .5, 1.0))), (1.55, dict(hE=(-.95, .1, 1.35))), (1.75, dict(hE=(-1.1, .9, .7), c=(-8, -6, 0), mD=(.35, -.35, 1.3), aD=(-60, 30, 0))), (2.4, dict(p=(0, 0, 0), mD=(.8, -.1, 1.05), aD=(6, 100, 0), hE=(-1.2, -.5, .6), c=(0, 0, 0)))])
# ------------------------------------------------- 12 macas
@ficha("EstrelaAlva")
def _(a):
    G = pose((26, 5, 0), (1.1, -.05, 1.0), (-4, 78, 0), (-1.0, -.2, 1.0)); return dict(peso=2.5, guarda=G, descanso=pose((0, 0, 0), (1.05, -.55, .95), (-20, 78, 0), (-1.5, -1.25, .1), cima=-.06, larg=.45, comp=.2),
        andar=dict(p=(0, 0, 0), mD=(1.1, -.5, .95), aD=(-14, 80, 0), hE=(-1.45, -1.05, .2), solta=dict(D=.12, E=1)), correr=dict(p=(8, 4, 0), mD=(1.45, -.4, .55), aD=(20, 50, 0), hE=(-1.35, -.6, .35), solta=dict(D=.5, E=1)),
        defesa=pose((26, 2, 0), (.5, .35, 1.4), (-58, 30, 0), (-.7, .2, 1.3), cima=-.48, cD=25), combo=["diagonal", "reves", "pomo", "alto"], pesado=com(U["salto"], racha=True), contra="horizontal", coldre={"D": ("LowerTorso", (1.3, -.1, .5), eixo3((.1, .88, .45), (1, 0, 0)))},
        equipar=dict(p=(18, 4, 6), meio=dict(p=(0, -6, 0), mD=(.8, .8, 1.1), aD=(0, 90, 0), c=(0, -12, 0))), inspecionar=[(.6, dict(p=(0, 2, 0), mD=(.55, .0, 1.3), aD=(0, 88, 0), hE=(-.55, .0, 1.3), c=(0, 10, 0))), (1.3, dict(p=(0, -4, 0), mD=(.5, .6, 1.25), aD=(0, 90, 60), hE=(-.5, .5, 1.25), c=(0, -12, 0))), (2.0, dict(mD=(.5, .6, 1.25), aD=(0, 90, 180), c=(0, -14, 0))), (2.6, dict(p=(0, 2, 0), mD=(.8, .0, 1.2), aD=(0, 84, 0), hE=(-1.1, -.5, .8), c=(0, 2, 0)))])
@ficha("ClavaCiclope")
def _(a):
    G = pose((34, 14, 2), (1.35, -.35, .9), (30, 60, 0), (-.95, -.4, 1.1), larg=.85, comp=.5, cima=-.6); return dict(peso=4, larg=.85, guarda=G, descanso=pose((-8, 8, -3), (1.4, -1.05, .5), (16, -46, 0), (-1.5, -1.2, .35), cima=-.24, larg=.7, comp=.2),
        andar=dict(p=(-4, 9, 0), mD=(1.1, -.02, .82), aD=(8, 128, 0), hE=(-1.55, -1.1, .35), solta=dict(D=.06, E=1.2)), correr=dict(p=(14, 14, 0), mD=(1.52, -.9, .0), aD=(150, -18, 0), hE=(-1.4, -.5, .5), solta=dict(D=.2, E=1.1)),
        defesa=pose((20, 8, 0), (.55, .2, 1.4), (-30, 70, 0), (-.6, .1, 1.3), cima=-.66, larg=.85), combo=["horizontal", "diagonal", "salto"], pesado=com(U["alto"], racha=True, pulo=1.2), contra="sobe", coldre={"D": ("UpperTorso", (.6, -.6, 1.05), eixo3((-.45, .89, 0), (1, 0, 0)))},
        equipar=dict(p=(26, 8, 6), com=dict(cD=20), meio=dict(p=(30, 16, 4), mD=(1.45, -.7, .8), aD=(20, -10, 0))), inspecionar=[(.6, dict(p=(6, 8, 0), mD=(.8, -.1, 1.3), aD=(-10, 74, 0), c=(4, 2, 0))), (1.1, dict(mD=(.8, .0, 1.3), aD=(-10, 80, 70), c=(4, 0, 12))), (1.5, dict(mD=(.8, -.1, 1.3), aD=(-10, 76, 70), c=(4, 0, -12), hE=(-.6, .9, 1.0))), (1.8, dict(hE=(-.35, 1.1, .8), c=(0, 4, 8))), (2.05, dict(hE=(-.55, 1.1, .85), c=(0, 4, -4))), (2.3, dict(hE=(-.35, 1.1, .8), c=(0, 4, 8))), (2.8, dict(p=(-4, 8, 0), mD=(1.2, -.5, .9), aD=(10, 30, 0), hE=(-1.3, -.7, .6), c=(0, 4, 0)))])
