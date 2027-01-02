"""Gera comum/Equipamentos.luau: os 50 equipamentos com raridade, tipo e atributos.
Alcance vem do tamanho do modelo, velocidade do tempo real dos golpes, dano da raridade e do ritmo (golpe lento bate mais forte). Numeros de demonstracao ate a etapa de combate.
uso: python3 arte/gera_catalogo.py   (dentro de interface/)"""
import json, os, re, sys
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(A, "../.."); sys.path.insert(0, f"{R}/equipamentos"); from itens import I
CLASSES = [("Espadas", "Uma mão"), ("Espadas grandes", "Duas mãos"), ("Katanas", "Duas mãos"), ("Espadas duplas", "Um par"), ("Machados", "Duas mãos"), ("Machados duplos", "Um par"), ("Adagas", "Uma mão"), ("Foices", "Duas mãos"), ("Lanças", "Duas mãos"), ("Alabardas", "Duas mãos"), ("Martelos", "Duas mãos"), ("Maças", "Uma mão"), ("Arcos", "Duas mãos"), ("Bestas", "Duas mãos"), ("Cajados", "Duas mãos"), ("Grimórios", "Flutua na mão"), ("Manoplas", "Um par"), ("Garras", "Um par"), ("Chicotes", "Não usa escudo"), ("Escudos", "Uma mão"), ("Capacetes", "Armadura"), ("Peitorais", "Armadura"), ("Calças", "Armadura"), ("Botas", "Armadura"), ("Braçadeiras", "Armadura")]
RAR = dict(Comum="GladioRecruta BracadeirasCouro", Incomum="LancaBambu AlabardaReal CajadoDragonete VinhaCarnivora EscudoStonehaven PeitoralBronze CalcasArenario", Raro="IrmasJade MachadoCrescente PresaSerpente ClavaCiclope BestaAna GrimorioDevorador ElmoGladiador GrevasFerro", Epico="KopeshSol KatanaLunar MachadinhasCorvo EspinhoRosa FoiceBarqueiro ArcoTsuru CajadoAstrolabio GarrasMorcego EscudoDraconico HakamaOni SuneateOni", Lendario="KatanaOni LabrisMinotauro FoiceLouva LancaTempestade MarteloTaiko BestaEscorpiao PatasNemeia EspinhaWyrm KabutoOni KoteOni", Mitico="MandibulaLeviata AsasFenix AlabardaObsidiana MarteloColosso PunhosVulcao DouOni", Ancestral="MachadoRaiz ArcoEspiritual LivroMundos GarrasTigre", Divino="LaminaPrimeiro EstrelaAlva"); RAR = {i: r for r, s in RAR.items() for i in s.split()}; assert set(RAR) == set(I), set(RAR) ^ set(I)
DANO = dict(Comum=38, Incomum=50, Raro=66, Epico=84, Lendario=104, Mitico=126, Ancestral=148, Divino=172); DEF = dict(Comum=10, Incomum=18, Raro=26, Epico=36, Lendario=46, Mitico=58)
LONGE = {13: 80, 14: 70, 15: 30, 16: 40, 17: 3, 18: 4, 19: 11, 20: 3}; CRIT = {3: 14, 4: 10, 6: 8, 7: 20, 8: 9, 9: 6, 13: 12, 14: 10, 18: 18, 1: 5, 2: 6, 12: 4, 5: 7, 19: 6, 10: 5}; PECA = {21: (.72, .6), 22: (1.1, 1.0), 23: (.68, .4), 24: (.56, .3), 25: (.45, .2)}
idx = open(f"{R}/animacoes/studio/Indice.luau").read(); D = json.load(open(f"{R}/animacoes/fonte/.dados.json")); REC = open(f"{A}/../comum/Recortes.luau").read(); folha = {}
for m in re.finditer(r"^\t(arsenal\d?) = \{(.*?)^\t\}", REC, re.M | re.S):
    for i in re.findall(r"(\w+) = \{", m[2]): folha[i] = m[1]
L = []; ordem = list(RAR)
for m in re.finditer(r'^\t(\w+) = \{ cat = (\d+), uso = "\w+",(.*?) clipes = \{(.*)\} \},?$', idx, re.M):
    i, c, x, cl = m[1], int(m[2]), m[3], m[4]; uma = "uma = true" in x; peso = float(re.search(r"peso = ([\d.]+)", x)[1]); T = [float(t) for n, t in re.findall(r'\{ "(\w+)", ([\d.]+)', cl) if n.startswith("leve")]; r = RAR[i]; a = {}
    if c <= 20:
        t = sum(T) / len(T); a["dano"] = round(DANO[r] * (t / .855) ** .9 * (.88 if uma else 1) * (.45 if c == 20 else 1)); alto = max(D["PECAS"][p]["t"][1] for p in D["ITENS"][i]["p"]); a["alcance"] = LONGE.get(c) or max(3, round(alto)); a["velocidade"] = round(32 * (.855 / t) ** 1.25)
        if c == 20: a.update(defesa=round(DEF[r] * .9), vida=round(DEF[r] * .8)); del a["alcance"]
        elif c in CRIT: a["critico"] = CRIT[c]
        elif c in (11, 17): a["vida"] = round(DANO[r] * .3)
        elif c in (15, 16): a["estamina"] = round(DANO[r] * .3)
    else:
        k, v = PECA[c]; a["defesa"] = round(DEF[r] * k); a["vida"] = round(DEF[r] * v); a[{21: "critico", 22: "estamina", 23: "estamina", 24: "velocidade", 25: "velocidade"}[c]] = {21: 2, 22: -5, 23: 10, 24: -3, 25: 3}[c] if peso > 1.6 or c != 21 else 3
    a = {k: v for k, v in a.items() if v}; n, fr = I[i][1], I[i][3]; tipo = {20: "escudo", 21: "capacete", 22: "peitoral", 23: "pernas", 24: "botas", 25: "luvas"}.get(c, "arma"); cat = "Armas" if c < 20 else "Escudos" if c == 20 else "Armaduras"
    L.append(f'\t{{ id = "{i}", nome = "{n}", cat = "{cat}", rar = "{r}", tipo = "{tipo}", classe = {c}, {"duas = true, " if tipo == "arma" and not uma else ""}folha = "{folha[i]}", atr = {{ {", ".join(f"{k} = {v}" for k, v in a.items())} }}, texto = "{fr}" }},')
assert len(L) == 50; cls = "\n".join(f'\t{{ nome = "{n}", maos = "{k}" }},' for n, k in CLASSES)
open(f"{A}/../comum/Equipamentos.luau", "w").write(f'''--!nonstrict
-- Os 50 equipamentos com modelo 3D. Arquivo gerado por arte/gera_catalogo.py. Numeros de demonstracao ate a etapa de combate.
-- classe = tipo da arma ou peca (1 a 25) | duas = ocupa as duas maos, entao nao combina com escudo
local E = {{}}
E.classes = {{
{cls}
}}
E.itens = {{
{chr(10).join(L)}
}}
return E
''')
for l in L: print(re.sub(r', folha.*?atr = ', ' ', l)[6:150])
