familias("silverbrook_casas", "silverbrook_urbano", "comum_carga", "comum_praca", "comum_caminho"); NEON["padrao"] = COR_LUZ["Silverbrook"]
F = lambda x, y: ru(x, y, .01, 1.2) - .5 + max(0, y - 125) * .12 + max(0, abs(x) - 95) * .12; G = mat("g", "#74865a", cor2="#8f9c68", esc=.05); malha("c1", F, -300, 12, -120, 420, 6, G); malha("c2", F, 40, 304, -120, 420, 6, G); malha("c3", F, 12, 42, 124, 420, 6, G); malha("agua", lambda x, y: -4.6 + ru(x, y, .25, .12), 12, 42, -120, 126, 1.5, mat("agua", "#3f8790", .12, cor2="#2f6f7c", esc=.12)); rua("Silverbrook", (-7.5, 4.5), -88, 120); travessa("Silverbrook", 30, -66, -22)
[por("SilverbrookCanal", 13.5, y, 0, 90) for y in range(-88, 130, 24)]; [por("SilverbrookCanal", 38.5, y, 0, -90) for y in range(-88, 130, 24)]
varios("""
SilverbrookCasaDeLeiloes -33 58 78
SilverbrookLoja -30 6 86
SilverbrookCasaAlta -27 -20 88
SilverbrookCasaAlta 52 -4 -88
SilverbrookTaverna 54 22 -86
SilverbrookCasaPequena 52 46 -88
SilverbrookSobrado 55 72 -84
SilverbrookCasaAlta 52 98 -80
SilverbrookSobrado -14 128 20
SilverbrookCasaLonga -66 34 80
SilverbrookCasaAlta 40 142 -10
SilverbrookPonte 26 34 0
SilverbrookPonte 26 96 0
SilverbrookFonte -7 34 0
SilverbrookBarracaA -14 -30 65
SilverbrookBarracaB -16 -50 80
SilverbrookPoste 8 -30 90
SilverbrookPoste 8 12 90
SilverbrookPoste 8 56 90
SilverbrookBanco 7.5 -8 90
SilverbrookBanco 7.5 -18 90
SilverbrookEstandarte -18 24 0
SilverbrookPulpito -20 44 70
Cestos -9 -25 0
CaixotesPilha 7 -42 15
BarrisPilha 7.5 0 20
Potes -17 -3 40
VasoArvore -16.5 12 0
VasoArvore -16.5 -10 0
Sacos 6.5 -50 0
CarrinhoMao -4 4 50
""")
por("SilverbrookBarco", 25, -18, -5.6, 90); por("SilverbrookBarco", 27, 66, -5.6, -84)
mata((("BetulaB", -58, 2, 1), ("BetulaA", 78, 10, 1), ("CarvalhoA", 84, 60, 1.1), ("BetulaA", -58, 84, 1.2), ("PinheiroB", -40, 170, 1.3), ("PinheiroA", 84, 150, 1.3), ("CarvalhoB", -90, 110, 1.2)))
sol((-.62, -.55, .6), 4.0, (1, .92, .8)); sol((.8, -.2, .5), .5, (.7, .82, 1)); ceu("#a9c6e0", .98); camera((11, -74, 17), (10, 20, 15), 26)
