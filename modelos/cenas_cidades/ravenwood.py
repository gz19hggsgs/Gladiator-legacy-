familias("ravenwood_casas", "ravenwood_urbano", "comum_carga", "comum_praca", "comum_caminho"); NEON["padrao"] = COR_LUZ["Ravenwood"]; LUZ = 900; terreno("#56704a", "#6f8456", k=.3); rua("Ravenwood", (0,), -88, 90)
varios("""
RavenwoodSantuarioDosEspiritos 0 112 0
RavenwoodPortao 0 46 0
RavenwoodMuralha -25.6 46 0
RavenwoodMuralha 25.6 46 0
RavenwoodCasaAlta -27 -10 78
RavenwoodTaverna 29 -2 -74
RavenwoodCasaPequena -28 20 64
RavenwoodSobrado 48 74 -40
RavenwoodCasaDosCompanheiros -46 78 40
RavenwoodCasaLonga -66 34 60
RavenwoodCasaAlta 74 36 -56
RavenwoodLanternaPedra -9 30 0
RavenwoodLanternaPedra 9 30 0
RavenwoodLanternaPedra -9 62 0
RavenwoodLanternaPedra 9 62 0
RavenwoodGuardiao -10 38 0
RavenwoodGuardiao 10 38 0
RavenwoodFonte 19 24 -30
RavenwoodPoste -9 -30 0
RavenwoodPoste 9 -18 180
RavenwoodPoste -9 4 0
RavenwoodSantuario 21 -38 -50 1
RavenwoodBarraca -17 -38 66
RavenwoodBanco 10 6 80
RavenwoodEstandarte -9 -18 0
RavenwoodEstandarte 9 -46 0
RavenwoodCerca -13 -54 90
RavenwoodCerca -13 -26 90
RavenwoodCerca 13 -55 90
Potes -14 -23 0
Cestos -11 -47 30
""")
mata((("BordoA", -17, 8, .8), ("BordoB", 44, 20, 1.1), ("BordoA", 24, 92, 1.3), ("BordoB", -22, 100, 1.3), ("LunariaA", -86, 100, 1.4), ("PinheiroB", 60, 130, 1.6), ("PinheiroA", -50, 136, 1.6), ("PinheiroB", 4, 150, 1.6), ("BordoB", 92, 84, 1.4), ("ArbustoB", 15, -24, .6), ("SamambaiaB", -14, -8, .9), ("SamambaiaA", 13, 12, .9), ("SinoLumeB", 15, -16, .8), ("CogumeloLume", -13, 16, .8)))
sol((-.55, -.60, .5), 3.2, (1, .84, .8)); sol((.8, -.2, .5), .7, (.66, .72, 1)); ceu("#a6aed8", .9); NEV = ("#bcb9da", .85); camera((1, -74, 13), (0, 24, 17), 26)
