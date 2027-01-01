familias("eldoria_casas", "eldoria_urbano", "comum_carga", "comum_praca", "comum_caminho"); NEON["padrao"] = COR_LUZ["Eldoria"]; LUZ = 260; terreno("#5f7f66", "#7f9a78", k=.25); rua("Eldoria", (-6, 6), -88, 8); por("EldoriaCaminhoLargo", 0, 24, .1, 0, 1.45); rua("Eldoria", (-6, 6), 46, 92)
varios("""
EldoriaTorreArcana 0 104 0
EldoriaBiblioteca -38 44 62
EldoriaCasaDeEncantamentos 36 54 -52
EldoriaTorreDeEstudo -26 -6 80
EldoriaCasaRedonda 25 -14 -80
EldoriaTaverna 34 12 -74
EldoriaCasaLonga -62 84 40
EldoriaTorreDeEstudo 66 84 -40
EldoriaCasaRedonda -66 12 60
EldoriaTorreDeEstudo -36 104 20
EldoriaFonte 0 24 0
EldoriaPoste -14 -30 0
EldoriaPoste 14 -24 180
EldoriaPoste -14 10 0
EldoriaPoste 14 42 180
EldoriaPoste -14 42 0
EldoriaObelisco -15 64 0
EldoriaObelisco 15 64 0
EldoriaAltar 24 32 -60 .9
EldoriaBarraca 18 -36 -60
EldoriaBanco 13 12 -40
EldoriaBanco -13 14 50
EldoriaEstandarte -13 -14 0
EldoriaEstandarte 13 -2 0
EldoriaCerca -14.5 -44 90
EldoriaCerca -14.5 -53 90
Canteiro -14 -22 90
VasoArvore 14 -12 0
VasoArvore -15 30 0
""")
mata((("LunariaA", -50, 16, 1.1), ("LunariaB", 56, 30, 1.1), ("LunariaA", 24, 112, 1.3), ("LunariaB", -90, 110, 1.4), ("PinheiroB", 70, 136, 1.5), ("PinheiroA", -50, 146, 1.5), ("BetulaA", 92, 92, 1.3), ("CristalCiano", -17, -38, 1), ("CristalLilas", 20, -22, .8), ("FlorLua", 14, -18, 1), ("TapeteDeEstrelas", -15, 2, 1)))
sol((-.55, -.60, .55), 3.3, (1, .88, .84)); sol((.8, -.2, .5), .7, (.66, .74, 1)); ceu("#8f9fd6", .72); NEV = ("#a9b2dc", .75); camera((2, -74, 13), (0, 24, 22), 25)
