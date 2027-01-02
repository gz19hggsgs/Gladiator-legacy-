"""Boneco de blocos usado SO nas imagens de teste, no lugar do personagem do jogador (no jogo aparece o personagem de verdade)."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estojo import *
novo("Boneco", "fantasia", 3)
PELE = tinta("tecido", "#c99a72"); CAMISA = tinta("tecido", "#8f4a3a"); CALCA = tinta("tecido", "#3f3a58"); BOTA = tinta("couro", "#5a3a2c"); CABELO = tinta("tecido", "#3a2a2c"); ESC = tinta("tecido", "#2a2030")
with icone("Boneco", olhar=(.38, -1, .10), zoom=.98) as p:
    caixa(p + "tronco", (2.0, 1.0, 2.0), pos=(0, 0, 3.0), base=False, bisel=.12, tinta=CAMISA); caixa(p + "cinto", (2.06, 1.06, .28), pos=(0, 0, 2.12), base=False, bisel=.05, tinta=BOTA); caixa(p + "fivela", (.36, .12, .3), pos=(0, -.56, 2.12), base=False, bisel=.04, tinta=BRONZE)
    for s, l in ((-1, "e"), (1, "d")):
        caixa(p + "braco" + l, (.94, .94, 1.1), pos=(s * 1.52, 0, 3.44), base=False, bisel=.12, tinta=CAMISA); caixa(p + "mao" + l, (.90, .90, .94), pos=(s * 1.52, 0, 2.44), base=False, bisel=.12, tinta=PELE); caixa(p + "pulso" + l, (.98, .98, .2), pos=(s * 1.52, 0, 2.66), base=False, bisel=.05, tinta=BOTA)
        caixa(p + "perna" + l, (.94, .94, 1.25), pos=(s * .51, 0, 1.36), base=False, bisel=.10, tinta=CALCA); caixa(p + "bota" + l, (.98, 1.06, .78), pos=(s * .51, -.03, .39), base=False, bisel=.12, tinta=BOTA)
        caixa(p + "olho" + l, (.14, .06, .26), pos=(s * .24, -.61, 4.72), base=False, bisel=.05, tinta=ESC)
    caixa(p + "cabeca", (1.22, 1.18, 1.2), pos=(0, 0, 4.62), base=False, bisel=.34, tinta=PELE); caixa(p + "cabelo", (1.34, 1.32, .52), pos=(0, .05, 5.12), base=False, bisel=.24, tinta=CABELO); caixa(p + "nuca", (1.32, .4, .9), pos=(0, .52, 4.82), base=False, bisel=.18, tinta=CABELO); caixa(p + "boca", (.34, .05, .07), pos=(0, -.60, 4.36), base=False, bisel=.02, tinta=ESC)
revela(PASTA)
