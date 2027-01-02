"""Folhas e videos de docs/capturas/animacoes, gravados do codigo do jogo. uso: MIN_JS=folha.js python3 entrega.py <pasta de trabalho> nome [nome...]"""
import json, os, subprocess, sys
AQ = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(AQ)); D = json.load(open(f"{R}/animacoes/fonte/.dados.json")); T = sys.argv[1]; SAI = f"{R}/docs/capturas/animacoes"; os.makedirs(SAI, exist_ok=True); os.makedirs(T, exist_ok=True)
NOME = {"LaminaPrimeiro": "Lâmina Primeira", "MachadinhasCorvo": "Machadinhas", "FoiceLouva": "Foice Louva-a-Deus", "LancaBambu": "Lança de Bambu", "AlabardaObsidiana": "Alabarda do Sol", "AlabardaReal": "Alabarda Real", "ArcoTsuru": "Arco Tsuru", "BestaAna": "Besta de Ironhold", "CajadoDragonete": "Cajado do Dragonete", "PatasNemeia": "Patas de Nemeia", "GarrasMorcego": "Garras do Morcego", "MarteloTaiko": "Martelo Taiko"}
def nome(i): return NOME.get(i, D["ITENS"][i]["nome"])
def cat(i): return int(D["ITENS"][i]["c"][:2])
ARMAS = [k for k, v in sorted(D["ITENS"].items(), key=lambda x: x[1]["c"]) if cat(k) <= 20]; VESTE = [k for k, v in sorted(D["ITENS"].items(), key=lambda x: x[1]["c"]) if cat(k) > 20]
def giro(i): return 62 if cat(i) == 13 else 48 if cat(i) == 14 else -38
def luta(i):
    r = [["toca", "equipar", "Sacar"], ["fim"], ["espera", .25]]
    if cat(i) in (13, 14): r += [["estado", "mira", True], ["toca", "mirar_entra", "Mirar"], ["fim"], ["espera", .35], ["toca", "disparar", "Disparar"], ["estado", "mira", False], ["fim"], ["toca", "recarregar", "Recarregar"], ["fim"]]
    return r + [["combo"], ["espera", .2], ["toca", "pesado", "Golpe pesado"], ["fim"], ["espera", .3], ["toca", "guardar", "Guardar"], ["fim"]]
def corpo(i): return [["estado", "alerta", False], ["rotulo", "Repouso"], ["espera", 1.3], ["estado", "velocidade", 9, "Andar"], ["espera", 1.5], ["estado", "velocidade", 20, "Correr"], ["espera", 1.3], ["estado", "chao", False, "Saltar"], ["estado", "subindo", True], ["espera", .35], ["estado", "subindo", False], ["espera", .3], ["estado", "chao", True], ["espera", .5], ["estado", "velocidade", 0], ["estado", "alerta", True], ["estado", "defesa", True, "Defender"], ["espera", .7], ["toca", "bloqueio", "Bloquear"], ["fim"], ["toca", "contra", "Contra-ataque"], ["estado", "defesa", False], ["fim"], ["toca", "inspecionar", "Inspecionar"], ["fim"], ["espera", .2]]
def roupa(i): return [["toca", "vestir", "Vestir"], ["fim"], ["espera", .3], ["toca", "inspecionar", "Inspecionar"], ["fim"], ["espera", .2], ["toca", "tirar", "Tirar"], ["fim"]]
HEROIS = ["MarteloColosso", "ArcoEspiritual", "LivroMundos", "FoiceLouva", "AsasFenix", "KatanaLunar"]
V = {"1-destaques": (HEROIS, luta, 3, 420, 380, 30), "2-laminas": (ARMAS[:10], luta, 5, 256, 270, 20), "3-machados-adagas-foices-lancas": (ARMAS[10:20], luta, 5, 256, 270, 20), "4-martelos-macas-arcos-bestas": (ARMAS[20:28], luta, 4, 320, 290, 20), "5-magia-punhos-garras": (ARMAS[28:36], luta, 4, 320, 290, 20), "6-chicotes-e-escudos": (ARMAS[36:40], luta, 4, 320, 320, 20), "7-andar-correr-saltar-defender": (["GladioRecruta", "KatanaOni", "IrmasJade", "MachadoRaiz", "FoiceBarqueiro", "LancaTempestade", "MarteloColosso", "GrimorioDevorador", "GarrasTigre", "EscudoStonehaven"], corpo, 5, 256, 270, 20), "8-vestir-armaduras": (VESTE, roupa, 5, 256, 270, 20)}
def grava(ped, n): json.dump(ped, open(f"{T}/{n}.p.json", "w")); subprocess.run(["/opt/ferramentas/bin/lune", "run", "grava.luau", f"{T}/{n}.p.json", f"{T}/{n}.json"], cwd=AQ, check=True); return json.load(open(f"{T}/{n}.json"))
def desenha(tr, n, ids): tr["glb"] = {i: dict(url=f"/r/equipamentos/biblioteca/{D['ITENS'][i]['c']}/{i}/{i}.glb", neon={k: p["neon"] for k, p in D["PECAS"].items() if p["i"] == i and p.get("neon")}) for i in ids}; tr["grav"] = [f"{T}/{n}.json"]; json.dump(tr, open(f"{T}/{n}.t.json", "w")); subprocess.run(["node", "jogo.mjs", f"{T}/{n}.t.json"], cwd=AQ, check=True)
def video(n):
    ids, rot, cols, w, h, fps = V[n]; G = grava([dict(id=i, fps=fps, giro=giro(i), asp=w / h, roteiro=rot(i)) for i in ids], n); dura = min(max(len(g["quadros"]) for g in G), int(fps * 15)); print(n, [round(len(g["quadros"]) / fps, 1) for g in G], "s", flush=True)
    desenha(dict(w=w, h=h, cols=cols, letra=13, videos=[dict(arq=f"{SAI}/{n}.mp4", fps=fps, quadros=dura, crf=24, celulas=[dict(g=g, n=nome(i)) for g, i in enumerate(ids)])]), n, ids)
def fases(n, ids):      # como na referencia: preparo, acao e retorno
    P = []
    for i in ids: P.append(dict(id=i, fps=60, giro=giro(i), asp=1, roteiro=([["estado", "mira", True], ["toca", "mirar_entra"], ["fim"], ["espera", .3], ["rotulo", "P"], ["espera", .05], ["toca", "disparar", "A"], ["estado", "mira", False], ["fim"], ["rotulo", "R"], ["espera", .3]] if cat(i) in (13, 14) else [["espera", .05], ["toca", "pesado", "A"], ["fim"], ["rotulo", "R"], ["espera", .2]])))
    G = grava(P, n); q = []
    import re
    for g, (i, x) in enumerate(zip(ids, G)):
        t = open(f"{R}/animacoes/studio/Dados/{i}.luau").read(); N = len(x["quadros"])
        if cat(i) in (13, 14): a = next(k for k, f in enumerate(x["quadros"]) if f["rotulo"] == "A"); k = [a - 2, a + 4, min(N - 1, a + 40)]
        else: m = re.search(r'n="pesado",d=([\d.]+).*?e=\{(.*?)\}\}?[,}]', t); im = [float(v) for v in re.findall(r'"(?:Impacto|Magia|Disparo)",([\d.]+)', m.group(2))]; d = float(m.group(1)); h = im[0] if im else d * .45; f0 = 3; k = [f0 + int(h * 60 * .62), f0 + int((h + (.3 if cat(i) in (15, 16) else .05)) * 60), min(N - 1, f0 + int((h + (d - h) * .72) * 60))]
        q += [dict(g=g, i=k[j], t=f"{nome(i)}" if j == 0 else ["", "Ação", "Retorno"][j]) for j in range(3)]
    desenha(dict(w=300, h=270, cols=6, letra=14, imagens=[dict(arq=f"{SAI}/{n}.jpg", quadros=q)]), n, ids)
if __name__ == "__main__":
    for n in sys.argv[2:]:
        if n in V: video(n)
        elif n == "golpes-1": fases(n, ARMAS[:20])
        elif n == "golpes-2": fases(n, ARMAS[20:40])
