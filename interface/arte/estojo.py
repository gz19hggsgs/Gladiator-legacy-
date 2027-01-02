"""Estojo de icones: cada bloco `with icone(...)` e um objeto; `revela` assa a pintura e fotografa um por um com fundo transparente."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "modelos"))
import numpy as np
from kit import *
from forja.revisao import Estudio
from forja.textura import assar
from forja.nucleo import C
LISTA = []
# tintas do mundo
BRONZE = tinta("metal", "#b57f48", fio="#f3cf96", miolo="#6e4426"); OURO = tinta("ouro", "#f0b43c"); FERRO = tinta("metal", "#6f7488", fio="#dfe6f6", miolo="#4b4f63"); ACO = tinta("metal", "#9aa6bd", fio="#f4f8ff", miolo="#5d6580")
ESCURO = tinta("metal", "#4c4860", fio="#bdb6d6"); COURO = tinta("couro", "#8a5433"); COURO2 = tinta("couro", "#5f3b2b"); MADEIRA = tinta("madeira", "#8b6243"); MADEIRA2 = tinta("madeira", "#5f4539")
LAVANDA = tinta("pedra", "#8b86a3", rachaduras=.3); OSSO = tinta("osso", "#eadcc0"); VERMELHO = tinta("tecido", "#b8433a"); PERGA = tinta("tecido", "#ecd9b0")
CIANO, LILAS_, BRASA, DOURADA, GELO, VERDE = "#67e6e6", "#b58cff", "#ff7a2e", "#ffcf4a", "#8fd8ff", "#7fe08a"
def acesa(cor): return tinta("neon", cor)
def gem(cor, a=.55): return tinta("gema", cor, aceso=a)

class icone:
    """tomba = giro em graus no plano da foto (arma na diagonal); olhar = de onde a camera ve."""
    def __init__(s, nome, tomba=0, olhar=(.42, -1, .30), zoom=.97, maior=1, lente=90): s.n, s.t, s.o, s.z, s.m, s.l = nome, tomba, olhar, zoom, maior, lente
    def __enter__(s): s.antes = {o.name for o in pecas()}; return s.n + "_"
    def __exit__(s, t, v, tb):
        if t: return False
        L = [o for o in pecas() if o.name not in s.antes]
        for o in L:
            g = str(o.get("f_grupo") or ""); o["f_grupo"] = s.n + "Luz" if "luz" in g.lower() else s.n
        mover(L, rot=(0, s.t, 0), pos=(len(LISTA) * 16, 0, 0)); LISTA.append((s.n, s.o, s.z, s.m, s.l))

def revela(pasta, textura=2048):
    r = os.environ.get("FORJA_RASCUNHO") == "1"; pasta = os.path.abspath(pasta); os.makedirs(pasta, exist_ok=True)
    for g in {str(o["f_grupo"]) for o in pecas()}:
        if g.endswith("Luz"): neon(g)
    tri = sum(len(p.vertices) - 2 for o in pecas() for p in o.data.polygons); assar(pasta, 1024 if r else textura, clarao=.22)
    for n, olhar, z, maior, lente in LISTA:
        objs = [o for o in C.finais if o.name.split(".")[0] in (n, n + "Luz")]; e = Estudio(objs); e._sol((-.5, .9, .5), 1.3, (.80, .86, 1))
        bg = next(q for q in e.w.node_tree.nodes if q.type == "BACKGROUND"); bg.inputs[1].default_value = .80
        L = (320 if r else 560) * (2 if n == "Logo" else maior); np.save(f"{pasta}/{n}.npy", (np.clip(e.foto(olhar, L, L, zoom=z, lente=lente), 0, 1) * 255).astype(np.uint8)); e.fechar()
    print(f"[forja] {len(LISTA)} icones, {tri} triangulos")
