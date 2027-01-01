--[[ Cidades do Gladiator Legacy: rode na barra de comandos do Studio DEPOIS de importar os .glb (um ou varios, em qualquer ordem).
Guarda em ServerStorage.Cidades.<Cidade>: a pasta Pecas (um Model por peca, pivo no chao, frente para -Z) e a pasta Casas (construcoes ja montadas).
Nao coloca nada no mapa e nao apaga o que foi importado. Pode rodar de novo: so troca as copias guardadas.
Se ServerStorage.EfeitosCidades existir (efeitos/EfeitosCidades.rbxm), chamine, forja e fonte ja saem com o efeito. ]]
local PECAS = {
	ArcoFlorido = { f = "ComumPraca", c = "Comum", t = {10.014,13.519,4.433}, o = {-0.037,-5.607,0.123}, m = {52.356,6.759,-0.237}, k = "precisa" },
	Barril = { f = "ComumCarga", c = "Comum", t = {3.071,4.22,2.921}, o = {0,-2.11,0}, m = {-96.982,2.363,-0.018}, k = "casco" },
	BarrilAberto = { f = "ComumCarga", c = "Comum", t = {3.192,5.226,3.036}, o = {0,-2.613,0}, m = {-67.982,2.866,-0.018}, k = "casco" },
	BarrilTorneira = { f = "ComumCarga", c = "Comum", t = {3.6,3.76,5.46}, o = {0,-1.88,-0.63}, m = {-87.982,2.134,0.612}, k = "casco" },
	BarrisPilha = { f = "ComumCarga", c = "Comum", t = {6.326,7.14,5.96}, o = {0.073,-3.57,-0.732}, m = {-77.055,3.824,0.715}, k = "casco" },
	Bigorna = { f = "ComumPraca", c = "Comum", t = {3.974,4.94,3.297}, o = {0.313,-2.47,-0.051}, m = {78.006,3.622,-0.062}, k = "casco" },
	Braseiro = { f = "ComumPraca", c = "Comum", t = {3.703,4.832,3.647}, o = {0,-2.344,-0.057}, m = {40.319,3.496,-0.057}, k = "poste", luz = {0,5.887,0.043}, ef = {"FogoVivo", {0,5.887,0.043}} },
	BraseiroLuz = { f = "ComumPraca", c = "Comum", t = {2.836,3.221,2.793}, o = {0,-5.887,-0.043}, m = {40.319,7.039,-0.07}, k = "nenhuma", neon = "#ffb65a" },
	Caixote = { f = "ComumCarga", c = "Comum", t = {3.249,3.033,3.25}, o = {0,-1.5,0}, m = {-59.982,1.753,-0.018}, k = "caixa" },
	CaixoteFruta = { f = "ComumCarga", c = "Comum", t = {4.419,1.723,3.016}, o = {0,-0.861,-0.001}, m = {-39.983,1.115,-0.017}, k = "caixa" },
	CaixotesPilha = { f = "ComumCarga", c = "Comum", t = {7.1,5.792,6.167}, o = {-0.129,-2.879,-0.899}, m = {-49.853,3.133,0.881}, k = "casco" },
	Canteiro = { f = "ComumPraca", c = "Comum", t = {7.938,3.49,3.809}, o = {0.012,-1.722,0.038}, m = {19.307,2.874,-0.151}, k = "caixa" },
	CarrinhoMao = { f = "ComumCarga", c = "Comum", t = {8.561,4.928,3.8}, o = {-0.429,-2.412,0}, m = {58.446,2.665,-0.018}, k = "casco" },
	CarrocaAberta = { f = "ComumCarga", c = "Comum", t = {16.719,6.288,7.32}, o = {-2.959,-3.104,0}, m = {19.977,3.357,-0.018}, k = "casco" },
	CarrocaCoberta = { f = "ComumCarga", c = "Comum", t = {17.965,9.524,7.542}, o = {-2.938,-4.717,0}, m = {42.955,4.971,-0.018}, k = "casco" },
	CarrocaCobertaLuz = { f = "ComumCarga", c = "Comum", t = {0.901,0.936,1.04}, o = {-6.2,-5.948,-2.4}, m = {46.218,6.201,2.382}, k = "nenhuma", neon = "#ffb65a" },
	Cestos = { f = "ComumCarga", c = "Comum", t = {5.644,2.6,4.855}, o = {0.014,-1.3,-0.508}, m = {80.004,1.553,0.49}, k = "casco" },
	Cocho = { f = "ComumPraca", c = "Comum", t = {8.48,2.9,3.8}, o = {0,-1.45,0}, m = {5.319,2.602,-0.113}, k = "caixa" },
	EldoriaAltar = { f = "EldoriaUrbano", c = "Eldoria", t = {13.304,8.804,13.304}, o = {0,-4.402,0}, m = {123.82,9.202,0}, k = "casco", luz = {0,4.59,0}, ef = {"PoArcano", {0,4.59,0}} },
	EldoriaAltarLuz = { f = "EldoriaUrbano", c = "Eldoria", t = {11.96,8.42,11.96}, o = {0,-4.59,0}, m = {123.82,9.39,0}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaAndarA = { f = "EldoriaCasas", c = "Eldoria", t = {15.996,10,15.996}, o = {0,-5,0}, m = {-51.522,10.72,-1.317}, k = "caixa" },
	EldoriaAndarALuz = { f = "EldoriaCasas", c = "Eldoria", t = {14.96,1.665,13.488}, o = {0,-4.971,0.034}, m = {-51.522,10.691,-1.351}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaAndarB = { f = "EldoriaCasas", c = "Eldoria", t = {28.206,10.017,20.446}, o = {0,-5.009,0}, m = {-24.522,10.729,-1.317}, k = "caixa" },
	EldoriaAndarBLuz = { f = "EldoriaCasas", c = "Eldoria", t = {1.65,1.65,0.396}, o = {0,-4.7,-8.014}, m = {-24.522,10.42,6.697}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaArcobotante = { f = "EldoriaCasas", c = "Eldoria", t = {12.6,21.294,2.6}, o = {-0.2,-10.647,0}, m = {88.678,16.367,-1.317}, k = "precisa" },
	EldoriaArcobotanteLuz = { f = "EldoriaCasas", c = "Eldoria", t = {0.949,2.6,0.85}, o = {-3.85,-9.8,-0.988}, m = {92.329,15.52,-0.328}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaBanco = { f = "EldoriaUrbano", c = "Eldoria", t = {7.739,1.96,2.692}, o = {0,-0.98,0.426}, m = {9.82,5.78,-0.426}, k = "casco" },
	EldoriaBarraca = { f = "EldoriaUrbano", c = "Eldoria", t = {11.743,15.449,11.743}, o = {0,-7.704,0}, m = {79.82,12.504,0}, k = "precisa" },
	EldoriaBarracaLuz = { f = "EldoriaUrbano", c = "Eldoria", t = {1.016,16.2,5.726}, o = {-0.039,-9.1,-2.442}, m = {79.859,13.9,2.442}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaCaminhoCurva = { f = "ComumCaminho", c = "Eldoria", t = {14.295,1.204,14.247}, o = {1.086,0.238,-1.123}, m = {95.407,0.602,1.125}, k = "precisa" },
	EldoriaCaminhoLargo = { f = "ComumCaminho", c = "Eldoria", t = {20.101,1.28,20.065}, o = {-0.013,0.2,0.044}, m = {118.506,0.64,-0.042}, k = "casco" },
	EldoriaCaminhoLargoLuz = { f = "ComumCaminho", c = "Eldoria", t = {0.88,0.2,2.14}, o = {-0.56,-0.38,0.03}, m = {119.053,1.22,-0.029}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaCaminhoReto = { f = "ComumCaminho", c = "Eldoria", t = {12.018,1.209,16.006}, o = {0.002,0.235,0.003}, m = {75.49,0.605,-0.002}, k = "caixa" },
	EldoriaCerca = { f = "EldoriaUrbano", c = "Eldoria", t = {9.455,4.5,1.68}, o = {0,-2.25,0}, m = {-3.18,7.05,0}, k = "caixa" },
	EldoriaCercaLuz = { f = "EldoriaUrbano", c = "Eldoria", t = {8.613,1.4,0.554}, o = {0.025,-5.26,-0.009}, m = {-3.206,10.06,0.009}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaEstandarte = { f = "EldoriaUrbano", c = "Eldoria", t = {6.561,18.659,3.6}, o = {0,-9.33,0}, m = {92.82,14.13,0}, k = "poste" },
	EldoriaEstandarteLuz = { f = "EldoriaUrbano", c = "Eldoria", t = {1.056,8.88,1.368}, o = {-0.023,-16.66,-0.263}, m = {92.843,21.46,0.263}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaFonte = { f = "EldoriaUrbano", c = "Eldoria", t = {17,15.266,17}, o = {0,-7.633,0}, m = {26.82,12.433,0}, k = "casco", luz = {0,8.694,0}, ef = {"PoArcano", {0,8.694,0}} },
	EldoriaFonteLuz = { f = "EldoriaUrbano", c = "Eldoria", t = {12.08,15.011,12.08}, o = {0,-8.694,0}, m = {26.82,13.494,0}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaMuralha = { f = "EldoriaUrbano", c = "Eldoria", t = {24.582,22.084,6.307}, o = {0,-11.042,-0.037}, m = {-118.18,15.842,0.037}, k = "caixa" },
	EldoriaMuralhaLuz = { f = "EldoriaUrbano", c = "Eldoria", t = {16.336,2.492,0.14}, o = {0.029,-6.958,-2.33}, m = {-118.21,11.758,2.33}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaMuralhaTorre = { f = "EldoriaUrbano", c = "Eldoria", t = {14.489,37.373,14.489}, o = {0,-18.686,0}, m = {-88.18,23.486,0}, k = "casco", luz = {0,23.054,0} },
	EldoriaMuralhaTorreLuz = { f = "EldoriaUrbano", c = "Eldoria", t = {12.24,29.493,12.24}, o = {0,-23.054,0}, m = {-88.18,27.854,0}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaObelisco = { f = "EldoriaUrbano", c = "Eldoria", t = {5.374,18.8,5.374}, o = {0,-9.4,0}, m = {106.82,14.2,0}, k = "casco", luz = {0,8.669,0}, ef = {"PoArcano", {0,8.669,0}} },
	EldoriaObeliscoLuz = { f = "EldoriaUrbano", c = "Eldoria", t = {3.28,10.462,3.28}, o = {0,-8.669,0}, m = {106.82,13.469,0}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaPinaculo = { f = "EldoriaCasas", c = "Eldoria", t = {4.243,16.335,4.243}, o = {0,-8.167,0}, m = {75.478,13.887,-1.317}, k = "nenhuma" },
	EldoriaPinaculoLuz = { f = "EldoriaCasas", c = "Eldoria", t = {1.496,3.78,1.414}, o = {0.062,-15.76,0.022}, m = {75.416,21.48,-1.339}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaPlaca = { f = "EldoriaCasas", c = "Eldoria", t = {0.4,6.401,5.188}, o = {0,2.52,-2.289}, m = {116.478,3.2,0.973}, k = "nenhuma" },
	EldoriaPlacaLuz = { f = "EldoriaCasas", c = "Eldoria", t = {0.9,2.3,0.942}, o = {0.016,3.31,-1.836}, m = {116.463,2.41,0.519}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaPonte = { f = "EldoriaUrbano", c = "Eldoria", t = {28.049,12.85,10.849}, o = {0,-1.625,0}, m = {55.82,6.425,0}, k = "precisa" },
	EldoriaPonteLuz = { f = "EldoriaUrbano", c = "Eldoria", t = {27.199,3,9.918}, o = {-0.023,-10.1,-0.001}, m = {55.843,14.9,0.001}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaPortao = { f = "EldoriaUrbano", c = "Eldoria", t = {33.93,46.2,11.516}, o = {0.022,-23.1,-0.005}, m = {-52.202,27.9,0.005}, k = "precisa", luz = {0.045,31.2,1.464} },
	EldoriaPortaoFolha = { f = "EldoriaUrbano", c = "Eldoria", t = {5.2,17.2,0.8}, o = {-2.6,-8.6,0}, m = {-25.58,13.4,0}, k = "caixa" },
	EldoriaPortaoFolhaLuz = { f = "EldoriaUrbano", c = "Eldoria", t = {4.366,7.077,0.84}, o = {-2.406,-6.339,0}, m = {-25.775,11.139,0}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaPortaoLuz = { f = "EldoriaUrbano", c = "Eldoria", t = {27.436,37.6,4.352}, o = {-0.045,-31.2,-1.464}, m = {-52.135,36,1.464}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaPoste = { f = "EldoriaUrbano", c = "Eldoria", t = {3.559,17.124,2.88}, o = {0.216,-8.562,0}, m = {-15.396,13.362,0}, k = "poste", luz = {0.2,14.8,0.023}, ef = {"PoArcano", {0.2,14.8,0.023}} },
	EldoriaPosteLuz = { f = "EldoriaUrbano", c = "Eldoria", t = {1.231,3.2,1.147}, o = {-0.2,-14.8,-0.023}, m = {-14.98,19.6,0.023}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaSacada = { f = "EldoriaCasas", c = "Eldoria", t = {11.055,7.35,8.809}, o = {0.013,0.925,0}, m = {104.466,4.795,-1.317}, k = "precisa" },
	EldoriaSacadaLuz = { f = "EldoriaCasas", c = "Eldoria", t = {10.619,1.33,0.647}, o = {-0.001,-0.115,-1.343}, m = {104.479,5.835,0.027}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaTelhadoA = { f = "EldoriaCasas", c = "Eldoria", t = {19.701,27.078,19.537}, o = {-0.017,-12.496,0.003}, m = {1.496,18.216,-1.319}, k = "casco" },
	EldoriaTelhadoALuz = { f = "EldoriaCasas", c = "Eldoria", t = {1.617,4.2,1.461}, o = {-2.956,-25.4,0.478}, m = {4.434,31.12,-1.794}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaTelhadoB = { f = "EldoriaCasas", c = "Eldoria", t = {28.39,18.178,20.647}, o = {0,-7.796,0}, m = {29.478,13.516,-1.317}, k = "casco" },
	EldoriaTelhadoBLuz = { f = "EldoriaCasas", c = "Eldoria", t = {15.056,3.57,1.377}, o = {0.065,-16.34,0}, m = {29.414,22.06,-1.317}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaTerreoA = { f = "EldoriaCasas", c = "Eldoria", t = {20.782,12.04,20.622}, o = {0,-5.98,-0.752}, m = {-106.522,11.7,-0.564}, k = "caixa" },
	EldoriaTerreoALuz = { f = "EldoriaCasas", c = "Eldoria", t = {10.752,2.26,0.913}, o = {0.013,-7.07,-8}, m = {-106.535,12.79,6.683}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaTerreoB = { f = "EldoriaCasas", c = "Eldoria", t = {28.206,12.06,21.231}, o = {0,-5.99,-0.393}, m = {-78.522,11.71,-0.924}, k = "caixa" },
	EldoriaTerreoBLuz = { f = "EldoriaCasas", c = "Eldoria", t = {9.326,2.46,1.8}, o = {0.015,-7.17,-8.88}, m = {-78.537,12.89,7.563}, k = "nenhuma", neon = "#7fe6e0" },
	EldoriaTorre = { f = "EldoriaCasas", c = "Eldoria", t = {16.961,73.975,21.319}, o = {0.007,-36.947,-2.297}, m = {55.471,42.667,0.98}, k = "casco", ef = {"PoArcano", {0.295,41.225,0.953}} },
	EldoriaTorreLuz = { f = "EldoriaCasas", c = "Eldoria", t = {11.746,68.65,13.653}, o = {-0.295,-41.225,-0.953}, m = {55.773,46.945,-0.363}, k = "nenhuma", neon = "#7fe6e0" },
	Escada = { f = "ComumCarga", c = "Comum", t = {3,12.109,3.369}, o = {0,-6.016,1.5}, m = {97.018,6.269,-1.518}, k = "casco" },
	EstatuaHeroi = { f = "ComumPraca", c = "Comum", t = {6.223,14.516,6.381}, o = {0,-6.957,-0.079}, m = {93.319,8.109,-0.034}, k = "casco", luz = {2.8,14.85,1.346} },
	EstatuaHeroiLuz = { f = "ComumPraca", c = "Comum", t = {1.014,1.5,0.989}, o = {-2.8,-14.85,-1.346}, m = {96.119,16.002,1.232}, k = "nenhuma", neon = "#ffb65a" },
	FenoFardo = { f = "ComumCarga", c = "Comum", t = {4.959,2.92,3.334}, o = {0,-1.46,-0.004}, m = {-20.983,1.713,-0.014}, k = "caixa" },
	FenoMonte = { f = "ComumCarga", c = "Comum", t = {8.92,7.474,9.246}, o = {-0.366,-3.691,-0.018}, m = {-9.616,3.944,0}, k = "casco" },
	IronholdAndarA = { f = "IronholdCasas", c = "Ironhold", t = {17.48,10.043,17.48}, o = {0,-5.003,0}, m = {-34.85,9.203,-3.611}, k = "caixa" },
	IronholdAndarB = { f = "IronholdCasas", c = "Ironhold", t = {25.48,10.056,17.48}, o = {0,-4.989,0}, m = {-9.85,9.189,-3.611}, k = "caixa" },
	IronholdBanco = { f = "IronholdUrbano", c = "Ironhold", t = {6.6,2.14,2.2}, o = {0,-1.07,0}, m = {-3.13,5.87,-0.163}, k = "casco" },
	IronholdBarraca = { f = "IronholdUrbano", c = "Ironhold", t = {10.8,11.257,8.61}, o = {0,-5.629,-0.565}, m = {68.87,10.429,0.402}, k = "precisa" },
	IronholdBarracaLuz = { f = "IronholdUrbano", c = "Ironhold", t = {1.156,1.068,1.156}, o = {3.4,-7.732,-3.8}, m = {65.47,12.532,3.637}, k = "nenhuma", neon = "#ff8f3c" },
	IronholdCadinho = { f = "IronholdUrbano", c = "Ironhold", t = {15.891,16.667,15.891}, o = {0,-8.334,0}, m = {13.87,13.134,-0.163}, k = "casco", luz = {0,7.697,0}, ef = {"FagulhasDeForja", {0,7.697,0}} },
	IronholdCadinhoLuz = { f = "IronholdUrbano", c = "Ironhold", t = {9.904,11.345,9.904}, o = {0,-7.697,0}, m = {13.87,12.497,-0.163}, k = "nenhuma", neon = "#ff8f3c" },
	IronholdCaminhoCurva = { f = "ComumCaminho", c = "Ironhold", t = {14.327,1.289,14.351}, o = {1.138,0.196,-1.071}, m = {-102.645,0.644,1.072}, k = "precisa" },
	IronholdCaminhoLargo = { f = "ComumCaminho", c = "Ironhold", t = {20.151,1.36,20.152}, o = {0.003,0.16,0}, m = {-79.51,0.68,0.001}, k = "casco" },
	IronholdCaminhoReto = { f = "ComumCaminho", c = "Ironhold", t = {12.024,1.29,16.062}, o = {-0.001,0.195,0.002}, m = {-122.507,0.645,-0.001}, k = "caixa" },
	IronholdCerca = { f = "IronholdUrbano", c = "Ironhold", t = {9.68,5.6,1.68}, o = {0,-2.8,0}, m = {-15.13,7.6,-0.163}, k = "caixa" },
	IronholdChamine = { f = "IronholdCasas", c = "Ironhold", t = {5.494,23.43,5.468}, o = {0.008,-7.685,-0.008}, m = {64.142,11.885,-3.603}, k = "casco", ef = {"FumacaDeForja", {-0.008,19.2,0.008}} },
	IronholdChamineLuz = { f = "IronholdCasas", c = "Ironhold", t = {2.687,0.4,2.687}, o = {0,-16.1,0}, m = {64.15,20.3,-3.611}, k = "nenhuma", neon = "#ff8f3c" },
	IronholdEstandarte = { f = "IronholdUrbano", c = "Ironhold", t = {8.2,22,3.2}, o = {0,-11,0}, m = {80.87,15.8,-0.163}, k = "poste" },
	IronholdFornalha = { f = "IronholdCasas", c = "Ironhold", t = {20.88,25.899,24.688}, o = {0,-12.851,-3.856}, m = {82.15,17.051,0.245}, k = "precisa", luz = {0,13.17,5.9}, ef = {"FagulhasDeForja", {0,13.17,5.9}} },
	IronholdFornalhaLuz = { f = "IronholdCasas", c = "Ironhold", t = {6.657,24.66,18.8}, o = {0,-13.17,-5.9}, m = {82.15,17.37,2.289}, k = "nenhuma", neon = "#ff8f3c" },
	IronholdGuindaste = { f = "IronholdUrbano", c = "Ironhold", t = {15.3,20,5.2}, o = {-5.05,-10,0}, m = {129.92,14.8,-0.163}, k = "precisa" },
	IronholdLingotes = { f = "IronholdUrbano", c = "Ironhold", t = {6.8,3.12,4.4}, o = {0,-1.56,0}, m = {108.87,6.36,-0.163}, k = "casco" },
	IronholdMuralha = { f = "IronholdUrbano", c = "Ironhold", t = {24.88,19.42,8}, o = {0,-9.69,0}, m = {-125.13,14.49,-0.163}, k = "caixa" },
	IronholdMuralhaTorre = { f = "IronholdUrbano", c = "Ironhold", t = {15.8,28.04,15.8}, o = {0,-14.02,0}, m = {-97.13,18.82,-0.163}, k = "casco", luz = {-0.294,27.6,0.027} },
	IronholdMuralhaTorreLuz = { f = "IronholdUrbano", c = "Ironhold", t = {3.89,1.6,3.968}, o = {0.294,-27.6,-0.027}, m = {-97.424,32.4,-0.136}, k = "nenhuma", neon = "#ff8f3c" },
	IronholdOficina = { f = "IronholdCasas", c = "Ironhold", t = {25.8,12.87,18.056}, o = {0,-6.393,-0.128}, m = {-61.85,10.593,-3.483}, k = "precisa", luz = {0.214,7.12,1.853}, ef = {"FagulhasDeForja", {0.214,7.12,1.853}} },
	IronholdOficinaLuz = { f = "IronholdCasas", c = "Ironhold", t = {16.292,4.32,10.414}, o = {-0.214,-7.12,-1.853}, m = {-61.636,11.32,-1.758}, k = "nenhuma", neon = "#ff8f3c" },
	IronholdPlaca = { f = "IronholdCasas", c = "Ironhold", t = {1.748,4.44,4.69}, o = {0,1.98,-2.055}, m = {102.15,2.22,-1.556}, k = "nenhuma" },
	IronholdPonte = { f = "IronholdUrbano", c = "Ironhold", t = {28,13.88,12.08}, o = {0,-2.14,0}, m = {42.87,6.94,-0.163}, k = "precisa" },
	IronholdPonteLuz = { f = "IronholdUrbano", c = "Ironhold", t = {25.692,1.193,10.892}, o = {0,-6.983,0}, m = {42.87,11.783,-0.163}, k = "nenhuma", neon = "#ff8f3c" },
	IronholdPortao = { f = "IronholdUrbano", c = "Ironhold", t = {37.527,40.6,15.024}, o = {0,-20.3,-0.76}, m = {-63.13,25.1,0.597}, k = "precisa", luz = {-0.139,11.675,6.613} },
	IronholdPortaoGrade = { f = "IronholdUrbano", c = "Ironhold", t = {10.2,13.6,1.2}, o = {0,-6.3,0}, m = {-39.13,11.1,-0.163}, k = "caixa" },
	IronholdPortaoLuz = { f = "IronholdUrbano", c = "Ironhold", t = {15.848,0.76,1.885}, o = {0.139,-11.675,-6.613}, m = {-63.269,16.475,6.449}, k = "nenhuma", neon = "#ff8f3c" },
	IronholdPoste = { f = "IronholdUrbano", c = "Ironhold", t = {7.172,14.99,2.48}, o = {0,-7.495,0}, m = {-27.13,12.295,-0.163}, k = "poste", luz = {0,10.708,0} },
	IronholdPosteLuz = { f = "IronholdUrbano", c = "Ironhold", t = {6.56,1.256,1.36}, o = {0,-10.708,0}, m = {-27.13,15.508,-0.163}, k = "nenhuma", neon = "#ff8f3c" },
	IronholdTelhadoA = { f = "IronholdCasas", c = "Ironhold", t = {17.97,14.869,17.956}, o = {0,-5.566,0}, m = {16.15,9.766,-3.611}, k = "casco" },
	IronholdTelhadoALuz = { f = "IronholdCasas", c = "Ironhold", t = {4.115,1,4.115}, o = {0,-8.54,0}, m = {16.15,12.74,-3.611}, k = "nenhuma", neon = "#ff8f3c" },
	IronholdTelhadoB = { f = "IronholdCasas", c = "Ironhold", t = {25.97,12.769,17.956}, o = {0,-4.516,0}, m = {44.15,8.716,-3.611}, k = "casco" },
	IronholdTelheiro = { f = "IronholdCasas", c = "Ironhold", t = {17.2,11.456,8.479}, o = {0,-5.728,-4.072}, m = {118.15,9.928,0.462}, k = "precisa" },
	IronholdTelheiroLuz = { f = "IronholdCasas", c = "Ironhold", t = {1.12,1,1.12}, o = {0,-6.58,-7.5}, m = {118.15,10.78,3.889}, k = "nenhuma", neon = "#ff8f3c" },
	IronholdTerreoA = { f = "IronholdCasas", c = "Ironhold", t = {17.8,12.047,19.848}, o = {0,-5.981,-1.024}, m = {-117.85,10.181,-2.587}, k = "caixa" },
	IronholdTerreoALuz = { f = "IronholdCasas", c = "Ironhold", t = {1.12,1,1.12}, o = {-1.1,-7.98,-8.7}, m = {-116.75,12.18,5.089}, k = "nenhuma", neon = "#ff8f3c" },
	IronholdTerreoB = { f = "IronholdCasas", c = "Ironhold", t = {25.8,12.096,19.783}, o = {0,-5.998,-0.991}, m = {-89.85,10.198,-2.62}, k = "caixa" },
	IronholdTerreoBLuz = { f = "IronholdCasas", c = "Ironhold", t = {9.72,1,1.12}, o = {0,-7.78,-8.7}, m = {-89.85,11.98,5.089}, k = "nenhuma", neon = "#ff8f3c" },
	IronholdVagonete = { f = "IronholdUrbano", c = "Ironhold", t = {12.8,6.482,5.244}, o = {0,-3.241,0}, m = {94.87,8.041,-0.163}, k = "casco" },
	Lenha = { f = "ComumCarga", c = "Comum", t = {7.856,4.41,4.776}, o = {0,-2.2,-0.038}, m = {1.018,2.453,0.02}, k = "caixa" },
	MesaRedonda = { f = "ComumPraca", c = "Comum", t = {9.417,4.471,8.661}, o = {-0.243,-2.205,-0.766}, m = {-37.437,3.356,0.653}, k = "casco" },
	MesaTaverna = { f = "ComumPraca", c = "Comum", t = {8.805,4.06,8.4}, o = {0,-2.03,0}, m = {-54.681,3.182,-0.113}, k = "caixa" },
	MesaTavernaLuz = { f = "ComumPraca", c = "Comum", t = {0.234,0.683,0.224}, o = {0.619,-4.393,-0.014}, m = {-55.3,5.545,-0.1}, k = "nenhuma", neon = "#ffb65a" },
	PlacaDirecao = { f = "ComumPraca", c = "Comum", t = {7.57,11.41,3.167}, o = {-0.386,-5.695,0.083}, m = {-8.294,6.847,-0.197}, k = "poste" },
	PocoAberto = { f = "ComumPraca", c = "Comum", t = {11.086,10.579,10.973}, o = {0,-5.111,-0.113}, m = {-73.681,6.262,0}, k = "casco" },
	PocoTelhado = { f = "ComumPraca", c = "Comum", t = {9.891,14.302,10.4}, o = {0,-7.151,0}, m = {-91.681,8.303,-0.113}, k = "casco" },
	Potes = { f = "ComumCarga", c = "Comum", t = {7.861,4.441,4.493}, o = {-0.499,-2.179,-0.321}, m = {70.516,2.433,0.303}, k = "casco" },
	QuadroAvisos = { f = "ComumPraca", c = "Comum", t = {9.859,11.009,4.758}, o = {0,-5.505,0}, m = {-22.681,6.657,-0.113}, k = "caixa" },
	RavenwoodAmuletos = { f = "RavenwoodCasas", c = "Ravenwood", t = {14.8,4.099,1.141}, o = {0,1.464,-0.03}, m = {123.458,4.136,-0.668}, k = "nenhuma" },
	RavenwoodAndarA = { f = "RavenwoodCasas", c = "Ravenwood", t = {21.423,12.063,21.432}, o = {0,-4.007,0}, m = {-66.542,9.607,-0.698}, k = "caixa" },
	RavenwoodAndarB = { f = "RavenwoodCasas", c = "Ravenwood", t = {29.423,12.064,21.432}, o = {0,-4.007,0}, m = {-38.542,9.607,-0.698}, k = "caixa" },
	RavenwoodBanco = { f = "RavenwoodUrbano", c = "Ravenwood", t = {7.6,2.44,2.48}, o = {0,-1.22,0}, m = {1.627,4.42,0}, k = "casco" },
	RavenwoodBarraca = { f = "RavenwoodUrbano", c = "Ravenwood", t = {14.118,14.588,11.339}, o = {0,-7.294,0}, m = {83.627,10.494,0}, k = "precisa" },
	RavenwoodBarracaLuz = { f = "RavenwoodUrbano", c = "Ravenwood", t = {1.656,1.602,1.656}, o = {4.4,-7.605,-3.8}, m = {79.227,10.805,3.8}, k = "nenhuma", neon = "#c9a8ff" },
	RavenwoodCaminhoCurva = { f = "ComumCaminho", c = "Ravenwood", t = {14.601,1.306,14.49}, o = {1.301,0.187,-1.245}, m = {161.192,0.653,1.246}, k = "precisa" },
	RavenwoodCaminhoLargo = { f = "ComumCaminho", c = "Ravenwood", t = {20.108,1.38,20.126}, o = {0.024,0.15,0.015}, m = {184.469,0.69,-0.014}, k = "casco" },
	RavenwoodCaminhoReto = { f = "ComumCaminho", c = "Ravenwood", t = {12,1.308,16.035}, o = {0,0.186,-0.017}, m = {141.493,0.654,0.019}, k = "caixa" },
	RavenwoodCerca = { f = "RavenwoodUrbano", c = "Ravenwood", t = {8.905,5.7,1.053}, o = {0,-2.65,-0.074}, m = {-10.373,5.85,0.074}, k = "caixa" },
	RavenwoodEstandarte = { f = "RavenwoodUrbano", c = "Ravenwood", t = {5.56,21,2.851}, o = {-1.318,-10.5,-0.074}, m = {98.945,13.7,0.074}, k = "poste" },
	RavenwoodFonte = { f = "RavenwoodUrbano", c = "Ravenwood", t = {17.43,11.816,17.348}, o = {0.011,-5.708,-0.047}, m = {31.616,8.908,0.047}, k = "casco", ef = {"LuzDeEspirito", {0.4,5.292,-1.352}} },
	RavenwoodFonteLuz = { f = "RavenwoodUrbano", c = "Ravenwood", t = {8.039,8.184,8.505}, o = {-0.4,-5.292,1.352}, m = {32.027,8.492,-1.352}, k = "nenhuma", neon = "#c9a8ff" },
	RavenwoodGuardiao = { f = "RavenwoodUrbano", c = "Ravenwood", t = {5.142,10.947,6.713}, o = {0,-5.474,0.715}, m = {111.627,8.674,-0.715}, k = "casco" },
	RavenwoodGuardiaoLuz = { f = "RavenwoodUrbano", c = "Ravenwood", t = {1.504,0.338,0.201}, o = {0,-9,-1.68}, m = {111.627,12.2,1.68}, k = "nenhuma", neon = "#c9a8ff" },
	RavenwoodLanternaPedra = { f = "RavenwoodUrbano", c = "Ravenwood", t = {4.157,10.3,4.8}, o = {0,-5.15,0}, m = {13.627,8.35,0}, k = "poste", luz = {0,6.1,0}, ef = {"LuzDeEspirito", {0,6.1,0}} },
	RavenwoodLanternaPedraLuz = { f = "RavenwoodUrbano", c = "Ravenwood", t = {1.455,2.2,1.68}, o = {0,-6.1,0}, m = {13.627,9.3,0}, k = "nenhuma", neon = "#c9a8ff" },
	RavenwoodMuralha = { f = "RavenwoodUrbano", c = "Ravenwood", t = {24.129,16.06,7.932}, o = {-0.015,-7.95,0}, m = {-124.358,11.15,0}, k = "caixa" },
	RavenwoodMuralhaTorre = { f = "RavenwoodUrbano", c = "Ravenwood", t = {18.37,38,18.38}, o = {0,-19,0}, m = {-96.373,22.2,0}, k = "casco", luz = {0,15.85,6.6} },
	RavenwoodMuralhaTorreLuz = { f = "RavenwoodUrbano", c = "Ravenwood", t = {13.44,1.78,1.84}, o = {0,-15.85,-6.6}, m = {-96.373,19.05,6.6}, k = "nenhuma", neon = "#c9a8ff" },
	RavenwoodPagode = { f = "RavenwoodCasas", c = "Ravenwood", t = {22.106,46.162,24.666}, o = {0,-23.017,-1.273}, m = {59.458,28.617,0.575}, k = "casco" },
	RavenwoodPagodeLuz = { f = "RavenwoodCasas", c = "Ravenwood", t = {13.44,38.04,10.389}, o = {0,-29.58,-4.726}, m = {59.458,35.18,4.028}, k = "nenhuma", neon = "#c9a8ff" },
	RavenwoodPlaca = { f = "RavenwoodCasas", c = "Ravenwood", t = {0.88,6.622,5.034}, o = {0,2.289,-2.168}, m = {109.458,3.311,1.471}, k = "nenhuma" },
	RavenwoodPonte = { f = "RavenwoodUrbano", c = "Ravenwood", t = {27.68,12.746,10.696}, o = {0,-3.173,0}, m = {59.627,6.373,0}, k = "precisa" },
	RavenwoodPonteLuz = { f = "RavenwoodUrbano", c = "Ravenwood", t = {23.964,1.513,10.764}, o = {0,-7.682,0}, m = {59.627,10.882,0}, k = "nenhuma", neon = "#c9a8ff" },
	RavenwoodPortao = { f = "RavenwoodUrbano", c = "Ravenwood", t = {27.175,29.659,12.4}, o = {0,-14.77,0}, m = {-60.373,17.97,0}, k = "precisa", luz = {0,13.108,1.9} },
	RavenwoodPortaoFolha = { f = "RavenwoodUrbano", c = "Ravenwood", t = {5.52,13.6,1.473}, o = {-2.76,-7,-0.077}, m = {-33.613,10.2,0.077}, k = "caixa" },
	RavenwoodPortaoLuz = { f = "RavenwoodUrbano", c = "Ravenwood", t = {10.884,2.403,2.484}, o = {0,-13.108,-1.9}, m = {-60.373,16.308,1.9}, k = "nenhuma", neon = "#c9a8ff" },
	RavenwoodPortico = { f = "RavenwoodCasas", c = "Ravenwood", t = {16.006,16.153,12.904}, o = {0,-8.036,-4.858}, m = {86.458,13.636,4.16}, k = "precisa" },
	RavenwoodPorticoLuz = { f = "RavenwoodCasas", c = "Ravenwood", t = {12.24,1.78,1.84}, o = {0,-8.25,-7.2}, m = {86.458,13.85,6.502}, k = "nenhuma", neon = "#c9a8ff" },
	RavenwoodPoste = { f = "RavenwoodUrbano", c = "Ravenwood", t = {6.336,15.356,2.661}, o = {-1.12,-7.678,-0.069}, m = {-23.253,10.878,0.069}, k = "poste", luz = {3.1,12.708,0}, ef = {"LuzDeEspirito", {3.1,12.708,0}} },
	RavenwoodPosteLuz = { f = "RavenwoodUrbano", c = "Ravenwood", t = {2.484,2.403,2.484}, o = {-3.1,-12.708,0}, m = {-21.273,15.908,0}, k = "nenhuma", neon = "#c9a8ff" },
	RavenwoodRespiro = { f = "RavenwoodCasas", c = "Ravenwood", t = {7.395,9.1,7.395}, o = {0,-2.15,0}, m = {100.458,7.75,-0.698}, k = "casco", ef = {"FumacaLilas", {0,6.5,0}} },
	RavenwoodSantuario = { f = "RavenwoodUrbano", c = "Ravenwood", t = {13.589,20,13.605}, o = {0,-10,0}, m = {129.627,13.2,0}, k = "precisa", luz = {0.206,4.535,2.207}, ef = {"LuzDeEspirito", {0.206,4.535,2.207}} },
	RavenwoodSantuarioLuz = { f = "RavenwoodUrbano", c = "Ravenwood", t = {5.847,6.21,6.896}, o = {-0.206,-4.535,-2.207}, m = {129.834,7.735,2.207}, k = "nenhuma", neon = "#c9a8ff" },
	RavenwoodTelhadoA = { f = "RavenwoodCasas", c = "Ravenwood", t = {24.302,15.087,24.421}, o = {0,-5.857,0}, m = {-8.542,11.457,-0.698}, k = "casco" },
	RavenwoodTelhadoB = { f = "RavenwoodCasas", c = "Ravenwood", t = {32.286,15.087,24.414}, o = {0,-5.857,0}, m = {23.458,11.457,-0.698}, k = "casco" },
	RavenwoodTerreoA = { f = "RavenwoodCasas", c = "Ravenwood", t = {16.616,12.084,19.898}, o = {0.007,-5.988,-1.649}, m = {-122.549,11.588,0.951}, k = "caixa" },
	RavenwoodTerreoALuz = { f = "RavenwoodCasas", c = "Ravenwood", t = {1.84,1.78,1.84}, o = {-6,-9.45,-7.8}, m = {-116.542,15.05,7.102}, k = "nenhuma", neon = "#c9a8ff" },
	RavenwoodTerreoB = { f = "RavenwoodCasas", c = "Ravenwood", t = {24.63,12.097,19.944}, o = {-0.002,-5.989,-1.654}, m = {-94.54,11.589,0.957}, k = "caixa" },
	RavenwoodTerreoBLuz = { f = "RavenwoodCasas", c = "Ravenwood", t = {17.04,1.78,1.84}, o = {0,-9.45,-7.8}, m = {-94.542,15.05,7.102}, k = "nenhuma", neon = "#c9a8ff" },
	Sacos = { f = "ComumCarga", c = "Comum", t = {6.432,3.557,6.062}, o = {-0.366,-1.525,-1.132}, m = {-30.616,1.778,1.115}, k = "casco" },
	SilverbrookAndarA = { f = "SilverbrookCasas", c = "Silverbrook", t = {16.96,10,17.588}, o = {0,-5,-0.314}, m = {-22.047,9.7,-0.566}, k = "caixa" },
	SilverbrookAndarB = { f = "SilverbrookCasas", c = "Silverbrook", t = {24.96,10,17.588}, o = {0,-5,-0.314}, m = {4.953,9.7,-0.566}, k = "caixa" },
	SilverbrookArcada = { f = "SilverbrookCasas", c = "Silverbrook", t = {24.985,12.14,16.971}, o = {0.003,-6.07,-0.007}, m = {-51.05,10.77,-0.873}, k = "precisa" },
	SilverbrookArcadaLuz = { f = "SilverbrookCasas", c = "Silverbrook", t = {13.3,1.217,1.3}, o = {0,-9.102,0}, m = {-51.047,13.802,-0.88}, k = "nenhuma", neon = "#ffdca0" },
	SilverbrookBanco = { f = "SilverbrookUrbano", c = "Silverbrook", t = {6.2,3.8,2.76}, o = {0,-1.9,0.18}, m = {-27.284,11.1,-0.18}, k = "casco" },
	SilverbrookBarco = { f = "SilverbrookUrbano", c = "Silverbrook", t = {26.093,7.357,6.38}, o = {1.426,-3.679,-0.004}, m = {131.29,12.879,0.004}, k = "casco" },
	SilverbrookBarcoLuz = { f = "SilverbrookUrbano", c = "Silverbrook", t = {0.812,0.79,0.812}, o = {-10.1,-5.851,0}, m = {142.816,15.051,0}, k = "nenhuma", neon = "#ffdca0" },
	SilverbrookBarracaA = { f = "SilverbrookUrbano", c = "Silverbrook", t = {12.146,14.6,12.152}, o = {0,-7.3,0}, m = {46.716,16.5,0}, k = "precisa" },
	SilverbrookBarracaALuz = { f = "SilverbrookUrbano", c = "Silverbrook", t = {0.928,0.902,0.928}, o = {0,-7.515,-4.2}, m = {46.716,16.715,4.2}, k = "nenhuma", neon = "#ffdca0" },
	SilverbrookBarracaB = { f = "SilverbrookUrbano", c = "Silverbrook", t = {9.8,10.956,8.443}, o = {0,-5.478,-0.2}, m = {63.716,14.678,0.2}, k = "precisa" },
	SilverbrookCaminhoCurva = { f = "ComumCaminho", c = "Silverbrook", t = {14.238,1.289,14.254}, o = {1.012,0.196,-1.031}, m = {-36.519,0.644,1.032}, k = "precisa" },
	SilverbrookCaminhoLargo = { f = "ComumCaminho", c = "Silverbrook", t = {20.107,1.36,20}, o = {0.016,0.16,0.019}, m = {-13.523,0.68,-0.018}, k = "casco" },
	SilverbrookCaminhoReto = { f = "ComumCaminho", c = "Silverbrook", t = {12.023,1.288,16.661}, o = {-0.002,0.196,0.009}, m = {-56.505,0.644,-0.008}, k = "caixa" },
	SilverbrookCanal = { f = "SilverbrookUrbano", c = "Silverbrook", t = {24.008,12.7,9.56}, o = {-0.001,2.85,-2.38}, m = {101.717,6.35,2.38}, k = "precisa" },
	SilverbrookCerca = { f = "SilverbrookUrbano", c = "Silverbrook", t = {9.68,4.908,1.68}, o = {0,-2.446,0}, m = {-40.284,11.646,0}, k = "caixa" },
	SilverbrookChamine = { f = "SilverbrookCasas", c = "Silverbrook", t = {3.588,13.1,3.162}, o = {-0.004,-2.55,0.014}, m = {92.957,7.25,-0.894}, k = "casco", ef = {"FumacaChamine", {0.004,8.9,-0.014}} },
	SilverbrookCupula = { f = "SilverbrookCasas", c = "Silverbrook", t = {8.36,22.2,8.36}, o = {0,-7.9,0}, m = {78.953,12.6,-0.88}, k = "casco" },
	SilverbrookEstandarte = { f = "SilverbrookUrbano", c = "Silverbrook", t = {6.279,22.4,2.333}, o = {-1.973,-11.2,0}, m = {78.689,20.4,0}, k = "poste" },
	SilverbrookFonte = { f = "SilverbrookUrbano", c = "Silverbrook", t = {18,15.906,18}, o = {0,-7.953,0}, m = {-11.284,17.153,0}, k = "casco", ef = {"RespingoDeFonte", {0,6.68,0}} },
	SilverbrookMuralha = { f = "SilverbrookUrbano", c = "Silverbrook", t = {24.065,19.37,6.507}, o = {0.002,-9.675,0.004}, m = {-153.286,18.875,-0.004}, k = "caixa" },
	SilverbrookMuralhaTorre = { f = "SilverbrookUrbano", c = "Silverbrook", t = {15.875,42.4,15.871}, o = {-0.046,-21.2,-0.056}, m = {-123.237,30.4,0.056}, k = "casco" },
	SilverbrookPlaca = { f = "SilverbrookCasas", c = "Silverbrook", t = {1.148,4.952,4.8}, o = {0,2.224,-2.2}, m = {116.953,2.476,1.32}, k = "nenhuma" },
	SilverbrookPonte = { f = "SilverbrookUrbano", c = "Silverbrook", t = {28.1,13.651,11.1}, o = {0,-1.909,0}, m = {20.716,11.109,0}, k = "precisa" },
	SilverbrookPonteLuz = { f = "SilverbrookUrbano", c = "Silverbrook", t = {27.044,1.015,7.844}, o = {0,-6.98,0}, m = {20.716,16.18,0}, k = "nenhuma", neon = "#ffdca0" },
	SilverbrookPortao = { f = "SilverbrookUrbano", c = "Silverbrook", t = {35.697,40.4,13.033}, o = {-0.01,-20.2,-0.125}, m = {-89.274,29.4,0.125}, k = "precisa", luz = {0,8.644,5.8} },
	SilverbrookPortaoFolha = { f = "SilverbrookUrbano", c = "Silverbrook", t = {5.048,14.805,0.978}, o = {-2.544,-7.602,0}, m = {-62.74,16.802,0}, k = "caixa" },
	SilverbrookPortaoLuz = { f = "SilverbrookUrbano", c = "Silverbrook", t = {13.76,1.128,1.16}, o = {0,-8.644,-5.8}, m = {-89.284,17.844,5.8}, k = "nenhuma", neon = "#ffdca0" },
	SilverbrookPoste = { f = "SilverbrookUrbano", c = "Silverbrook", t = {6.682,15.8,3.519}, o = {0,-7.9,0.004}, m = {-53.284,17.1,-0.004}, k = "poste", luz = {0,11.244,0} },
	SilverbrookPosteLuz = { f = "SilverbrookUrbano", c = "Silverbrook", t = {6.16,1.128,1.16}, o = {0,-11.244,0}, m = {-53.284,20.444,0}, k = "nenhuma", neon = "#ffdca0" },
	SilverbrookPulpito = { f = "SilverbrookUrbano", c = "Silverbrook", t = {14.502,13.84,8.6}, o = {-1.351,-6.88,0}, m = {158.067,16.08,0}, k = "precisa" },
	SilverbrookSacada = { f = "SilverbrookCasas", c = "Silverbrook", t = {9.2,5.041,4.008}, o = {0,-0.721,-2.004}, m = {105.953,5.421,1.124}, k = "precisa" },
	SilverbrookTelhadoA = { f = "SilverbrookCasas", c = "Silverbrook", t = {18.579,18.409,20.14}, o = {0,-7.995,-1.39}, m = {30.953,12.695,0.51}, k = "casco" },
	SilverbrookTelhadoB = { f = "SilverbrookCasas", c = "Silverbrook", t = {24.64,16.121,19.959}, o = {0,-6.659,0}, m = {56.953,11.359,-0.88}, k = "casco" },
	SilverbrookTerreoA = { f = "SilverbrookCasas", c = "Silverbrook", t = {16.96,12.04,19.309}, o = {0,-5.98,-1.174}, m = {-109.047,10.68,0.294}, k = "caixa" },
	SilverbrookTerreoALuz = { f = "SilverbrookCasas", c = "Silverbrook", t = {1,0.936,1}, o = {1.44,-7.448,-8.9}, m = {-110.487,12.148,8.02}, k = "nenhuma", neon = "#ffdca0" },
	SilverbrookTerreoB = { f = "SilverbrookCasas", c = "Silverbrook", t = {24.96,12.04,20.22}, o = {0,-5.98,-1.63}, m = {-81.047,10.68,0.75}, k = "caixa" },
	StonehavenAlvo = { f = "StonehavenUrbano", c = "Stonehaven", t = {5.924,10.063,6.418}, o = {0,-4.948,2.079}, m = {96.883,8.548,-1.805}, k = "casco" },
	StonehavenAndarA = { f = "StonehavenCasas", c = "Stonehaven", t = {18.2,10.2,18.34}, o = {0,-4.9,-0.07}, m = {-60.01,10.216,-0.684}, k = "caixa" },
	StonehavenAndarB = { f = "StonehavenCasas", c = "Stonehaven", t = {26.2,10.2,18.34}, o = {0,-4.9,-0.07}, m = {-33.01,10.216,-0.684}, k = "caixa" },
	StonehavenBanco = { f = "StonehavenUrbano", c = "Stonehaven", t = {7.6,2.24,2.846}, o = {0,-1.12,0}, m = {-13.117,4.72,0.274}, k = "casco" },
	StonehavenBarraca = { f = "StonehavenUrbano", c = "Stonehaven", t = {11.22,11.8,9.065}, o = {0,-5.9,-0.095}, m = {57.883,9.5,0.369}, k = "precisa" },
	StonehavenBoneco = { f = "StonehavenUrbano", c = "Stonehaven", t = {7.277,11,3.8}, o = {0.221,-5.5,0}, m = {84.662,9.1,0.274}, k = "casco" },
	StonehavenCaminhoCurva = { f = "ComumCaminho", c = "Stonehaven", t = {14.703,1.428,14.789}, o = {1.025,0.126,-1.079}, m = {29.467,0.714,1.08}, k = "precisa" },
	StonehavenCaminhoLargo = { f = "ComumCaminho", c = "Stonehaven", t = {20.038,2.06,20.079}, o = {0.022,-0.19,-0.027}, m = {52.471,1.03,0.028}, k = "casco" },
	StonehavenCaminhoReto = { f = "ComumCaminho", c = "Stonehaven", t = {12.614,1.403,16}, o = {-0.055,0.139,0}, m = {9.547,0.701,0.001}, k = "caixa" },
	StonehavenCerca = { f = "StonehavenUrbano", c = "Stonehaven", t = {9.41,5.4,1.377}, o = {0.001,-2.5,-0.171}, m = {-26.118,6.1,0.445}, k = "caixa" },
	StonehavenChamine = { f = "StonehavenCasas", c = "Stonehaven", t = {5.439,16.781,5.419}, o = {-0.008,-4.264,0.01}, m = {96.998,9.58,-0.764}, k = "casco", ef = {"FumacaChamine", {0.008,12.455,-0.01}} },
	StonehavenCirculo = { f = "StonehavenUrbano", c = "Stonehaven", t = {24.489,5.8,23.923}, o = {-0.029,-2.9,0.312}, m = {138.912,6.5,-0.038}, k = "precisa" },
	StonehavenEscudos = { f = "StonehavenCasas", c = "Stonehaven", t = {6.916,4.054,1.244}, o = {-0.002,-0.697,-0.622}, m = {122.992,6.013,-0.132}, k = "nenhuma" },
	StonehavenEstandarte = { f = "StonehavenUrbano", c = "Stonehaven", t = {8.462,19.055,3.376}, o = {0,-9.473,0.014}, m = {71.883,13.073,0.26}, k = "poste" },
	StonehavenFogueira = { f = "StonehavenUrbano", c = "Stonehaven", t = {16.294,2.648,14.111}, o = {0,-1.204,-0.504}, m = {112.883,4.804,0.778}, k = "casco", luz = {-0.083,2.629,0.169}, ef = {"FogoVivo", {-0.083,2.629,0.169}} },
	StonehavenFogueiraLuz = { f = "StonehavenUrbano", c = "Stonehaven", t = {2.19,4.61,2.724}, o = {0.083,-2.629,-0.169}, m = {112.8,6.229,0.443}, k = "nenhuma", neon = "#ffb04a" },
	StonehavenMarco = { f = "StonehavenUrbano", c = "Stonehaven", t = {17.52,18.306,17.474}, o = {0.093,-9.153,-0.063}, m = {2.789,12.753,0.337}, k = "casco" },
	StonehavenMarcoLuz = { f = "StonehavenUrbano", c = "Stonehaven", t = {9.796,11.14,1.9}, o = {0.011,-8.594,-2.63}, m = {2.872,12.194,2.904}, k = "nenhuma", neon = "#ffb04a" },
	StonehavenMuralha = { f = "StonehavenUrbano", c = "Stonehaven", t = {24.075,19.622,6.828}, o = {0.001,-9.726,0.686}, m = {-139.119,13.326,-0.412}, k = "caixa" },
	StonehavenMuralhaTorre = { f = "StonehavenUrbano", c = "Stonehaven", t = {17.338,43.708,17.201}, o = {0,-21.771,0}, m = {-111.117,25.371,0.274}, k = "casco", luz = {-0.019,24.254,-0.038} },
	StonehavenMuralhaTorreLuz = { f = "StonehavenUrbano", c = "Stonehaven", t = {1.66,3.226,2.01}, o = {0.019,-24.254,0.038}, m = {-111.136,27.854,0.236}, k = "nenhuma", neon = "#ffb04a" },
	StonehavenPlaca = { f = "StonehavenCasas", c = "Stonehaven", t = {2.172,6.913,6.847}, o = {0,1.86,-3.22}, m = {110.99,3.456,2.466}, k = "nenhuma" },
	StonehavenPonte = { f = "StonehavenUrbano", c = "Stonehaven", t = {28.364,11.225,11.2}, o = {0,-2.013,0}, m = {32.883,5.612,0.274}, k = "precisa" },
	StonehavenPortao = { f = "StonehavenUrbano", c = "Stonehaven", t = {27.648,37.803,23.452}, o = {0,-18.823,0}, m = {-77.117,22.423,0.274}, k = "precisa", luz = {-0.016,8.406,6.168} },
	StonehavenPortaoFolha = { f = "StonehavenUrbano", c = "Stonehaven", t = {5.22,16.624,2.16}, o = {-2.606,-8.494,0}, m = {-50.511,12.094,0.274}, k = "caixa" },
	StonehavenPortaoLuz = { f = "StonehavenUrbano", c = "Stonehaven", t = {17.011,2.742,1.709}, o = {0.016,-8.406,-6.168}, m = {-77.133,12.006,6.441}, k = "nenhuma", neon = "#ffb04a" },
	StonehavenPortico = { f = "StonehavenCasas", c = "Stonehaven", t = {16.618,22.515,14.976}, o = {0,-11.217,-5.166}, m = {58.99,16.533,4.412}, k = "precisa" },
	StonehavenPorticoLuz = { f = "StonehavenCasas", c = "Stonehaven", t = {11.15,1.713,1.022}, o = {0.043,-7.665,-9.193}, m = {58.947,12.981,8.439}, k = "nenhuma", neon = "#ffb04a" },
	StonehavenPoste = { f = "StonehavenUrbano", c = "Stonehaven", t = {4.373,14.619,2.727}, o = {-0.881,-7.251,0.029}, m = {-38.236,10.851,0.244}, k = "poste", luz = {2.09,10.709,-0.021} },
	StonehavenPosteLuz = { f = "StonehavenUrbano", c = "Stonehaven", t = {0.913,1.774,1.106}, o = {-2.09,-10.709,0.021}, m = {-37.027,14.309,0.253}, k = "nenhuma", neon = "#ffb04a" },
	StonehavenTelhadoA = { f = "StonehavenCasas", c = "Stonehaven", t = {27.004,25.656,22.287}, o = {0,-9.347,0}, m = {-3.01,14.663,-0.754}, k = "casco" },
	StonehavenTelhadoB = { f = "StonehavenCasas", c = "Stonehaven", t = {35.004,25.656,22.294}, o = {0,-9.347,0}, m = {30.99,14.663,-0.754}, k = "casco" },
	StonehavenTerreoA = { f = "StonehavenCasas", c = "Stonehaven", t = {18.88,12.18,21.482}, o = {0,-6.025,-1.441}, m = {-117.01,11.341,0.688}, k = "caixa" },
	StonehavenTerreoALuz = { f = "StonehavenCasas", c = "Stonehaven", t = {0.75,1.713,1.022}, o = {-1.457,-9.465,-9.793}, m = {-115.553,14.781,9.039}, k = "nenhuma", neon = "#ffb04a" },
	StonehavenTerreoB = { f = "StonehavenCasas", c = "Stonehaven", t = {26.6,12.18,21.443}, o = {0,-6.024,-1.422}, m = {-88.01,11.34,0.668}, k = "caixa" },
	StonehavenTerreoBLuz = { f = "StonehavenCasas", c = "Stonehaven", t = {9.75,1.713,1.022}, o = {0.043,-9.065,-9.793}, m = {-88.053,14.381,9.039}, k = "nenhuma", neon = "#ffb04a" },
	StonehavenTorre = { f = "StonehavenCasas", c = "Stonehaven", t = {18.784,48.363,16.262}, o = {0,-24.119,0}, m = {79.99,29.435,-0.754}, k = "casco" },
	StonehavenTorreLuz = { f = "StonehavenCasas", c = "Stonehaven", t = {1.453,2.631,1.912}, o = {0.081,-27.172,-0.067}, m = {79.909,32.488,-0.686}, k = "nenhuma", neon = "#ffb04a" },
	TocoLenha = { f = "ComumCarga", c = "Comum", t = {8.182,3.527,4.757}, o = {-0.277,-1.763,-0.593}, m = {89.295,2.017,0.575}, k = "caixa" },
	ValdoraAndarA = { f = "ValdoraCasas", c = "Valdora", t = {18.835,10.696,19.463}, o = {0,-4.668,-0.314}, m = {-39.057,8.568,-0.214}, k = "caixa" },
	ValdoraAndarB = { f = "ValdoraCasas", c = "Valdora", t = {26.835,11.017,19.463}, o = {0,-4.527,-0.314}, m = {-12.057,8.427,-0.214}, k = "caixa" },
	ValdoraBanco = { f = "ValdoraUrbano", c = "Valdora", t = {6.205,3.9,2.5}, o = {0,-1.95,0.25}, m = {18.366,6.549,-0.218}, k = "casco" },
	ValdoraBarraca = { f = "ValdoraUrbano", c = "Valdora", t = {11.814,11.016,8.615}, o = {0,-5.508,-0.092}, m = {88.366,10.107,0.124}, k = "precisa" },
	ValdoraBarracaLuz = { f = "ValdoraUrbano", c = "Valdora", t = {0.883,0.959,1.02}, o = {-3.5,-7.547,-3.5}, m = {91.866,12.146,3.532}, k = "nenhuma", neon = "#ffc978" },
	ValdoraCaminhoCurva = { f = "ComumCaminho", c = "Valdora", t = {14.347,1.258,14.404}, o = {1.174,0.211,-0.963}, m = {-168.681,0.629,0.965}, k = "precisa" },
	ValdoraCaminhoLargo = { f = "ComumCaminho", c = "Valdora", t = {20.118,1.28,20.081}, o = {0.007,0.2,-0.016}, m = {-145.514,0.64,0.018}, k = "casco" },
	ValdoraCaminhoReto = { f = "ComumCaminho", c = "Valdora", t = {12.031,1.255,16.005}, o = {0,0.213,0.002}, m = {-188.507,0.627,-0.001}, k = "caixa" },
	ValdoraCerca = { f = "ValdoraUrbano", c = "Valdora", t = {8.792,4.81,0.793}, o = {0,-2.095,0.001}, m = {6.366,6.694,0.031}, k = "caixa" },
	ValdoraChamine = { f = "ValdoraCasas", c = "Valdora", t = {3.936,13.2,3.565}, o = {0.006,-3.6,0.015}, m = {118.938,7.5,-0.542}, k = "casco", ef = {"FumacaChamine", {-0.006,10,-0.015}} },
	ValdoraEstandarte = { f = "ValdoraUrbano", c = "Valdora", t = {6.56,20.792,3.2}, o = {0,-10.396,0}, m = {100.366,14.995,0.032}, k = "poste" },
	ValdoraFonte = { f = "ValdoraUrbano", c = "Valdora", t = {15.521,16.464,15.521}, o = {0,-8.232,0}, m = {33.366,12.831,0.032}, k = "casco", ef = {"RespingoDeFonte", {0,6.915,0}} },
	ValdoraMuralha = { f = "ValdoraUrbano", c = "Valdora", t = {24.038,18.495,8.456}, o = {-0.007,-8.526,0}, m = {-91.627,13.125,0.032}, k = "caixa" },
	ValdoraMuralhaTorre = { f = "ValdoraUrbano", c = "Valdora", t = {16.894,40.522,16.784}, o = {0.023,-20.237,0.032}, m = {-67.657,24.836,0}, k = "casco" },
	ValdoraPlaca = { f = "ValdoraCasas", c = "Valdora", t = {1.32,4.188,4.322}, o = {-0.2,1.806,-1.939}, m = {126.143,2.094,1.411}, k = "nenhuma" },
	ValdoraPonte = { f = "ValdoraUrbano", c = "Valdora", t = {28.036,12.561,10.836}, o = {0,-1.682,0}, m = {62.366,6.281,0.032}, k = "precisa" },
	ValdoraPonteLuz = { f = "ValdoraUrbano", c = "Valdora", t = {26.935,1.015,8.12}, o = {0,-6.18,0}, m = {62.366,10.779,0.032}, k = "nenhuma", neon = "#ffc978" },
	ValdoraPortao = { f = "ValdoraUrbano", c = "Valdora", t = {37.744,37.857,14.456}, o = {0.02,-18.872,-0.014}, m = {-38.654,23.471,0.045}, k = "precisa", luz = {0,11.844,5.7} },
	ValdoraPortaoFolha = { f = "ValdoraUrbano", c = "Valdora", t = {5.095,13.983,1.539}, o = {-2.561,-6.987,-0.081}, m = {-14.073,11.586,0.112}, k = "caixa" },
	ValdoraPortaoLuz = { f = "ValdoraUrbano", c = "Valdora", t = {13.839,1.128,1.2}, o = {0,-11.844,-5.7}, m = {-38.634,16.443,5.732}, k = "nenhuma", neon = "#ffc978" },
	ValdoraPoste = { f = "ValdoraUrbano", c = "Valdora", t = {6.636,15,2.48}, o = {-0.548,-7.5,0}, m = {-5.086,12.099,0.032}, k = "poste", luz = {3,11.041,0} },
	ValdoraPosteLuz = { f = "ValdoraUrbano", c = "Valdora", t = {1.195,1.297,1.38}, o = {-3,-11.041,0}, m = {-2.634,15.64,0.032}, k = "nenhuma", neon = "#ffc978" },
	ValdoraSacada = { f = "ValdoraCasas", c = "Valdora", t = {8.572,7.001,4.909}, o = {0.019,-0.099,-2.331}, m = {108.924,3.999,1.803}, k = "precisa" },
	ValdoraTelhadoA = { f = "ValdoraCasas", c = "Valdora", t = {20.793,16.752,21.776}, o = {0,-6.421,0}, m = {14.943,10.321,-0.527}, k = "casco" },
	ValdoraTelhadoB = { f = "ValdoraCasas", c = "Valdora", t = {28.788,17.155,21.786}, o = {0,-6.623,0}, m = {42.943,10.523,-0.527}, k = "casco" },
	ValdoraTerreoA = { f = "ValdoraCasas", c = "Valdora", t = {17.492,12.075,20.083}, o = {0,-5.997,-1.188}, m = {-118.057,9.897,0.661}, k = "caixa" },
	ValdoraTerreoALuz = { f = "ValdoraCasas", c = "Valdora", t = {0.901,0.872,1.04}, o = {0.3,-7.916,-9.1}, m = {-118.357,11.816,8.573}, k = "nenhuma", neon = "#ffc978" },
	ValdoraTerreoB = { f = "ValdoraCasas", c = "Valdora", t = {25.527,12.089,19.977}, o = {-0.031,-5.995,-1.215}, m = {-92.026,9.895,0.688}, k = "caixa" },
	ValdoraTerreoBLuz = { f = "ValdoraCasas", c = "Valdora", t = {7.101,0.872,1.04}, o = {0,-7.516,-9.1}, m = {-92.057,11.416,8.573}, k = "nenhuma", neon = "#ffc978" },
	ValdoraTerreoLoja = { f = "ValdoraCasas", c = "Valdora", t = {25.516,12.082,20.717}, o = {-0.005,-5.992,-1.59}, m = {-65.052,9.892,1.062}, k = "caixa" },
	ValdoraTerreoLojaLuz = { f = "ValdoraCasas", c = "Valdora", t = {0.901,0.872,1.04}, o = {-4.5,-8.716,-9.1}, m = {-60.557,12.616,8.573}, k = "nenhuma", neon = "#ffc978" },
	ValdoraTorre = { f = "ValdoraCasas", c = "Valdora", t = {17.565,56.938,17.593}, o = {0,-28.429,0}, m = {69.943,32.329,-0.527}, k = "casco" },
	ValdoraTorreLuz = { f = "ValdoraCasas", c = "Valdora", t = {0.901,0.872,1.04}, o = {-3.2,-9.716,-6.1}, m = {73.143,13.616,5.573}, k = "nenhuma", neon = "#ffc978" },
	ValdoraVaranda = { f = "ValdoraCasas", c = "Valdora", t = {17.945,12.128,7.838}, o = {0,-6.064,-3.695}, m = {91.943,9.964,3.167}, k = "precisa" },
	ValdoraVarandaLuz = { f = "ValdoraCasas", c = "Valdora", t = {0.901,0.872,1.04}, o = {2.5,-6.716,-6.6}, m = {89.443,10.616,6.073}, k = "nenhuma", neon = "#ffc978" },
	Varal = { f = "ComumPraca", c = "Comum", t = {12.085,8.012,2.4}, o = {0,-4,0}, m = {66.319,5.152,-0.113}, k = "nenhuma" },
	VasoArvore = { f = "ComumPraca", c = "Comum", t = {6.39,11.543,6.41}, o = {0.049,-5.772,0.082}, m = {30.27,6.924,-0.195}, k = "poste" },
}
local CASAS = { -- peca, x, y, z, giro (studs; x direita, y fundo, z altura, frente para -y)
	ValdoraCasaPequena = { {"ValdoraTerreoA",0,0,0,0}, {"ValdoraTelhadoA",0,0,12,0}, {"ValdoraChamine",4.5,3.5,20,0} },
	ValdoraCasaAlta = { {"ValdoraTerreoA",0,0,0,0}, {"ValdoraAndarA",0,0,12,0}, {"ValdoraTelhadoA",0,0,22,0}, {"ValdoraChamine",-4.5,3.5,30,0} },
	ValdoraCasaLonga = { {"ValdoraTerreoB",0,0,0,0}, {"ValdoraTelhadoB",0,0,12,0}, {"ValdoraChamine",7,3,20.5,0}, {"ValdoraVaranda",12,0,0,90} },
	ValdoraSobrado = { {"ValdoraTerreoB",0,0,0,0}, {"ValdoraAndarB",0,0,12,0}, {"ValdoraTelhadoB",0,0,22,0}, {"ValdoraChamine",-7,3.5,30,0}, {"ValdoraSacada",0,-8.7,12.6,0} },
	ValdoraLoja = { {"ValdoraTerreoLoja",0,0,0,0}, {"ValdoraAndarB",0,0,12,0}, {"ValdoraTelhadoB",0,0,22,0}, {"ValdoraChamine",8,3.5,30,0} },
	ValdoraTaverna = { {"ValdoraTerreoB",0,0,0,0}, {"ValdoraAndarB",0,0,12,0}, {"ValdoraTelhadoB",0,0,22,0}, {"ValdoraVaranda",0,-8,0,0}, {"ValdoraPlaca",-11,-8.6,20,0}, {"ValdoraChamine",7,3.5,30,0}, {"ValdoraChamine",-8,3.5,30,0} },
	ValdoraGuilda = { {"ValdoraTerreoB",0,0,0,0}, {"ValdoraAndarB",0,0,12,0}, {"ValdoraAndarB",0,0,22,0}, {"ValdoraTelhadoB",0,0,32,0}, {"ValdoraTorre",17.5,2,0,0}, {"ValdoraSacada",0,-8.7,12.6,0}, {"ValdoraChamine",-8,3.5,40,0} },
	IronholdCasaPequena = { {"IronholdTerreoA",0,0,0,0}, {"IronholdTelhadoA",0,0,12,0}, {"IronholdChamine",5.2,4,15.5,0} },
	IronholdCasaAlta = { {"IronholdTerreoA",0,0,0,0}, {"IronholdAndarA",0,0,12,0}, {"IronholdTelhadoA",0,0,22,0}, {"IronholdChamine",-5.2,4,25.5,0}, {"IronholdPlaca",-5,-8.2,20,0} },
	IronholdCasaLonga = { {"IronholdTerreoB",0,0,0,0}, {"IronholdTelhadoB",0,0,12,0}, {"IronholdChamine",8,3.5,15.5,0}, {"IronholdTelheiro",12.4,0,0,90} },
	IronholdSobrado = { {"IronholdTerreoB",0,0,0,0}, {"IronholdAndarB",0,0,12,0}, {"IronholdTelhadoB",0,0,22,0}, {"IronholdChamine",-8,3.5,25.5,0} },
	IronholdForja = { {"IronholdOficina",0,0,0,0}, {"IronholdTelhadoB",0,0,12,0}, {"IronholdChamine",7.5,3,15,0}, {"IronholdPlaca",-12,-8.2,11,0} },
	IronholdTaverna = { {"IronholdTerreoB",0,0,0,0}, {"IronholdAndarB",0,0,12,0}, {"IronholdTelhadoB",0,0,22,0}, {"IronholdTelheiro",0,-8.2,0,0}, {"IronholdPlaca",-11,-8.4,20,0}, {"IronholdChamine",8,3.5,25.5,0}, {"IronholdChamine",-8,3.5,24,0} },
	IronholdFundicao = { {"IronholdOficina",0,0,0,0}, {"IronholdAndarB",0,0,12,0}, {"IronholdTelhadoB",0,0,22,0}, {"IronholdFornalha",24,2,0,0}, {"IronholdChamine",-8,3.5,25.5,0}, {"IronholdChamine",-2,4.5,24,0}, {"IronholdTelheiro",-12.4,0,0,-90} },
	SilverbrookCasaPequena = { {"SilverbrookTerreoA",0,0,0,0}, {"SilverbrookTelhadoA",0,0,12,0}, {"SilverbrookChamine",5,4,19,0} },
	SilverbrookCasaAlta = { {"SilverbrookTerreoA",0,0,0,0}, {"SilverbrookAndarA",0,0,12,0}, {"SilverbrookAndarA",0,0,22,0}, {"SilverbrookTelhadoA",0,0,32,0}, {"SilverbrookChamine",-5,4,39,0}, {"SilverbrookSacada",0,-8,12.6,0} },
	SilverbrookCasaLonga = { {"SilverbrookTerreoB",0,0,0,0}, {"SilverbrookTelhadoB",0,0,12,0}, {"SilverbrookChamine",8,4,19,0} },
	SilverbrookSobrado = { {"SilverbrookTerreoB",0,0,0,0}, {"SilverbrookAndarB",0,0,12,0}, {"SilverbrookTelhadoB",0,0,22,0}, {"SilverbrookChamine",-8,4,29,0}, {"SilverbrookSacada",0,-8,12.6,0} },
	SilverbrookLoja = { {"SilverbrookArcada",0,0,0,0}, {"SilverbrookAndarB",0,0,12,0}, {"SilverbrookTelhadoB",0,0,22,0}, {"SilverbrookChamine",8,4,29,0}, {"SilverbrookPlaca",-11.5,-8.2,11,0} },
	SilverbrookTaverna = { {"SilverbrookTerreoB",0,0,0,0}, {"SilverbrookAndarB",0,0,12,0}, {"SilverbrookTelhadoB",0,0,22,0}, {"SilverbrookChamine",8,4,29,0}, {"SilverbrookChamine",-8,4,29,0}, {"SilverbrookPlaca",-11,-8.2,20,0} },
	SilverbrookCasaDeLeiloes = { {"SilverbrookArcada",0,0,0,0}, {"SilverbrookAndarB",0,0,12,0}, {"SilverbrookAndarB",0,0,22,0}, {"SilverbrookTelhadoB",0,0,32,0}, {"SilverbrookCupula",0,0,44,0}, {"SilverbrookSacada",0,-8,12.6,0}, {"SilverbrookChamine",9,4,39,0}, {"SilverbrookChamine",-9,4,39,0} },
	StonehavenCasaPequena = { {"StonehavenTerreoA",0,0,0,0}, {"StonehavenTelhadoA",0,0,12,0}, {"StonehavenChamine",5,4,18,0} },
	StonehavenCasaAlta = { {"StonehavenTerreoA",0,0,0,0}, {"StonehavenAndarA",0,0,12,0}, {"StonehavenTelhadoA",0,0,22,0}, {"StonehavenChamine",-5,4,28,0}, {"StonehavenEscudos",0,-8.4,19,0} },
	StonehavenCasaLonga = { {"StonehavenTerreoB",0,0,0,0}, {"StonehavenTelhadoB",0,0,12,0}, {"StonehavenChamine",8,3.5,18,0}, {"StonehavenEscudos",-6,-8.4,9,0} },
	StonehavenTaverna = { {"StonehavenTerreoB",0,0,0,0}, {"StonehavenAndarB",0,0,12,0}, {"StonehavenTelhadoB",0,0,22,0}, {"StonehavenPortico",0,-8,0,0}, {"StonehavenPlaca",-11,-8.4,20,0}, {"StonehavenChamine",8,3.5,28,0} },
	StonehavenQuartel = { {"StonehavenTerreoB",0,0,0,0}, {"StonehavenAndarB",0,0,12,0}, {"StonehavenTelhadoB",0,0,22,0}, {"StonehavenTorre",21,0,0,0}, {"StonehavenEscudos",0,-8.4,18,0}, {"StonehavenChamine",-8,3.5,28,0} },
	StonehavenSalaoDosGuerreiros = { {"StonehavenTerreoB",0,0,0,0}, {"StonehavenTerreoB",0,16,0,180}, {"StonehavenAndarB",0,0,12,0}, {"StonehavenAndarB",0,16,12,180}, {"StonehavenTelhadoB",0,0,22,0}, {"StonehavenTelhadoB",0,16,22,180}, {"StonehavenPortico",0,-8,0,0}, {"StonehavenEscudos",0,-8.4,19,0}, {"StonehavenChamine",8,8,27,0} },
	EldoriaCasaRedonda = { {"EldoriaTerreoA",0,0,0,0}, {"EldoriaTelhadoA",0,0,12,0} },
	EldoriaTorreDeEstudo = { {"EldoriaTerreoA",0,0,0,0}, {"EldoriaAndarA",0,0,12,0}, {"EldoriaAndarA",0,0,22,0}, {"EldoriaTelhadoA",0,0,32,0}, {"EldoriaSacada",0,-7.3,22.5,0} },
	EldoriaCasaLonga = { {"EldoriaTerreoB",0,0,0,0}, {"EldoriaTelhadoB",0,0,12,0} },
	EldoriaBiblioteca = { {"EldoriaTerreoB",0,0,0,0}, {"EldoriaAndarB",0,0,12,0}, {"EldoriaTelhadoB",0,0,22,0}, {"EldoriaArcobotante",-19.6,4,0,180}, {"EldoriaArcobotante",19.6,4,0,0} },
	EldoriaTaverna = { {"EldoriaTerreoB",0,0,0,0}, {"EldoriaAndarB",0,0,12,0}, {"EldoriaTelhadoB",0,0,22,0}, {"EldoriaPlaca",-11,-8.4,20,0}, {"EldoriaSacada",0,-8,12.6,0} },
	EldoriaCasaDeEncantamentos = { {"EldoriaTerreoB",0,0,0,0}, {"EldoriaAndarB",0,0,12,0}, {"EldoriaTelhadoB",0,0,22,0}, {"EldoriaTerreoA",18,0,0,0}, {"EldoriaAndarA",18,0,12,0}, {"EldoriaAndarA",18,0,22,0}, {"EldoriaTelhadoA",18,0,32,0}, {"EldoriaPlaca",-11,-8.4,20,0} },
	EldoriaTorreArcana = { {"EldoriaTorre",0,0,0,0}, {"EldoriaPinaculo",-14,-6,0,0}, {"EldoriaPinaculo",14,-6,0,0} },
	RavenwoodCasaPequena = { {"RavenwoodTerreoA",0,0,0,0}, {"RavenwoodTelhadoA",0,0,12,0} },
	RavenwoodCasaAlta = { {"RavenwoodTerreoA",0,0,0,0}, {"RavenwoodAndarA",0,0,12,0}, {"RavenwoodTelhadoA",0,0,22,0}, {"RavenwoodPlaca",-7.4,-8,10.4,0} },
	RavenwoodCasaLonga = { {"RavenwoodTerreoB",0,0,0,0}, {"RavenwoodTelhadoB",0,0,12,0}, {"RavenwoodRespiro",-5,0,20.5,0} },
	RavenwoodSobrado = { {"RavenwoodTerreoB",0,0,0,0}, {"RavenwoodAndarB",0,0,12,0}, {"RavenwoodTelhadoB",0,0,22,0} },
	RavenwoodTaverna = { {"RavenwoodTerreoB",0,0,0,0}, {"RavenwoodAndarB",0,0,12,0}, {"RavenwoodTelhadoB",0,0,22,0}, {"RavenwoodPortico",0,-8,0,0}, {"RavenwoodPlaca",-11.4,-8,10.4,0}, {"RavenwoodRespiro",5,0,30.5,0} },
	RavenwoodCasaDosCompanheiros = { {"RavenwoodTerreoB",0,0,0,0}, {"RavenwoodAndarB",0,0,12,0}, {"RavenwoodAndarB",0,0,22,0}, {"RavenwoodTelhadoB",0,0,32,0}, {"RavenwoodPortico",0,-8,0,0} },
	RavenwoodSantuarioDosEspiritos = { {"RavenwoodPagode",0,0,0,0}, {"RavenwoodAmuletos",0,-14,9,0} },
}
local SS = game:GetService("ServerStorage")
local function pasta(pai, nome) local p = pai:FindFirstChild(nome) if not p then p = Instance.new("Folder") p.Name = nome p.Parent = pai end return p end
local function v3(t) return Vector3.new(t[1], t[2], t[3]) end
local function vira(t) return Vector3.new(-t[1], t[2], -t[3]) end -- do eixo do .glb (frente +Z) para o do Roblox (frente -Z)
local function limpo(n) return (n:gsub("%.%d+$", ""):gsub("_[Nn]ode$", ""):gsub("_[Mm]esh$", "")) end
local raiz, achadas, porFamilia = pasta(SS, "Cidades"), {}, {}
for _, p in workspace:GetDescendants() do
	if p:IsA("MeshPart") then
		local n = if PECAS[p.Name] then p.Name else limpo(p.Name)
		if not PECAS[n] and p.Parent then n = limpo(p.Parent.Name) end
		if PECAS[n] and not achadas[n] then achadas[n] = p; local f = PECAS[n].f; porFamilia[f] = porFamilia[f] or {}; table.insert(porFamilia[f], n) end
	end
end
-- O Studio pode entregar a malha virada. Descobre o quarto de volta comparando a direcao entre duas pecas do mesmo arquivo com a direcao original.
local quartos, avisos = {}, {}
for f, nomes in porFamilia do
	local a, b, longe = nil, nil, 0
	for _, n in nomes do local d = (v3(PECAS[n].m) - v3(PECAS[nomes[1]].m)).Magnitude; if d > longe then a, b, longe = nomes[1], n, d end end
	quartos[f] = 2
	if a and (achadas[b].CFrame.Position - achadas[a].CFrame.Position).Magnitude > .01 then
		local l = achadas[a].CFrame:VectorToObjectSpace(achadas[b].CFrame.Position - achadas[a].CFrame.Position); local g = v3(PECAS[b].m) - v3(PECAS[a].m)
		quartos[f] = math.round((math.atan2(l.X, l.Z) - math.atan2(g.X, g.Z)) / (math.pi / 2)) % 4
	else table.insert(avisos, f .. ": importe o arquivo inteiro para eu conferir a frente") end
end
local efeitos, semColisao, feitas = SS:FindFirstChild("EfeitosCidades"), 0, 0
local function invisivel(nome, tam, cf, m) local c = Instance.new("Part"); c.Name = nome; c.Size = tam; c.CFrame = cf; c.Transparency = 1; c.Anchored = true; c.CanTouch = false; c.CastShadow = false; c.Parent = m; return c end
local prontas = {}
for nome, d in PECAS do
	local origem = achadas[nome]
	if d.neon or not origem then continue end
	local lugar = pasta(pasta(raiz, d.c), "Pecas"); local velho = lugar:FindFirstChild(nome); if velho then velho:Destroy() end
	local m = Instance.new("Model"); m.Name = nome; m:SetAttribute("Familia", d.f); m:SetAttribute("Colisao", d.k)
	for _, n in { nome, nome .. "Luz" } do
		local q, o = PECAS[n], achadas[n]; if not q or not o then continue end
		local volta = quartos[q.f]; local p = o:Clone(); p.Name = n; p.Anchored = true
		p.Size = if volta % 2 == 0 then v3(q.t) else Vector3.new(q.t[3], q.t[2], q.t[1])
		-- o = pivo visto do centro da caixa; a luz usa o pivo da peca principal
		local centro = if n == nome then -v3(d.o) else v3(q.m) - v3(d.m) - v3(d.o)
		local giro = CFrame.Angles(0, math.pi - volta * math.pi / 2, 0)
		p.CFrame = CFrame.new(vira({ centro.X, centro.Y, centro.Z })) * giro; p.PivotOffset = p.CFrame:Inverse()
		p.CanCollide = q.k == "caixa" or q.k == "casco" or q.k == "precisa"; p.CanTouch = false; p.CanQuery = not q.neon; p.CastShadow = not q.neon and q.t[2] > 2
		if p.CanCollide then
			local certo = pcall(function() p.CollisionFidelity = if q.k == "caixa" then Enum.CollisionFidelity.Box elseif q.k == "casco" then Enum.CollisionFidelity.Hull else Enum.CollisionFidelity.PreciseConvexDecomposition end)
			if not certo then semColisao += 1 end
		end
		if q.neon then
			for _, s in p:GetChildren() do if s:IsA("SurfaceAppearance") then s:Destroy() end end
			p.Material = Enum.Material.Neon; local c = Color3.fromHex(q.neon); p.Color = Color3.new(c.R * .62, c.G * .62, c.B * .62)
			if d.luz then local a = Instance.new("Attachment"); a.Name = "Foco"; a.CFrame = p.CFrame:Inverse() * CFrame.new(vira(d.luz)); a.Parent = p; local l = Instance.new("PointLight"); l.Color = c; l.Range = 18; l.Brightness = .9; l.Shadows = false; l.Parent = a end
		end
		p.Parent = m; if n == nome then m.PrimaryPart = p end
	end
	if d.k == "poste" then local h = math.min(d.t[2], 9); invisivel("Colisao", Vector3.new(1.4, h, 1.4), CFrame.new(0, h / 2, 0), m) end
	if d.ef then
		m:SetAttribute("Efeito", d.ef[1]); local e = efeitos and efeitos:FindFirstChild(d.ef[1])
		if e then local c = e:Clone(); c.CFrame = CFrame.new(vira(d.ef[2])); c.Parent = m end
	end
	m.Parent = lugar; prontas[nome] = m; feitas += 1
end
local montadas, incompletas = 0, {}
for nome, lista in CASAS do
	local falta = false; for _, i in lista do if not prontas[i[1]] then falta = true end end
	if falta then table.insert(incompletas, nome) continue end
	local lugar = pasta(pasta(raiz, PECAS[lista[1][1]].c), "Casas"); local velho = lugar:FindFirstChild(nome); if velho then velho:Destroy() end
	local m = Instance.new("Model"); m.Name = nome; m.ModelStreamingMode = Enum.ModelStreamingMode.Atomic
	for _, i in lista do
		local c = prontas[i[1]]:Clone(); local lugarDaPeca = CFrame.new(-i[2], i[4], i[3]) * CFrame.Angles(0, math.rad(i[5]), 0)
		for _, p in c:GetDescendants() do if p:IsA("BasePart") then p.CFrame = lugarDaPeca * p.CFrame end end
		if not m.PrimaryPart then m.PrimaryPart = c.PrimaryPart end; c.Parent = m
	end
	m.Parent = lugar; montadas += 1
end
print(("Cidades: %d pecas e %d construcoes prontas em ServerStorage.Cidades."):format(feitas, montadas))
if semColisao > 0 then print(semColisao .. " pecas ficaram com a colisao que o Studio criou: o script nao teve permissao para trocar.") end
if #incompletas > 0 then table.sort(incompletas); print("Construcoes sem todas as pecas importadas: " .. table.concat(incompletas, ", ")) end
for _, a in avisos do print("Aviso: " .. a) end
return { pecas = feitas, casas = montadas, incompletas = #incompletas, avisos = #avisos }
