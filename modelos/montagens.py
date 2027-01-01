"""Receitas de montagem: que pecas formam cada casa. Vale para o Blender (cenas) e para o Studio (montar-cidades.luau).
Cada item: (peca, x, y, z, giro) em studs e graus; frente = -y. Terreo 12, andar 10."""
def casa(c, terreo, andar=0, telhado="A", extras=(), at=None):
    """Empilha terreo, andares e telhado; extras entram como estao."""
    r, z = [(f"{c}{terreo}", 0, 0, 0, 0)], 12
    for _ in range(andar): r.append((f"{c}Andar{telhado}", 0, 0, z, 0)); z += 10
    return r + [(f"{c}Telhado{telhado}", 0, 0, z, 0)] + [(f"{c}{n}" if not n.startswith("_") else n[1:], x, y, zz, g) for n, x, y, zz, g in extras]
M = {}
def cidade(c, **k): M.update({c + n: v for n, v in k.items()})
cidade("Valdora",
    CasaPequena=casa("Valdora", "TerreoA", 0, "A", [("Chamine", 4.5, 3.5, 20, 0)]),
    CasaAlta=casa("Valdora", "TerreoA", 1, "A", [("Chamine", -4.5, 3.5, 30, 0)]),
    CasaLonga=casa("Valdora", "TerreoB", 0, "B", [("Chamine", 7, 3, 20.5, 0), ("Varanda", 12, 0, 0, 90)]),
    Sobrado=casa("Valdora", "TerreoB", 1, "B", [("Chamine", -7, 3.5, 30, 0), ("Sacada", 0, -8.7, 12.6, 0)]),
    Loja=casa("Valdora", "TerreoLoja", 1, "B", [("Chamine", 8, 3.5, 30, 0)]),
    Taverna=casa("Valdora", "TerreoB", 1, "B", [("Varanda", 0, -8, 0, 0), ("Placa", -11, -8.6, 20, 0), ("Chamine", 7, 3.5, 30, 0), ("Chamine", -8, 3.5, 30, 0)]),
    Guilda=casa("Valdora", "TerreoB", 2, "B", [("Torre", 17.5, 2, 0, 0), ("Sacada", 0, -8.7, 12.6, 0), ("Chamine", -8, 3.5, 40, 0)]))
if __name__ == "__main__":
    import json, os; json.dump(M, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "montagens.json"), "w"), indent=0)
