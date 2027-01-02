"""Escreve docs/equipamentos.md a partir de biblioteca/catalogo.json e das receitas de efeito. uso: documentar.py receitas.json"""
import json, os, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A); from itens import *
K = json.load(open(f"{A}/biblioteca/catalogo.json")); R = json.load(open(sys.argv[1]))["ITENS"]; n = lambda x, c=1: f"{x:,.{c}f}".replace(",", "_").replace(".", ",").replace("_", "."); total = sum(d["triangulos"] for d in K.values())
NOME = dict(Brasa="brasas", Poeira="poeira de luz", Estrela="cintilação", Alma="almas", Petala="pétalas", Pena="penas", Papel="papéis", Folha="folhas", Raio="raio", Gota="gotas", Bruma="fumaça", Runa="runas", Anel="onda de som")
L = open(f"{A}/guia.md").read().replace("{TOTAL}", n(total, 0)).replace("{MENOR}", n(min(d["triangulos"] for d in K.values()), 0)).replace("{MAIOR}", n(max(d["triangulos"] for d in K.values()), 0)).rstrip().split("\n")
for c, (p, nome) in enumerate(CATS, 1):
    L += ["", f"### {nome}", "", f"![{nome}](capturas/equipamentos/{p}.jpg)", "", "| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |", "|---|---|---|---|---|"]
    for i, d in K.items():
        if d["pasta"] != p: continue
        e = R.get(i) or {}; ef = ", ".join(dict.fromkeys(NOME[q[1]] for q in e.get("camadas") or [])) or ("só luz" if e.get("luz") else "nenhum"); L.append(f"| [{d['nome']}](../equipamentos/biblioteca/{p}/{i}) (`{i}`) | {d['estilo']} | {' x '.join(n(x) for x in d['studs'])} | {n(d['triangulos'], 0)} | {ef} |")
open(f"{A}/../docs/equipamentos.md", "w").write("\n".join(L) + "\n"); print("docs/equipamentos.md", len(L), "linhas")
