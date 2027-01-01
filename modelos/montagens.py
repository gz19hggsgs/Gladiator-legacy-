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
cidade("Ironhold",
    CasaPequena=casa("Ironhold", "TerreoA", 0, "A", [("Chamine", 5.2, 4, 15.5, 0)]),
    CasaAlta=casa("Ironhold", "TerreoA", 1, "A", [("Chamine", -5.2, 4, 25.5, 0), ("Placa", -5, -8.2, 20, 0)]),
    CasaLonga=casa("Ironhold", "TerreoB", 0, "B", [("Chamine", 8, 3.5, 15.5, 0), ("Telheiro", 12.4, 0, 0, 90)]),
    Sobrado=casa("Ironhold", "TerreoB", 1, "B", [("Chamine", -8, 3.5, 25.5, 0)]),
    Forja=casa("Ironhold", "Oficina", 0, "B", [("Chamine", 7.5, 3, 15, 0), ("Placa", -12, -8.2, 11, 0)]),
    Taverna=casa("Ironhold", "TerreoB", 1, "B", [("Telheiro", 0, -8.2, 0, 0), ("Placa", -11, -8.4, 20, 0), ("Chamine", 8, 3.5, 25.5, 0), ("Chamine", -8, 3.5, 24, 0)]),
    Fundicao=casa("Ironhold", "Oficina", 1, "B", [("Fornalha", 24, 2, 0, 0), ("Chamine", -8, 3.5, 25.5, 0), ("Chamine", -2, 4.5, 24, 0), ("Telheiro", -12.4, 0, 0, -90)]))
cidade("Silverbrook",
    CasaPequena=casa("Silverbrook", "TerreoA", 0, "A", [("Chamine", 5, 4, 19, 0)]),
    CasaAlta=casa("Silverbrook", "TerreoA", 2, "A", [("Chamine", -5, 4, 39, 0), ("Sacada", 0, -8, 12.6, 0)]),
    CasaLonga=casa("Silverbrook", "TerreoB", 0, "B", [("Chamine", 8, 4, 19, 0)]),
    Sobrado=casa("Silverbrook", "TerreoB", 1, "B", [("Chamine", -8, 4, 29, 0), ("Sacada", 0, -8, 12.6, 0)]),
    Loja=casa("Silverbrook", "Arcada", 1, "B", [("Chamine", 8, 4, 29, 0), ("Placa", -11.5, -8.2, 11, 0)]),
    Taverna=casa("Silverbrook", "TerreoB", 1, "B", [("Chamine", 8, 4, 29, 0), ("Chamine", -8, 4, 29, 0), ("Placa", -11, -8.2, 20, 0)]),
    CasaDeLeiloes=casa("Silverbrook", "Arcada", 2, "B", [("Cupula", 0, 0, 44, 0), ("Sacada", 0, -8, 12.6, 0), ("Chamine", 9, 4, 39, 0), ("Chamine", -9, 4, 39, 0)]))
cidade("Stonehaven",
    CasaPequena=casa("Stonehaven", "TerreoA", 0, "A", [("Chamine", 5, 4, 18, 0)]),
    CasaAlta=casa("Stonehaven", "TerreoA", 1, "A", [("Chamine", -5, 4, 28, 0), ("Escudos", 0, -8.4, 19, 0)]),
    CasaLonga=casa("Stonehaven", "TerreoB", 0, "B", [("Chamine", 8, 3.5, 18, 0), ("Escudos", -6, -8.4, 9, 0)]),
    Taverna=casa("Stonehaven", "TerreoB", 1, "B", [("Portico", 0, -8, 0, 0), ("Placa", -11, -8.4, 20, 0), ("Chamine", 8, 3.5, 28, 0)]),
    Quartel=casa("Stonehaven", "TerreoB", 1, "B", [("Torre", 21, 0, 0, 0), ("Escudos", 0, -8.4, 18, 0), ("Chamine", -8, 3.5, 28, 0)]),
    SalaoDosGuerreiros=[("StonehavenTerreoB", 0, 0, 0, 0), ("StonehavenTerreoB", 0, 16, 0, 180), ("StonehavenAndarB", 0, 0, 12, 0), ("StonehavenAndarB", 0, 16, 12, 180), ("StonehavenTelhadoB", 0, 0, 22, 0), ("StonehavenTelhadoB", 0, 16, 22, 180), ("StonehavenPortico", 0, -8, 0, 0), ("StonehavenEscudos", 0, -8.4, 19, 0), ("StonehavenChamine", 8, 8, 27, 0)])
cidade("Eldoria",
    CasaRedonda=casa("Eldoria", "TerreoA", 0, "A"),
    TorreDeEstudo=casa("Eldoria", "TerreoA", 2, "A", [("Sacada", 0, -7.3, 22.5, 0)]),
    CasaLonga=casa("Eldoria", "TerreoB", 0, "B"),
    Biblioteca=casa("Eldoria", "TerreoB", 1, "B", [("Arcobotante", -19.6, 4, 0, 180), ("Arcobotante", 19.6, 4, 0, 0)]),
    Taverna=casa("Eldoria", "TerreoB", 1, "B", [("Placa", -11, -8.4, 20, 0), ("Sacada", 0, -8, 12.6, 0)]),
    CasaDeEncantamentos=casa("Eldoria", "TerreoB", 1, "B", [("TerreoA", 18, 0, 0, 0), ("AndarA", 18, 0, 12, 0), ("AndarA", 18, 0, 22, 0), ("TelhadoA", 18, 0, 32, 0), ("Placa", -11, -8.4, 20, 0)]),
    TorreArcana=[("EldoriaTorre", 0, 0, 0, 0), ("EldoriaPinaculo", -14, -6, 0, 0), ("EldoriaPinaculo", 14, -6, 0, 0)])
cidade("Ravenwood",
    CasaPequena=casa("Ravenwood", "TerreoA", 0, "A"),
    CasaAlta=casa("Ravenwood", "TerreoA", 1, "A", [("Placa", -7.4, -8, 10.4, 0)]),
    CasaLonga=casa("Ravenwood", "TerreoB", 0, "B", [("Respiro", -5, 0, 20.5, 0)]),
    Sobrado=casa("Ravenwood", "TerreoB", 1, "B"),
    Taverna=casa("Ravenwood", "TerreoB", 1, "B", [("Portico", 0, -8, 0, 0), ("Placa", -11.4, -8, 10.4, 0), ("Respiro", 5, 0, 30.5, 0)]),
    CasaDosCompanheiros=casa("Ravenwood", "TerreoB", 2, "B", [("Portico", 0, -8, 0, 0)]),
    SantuarioDosEspiritos=[("RavenwoodPagode", 0, 0, 0, 0), ("RavenwoodAmuletos", 0, -14, 9, 0)])
if __name__ == "__main__":
    import json, os; json.dump(M, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "montagens.json"), "w"), indent=0)
