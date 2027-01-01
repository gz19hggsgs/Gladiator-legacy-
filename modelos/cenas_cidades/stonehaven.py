familias("stonehaven_casas", "stonehaven_urbano", "comum_carga", "comum_praca", "comum_caminho"); NEON["padrao"] = COR_LUZ["Stonehaven"]; terreno("#72814f", "#8f8a5c", k=.3); rua("Stonehaven", (0,), -88, 70)
varios("""
StonehavenSalaoDosGuerreiros 0 86 0
StonehavenCasaAlta -28 -14 80
StonehavenTaverna 31 -6 -76
StonehavenCasaLonga -36 52 48
StonehavenQuartel 52 54 -38
StonehavenCasaPequena -66 26 66
StonehavenCasaAlta 78 28 -60
StonehavenCasaLonga -70 84 40
StonehavenCasaPequena 50 96 -30
StonehavenCirculo -29 20 0
StonehavenMarco 16 50 -14 .9
StonehavenFogueira 20 24 0
StonehavenPoste -9 -34 0
StonehavenPoste 9 -18 180
StonehavenPoste -9 2 0
StonehavenPoste 9 36 180
StonehavenEstandarte -10 62 0
StonehavenEstandarte 10 64 0
StonehavenBoneco -14 -27 30
StonehavenBoneco -13 -40 60
StonehavenAlvo 15 -42 -40
StonehavenBarraca 17 -30 -66
StonehavenBanco -10 -6 80
StonehavenCerca -12.5 -50 90
StonehavenCerca 12.5 -52 90
Lenha 11 4 90
TocoLenha 13 12 40
BarrisPilha -13 -18 0
Braseiro -8 48 0
Braseiro 8 48 0
FenoFardo -15 -48 20
""")
mata((("PinheiroB", -40, 130, 1.6), ("PinheiroA", 4, 138, 1.6), ("PinheiroB", 60, 132, 1.6), ("PinheiroA", -96, 120, 1.5), ("PinheiroB", 104, 96, 1.5), ("PinheiroA", -52, -4, 1.1), ("PinheiroB", 58, 14, 1.1), ("PinheiroA", 90, 130, 1.6), ("PinheiroB", -70, 140, 1.6), ("RochaC", -20, -30, 1), ("RochaB", 24, 40, 1), ("ArbustoB", 20, -18, .6), ("RelvaB", -10, -22, 1), ("RelvaE", 10, -8, 1)))
sol((-.6, -.55, .55), 4.0, (1, .88, .7)); sol((.8, -.2, .5), .5, (.7, .82, 1)); ceu("#a6bdd6", .92); camera((2, -74, 14), (0, 20, 15), 27)
