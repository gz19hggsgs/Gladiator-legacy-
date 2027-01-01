--[[ Biblioteca natural do Gladiator Legacy: rode na barra de comandos DEPOIS de importar os .glb (um ou varios, em qualquer ordem).
Acha cada malha pelo nome, poe no tamanho do jogo, ancora, acerta o pivo no chao (ou no teto), acende o que brilha, cria colisao simples de tronco
e guarda um Model por peca em ServerStorage.Natureza.<categoria>. O que foi importado no Workspace nao e apagado. Pode rodar de novo: so troca a copia guardada. ]]
local PECAS = {
	AlgaFita = { f = "PlantasAquaticas", c = "07-agua-e-margem", e = 1.6, t = {1.934,5.725,1.394}, o = {-0.023,-2.742,0.037}, k = "nenhuma" },
	AlgaPluma = { f = "PlantasAquaticas", c = "07-agua-e-margem", e = 1.6, t = {2.372,3.351,1.878}, o = {-0.104,-1.563,-0.153}, k = "nenhuma" },
	AnelDeRespingo = { f = "PedrasDeCachoeira", c = "09-cachoeiras", e = 1.8, t = {14.674,2.544,11.177}, o = {0.288,-0.572,-2.094}, k = "solida" },
	ArbustoA = { f = "Arbustos", c = "02-arbustos-e-flores", e = 1.6, t = {4.556,3.148,3.567}, o = {-0.357,-1.294,-0.084}, k = "nenhuma" },
	ArbustoB = { f = "Arbustos", c = "02-arbustos-e-flores", e = 1.6, t = {3.577,3.344,3.227}, o = {-0.091,-1.392,-0.032}, k = "nenhuma" },
	ArbustoC = { f = "Arbustos", c = "02-arbustos-e-flores", e = 1.6, t = {3.755,2.915,3.132}, o = {0.142,-1.177,-0.189}, k = "nenhuma" },
	ArbustoD = { f = "Arbustos", c = "02-arbustos-e-flores", e = 1.6, t = {4.239,1.174,4.486}, o = {-0.041,-0.307,-0.014}, k = "nenhuma" },
	ArbustoE = { f = "Arbustos", c = "02-arbustos-e-flores", e = 1.6, t = {8.083,3.182,3.048}, o = {-0.233,-1.311,0.134}, k = "nenhuma" },
	ArcoNatural = { f = "Penhascos", c = "05-rochas", e = 1.6, t = {27.486,19.696,8.583}, o = {-0.12,-8.648,-0.376}, k = "solida" },
	BetulaA = { f = "Betulas", c = "01-arvores", e = 2.4, t = {6.905,17.784,4.314}, o = {-0.039,-8.484,-0.006}, k = "tronco", col = {0.257,0.383,0.189,6} },
	BetulaB = { f = "Betulas", c = "01-arvores", e = 2.4, t = {10.901,15.909,4.405}, o = {-0.236,-7.509,-0.066}, k = "tronco", col = {-0.089,0.103,0.624,6} },
	BetulaC = { f = "Betulas", c = "01-arvores", e = 2.4, t = {8.46,13.207,4.376}, o = {-2.906,-6.199,0.252}, k = "tronco", col = {-2.81,0.525,0.527,5.377} },
	BordoA = { f = "Bordos", c = "01-arvores", e = 2.1, t = {13.695,11.193,6.231}, o = {0.024,-5.171,0.086}, k = "tronco", col = {0.119,0.059,0.545,4.522} },
	BordoB = { f = "Bordos", c = "01-arvores", e = 2.1, t = {9.189,14.476,5.318}, o = {-0.519,-6.818,-0.02}, k = "tronco", col = {-0.707,-0.139,0.51,5.904} },
	BordoC = { f = "Bordos", c = "01-arvores", e = 2.1, t = {8.989,7.813,5.04}, o = {-0.137,-3.497,0.055}, k = "tronco", col = {0.033,0.072,0.348,3.11} },
	CarvalhoA = { f = "Carvalhos", c = "01-arvores", e = 2.2, t = {15.772,12.514,11.415}, o = {0.157,-5.808,0.651}, k = "tronco", col = {0.137,0.716,0.641,5.067} },
	CarvalhoB = { f = "Carvalhos", c = "01-arvores", e = 2.2, t = {11.417,15.432,8.613}, o = {0.001,-7.264,0.54}, k = "tronco", col = {0.138,0.451,0.568,6} },
	CarvalhoC = { f = "Carvalhos", c = "01-arvores", e = 2.2, t = {7.919,9.002,5.32}, o = {-0.117,-4.092,0.286}, k = "tronco", col = {-0.137,0.243,0.317,3.609} },
	CarvalhoD = { f = "Carvalhos", c = "01-arvores", e = 2.2, t = {14.007,12.094,7.092}, o = {-1.736,-5.406,0.243}, k = "tronco", col = {-2.57,0.323,0.744,4.81} },
	CogumeloA = { f = "Cogumelos", c = "03-cogumelos-e-fantasia", e = 1.5, t = {3.283,3.519,2.893}, o = {-0.014,-1.579,0}, k = "nenhuma" },
	CogumeloB = { f = "Cogumelos", c = "03-cogumelos-e-fantasia", e = 1.5, t = {3.8,2.31,2.45}, o = {0.169,-1.008,-0.129}, k = "nenhuma" },
	CogumeloBola = { f = "Cogumelos", c = "03-cogumelos-e-fantasia", e = 1.5, t = {2.991,1.604,2.223}, o = {-0.168,-0.646,-0.313}, k = "nenhuma" },
	CogumeloC = { f = "Cogumelos", c = "03-cogumelos-e-fantasia", e = 1.5, t = {2.632,2.407,2.605}, o = {-0.125,-1.089,-0.02}, k = "nenhuma" },
	CogumeloD = { f = "Cogumelos", c = "03-cogumelos-e-fantasia", e = 1.5, t = {2.628,4.837,2.213}, o = {0.052,-2.325,-0.116}, k = "nenhuma" },
	CogumeloGigante = { f = "Cogumelos", c = "03-cogumelos-e-fantasia", e = 1.5, t = {6.917,7.919,6.881}, o = {-0.622,-3.508,-0.051}, k = "solida" },
	CogumeloLume = { f = "PlantasLuminosas", c = "04-luminosas", e = 1.3, t = {3.59,3.503,2.733}, o = {0.167,-1.619,-0.022}, k = "nenhuma" },
	CogumeloLumeLuz = { f = "PlantasLuminosas", c = "04-luminosas", e = 1.3, t = {3.479,2.767,2.673}, o = {0.159,-2.022,-0.028}, k = "nenhuma", neon = "#7fe6e0" },
	CogumeloParede = { f = "Cogumelos", c = "03-cogumelos-e-fantasia", e = 1.5, t = {3.704,2.42,1.27}, o = {-0.051,-1.643,-0.302}, k = "nenhuma" },
	ColunaDeCaverna = { f = "Cavernas", c = "08-cavernas", e = 1.8, t = {5.629,14.252,5.393}, o = {-0.122,-6.626,0.251}, k = "solida" },
	CoralEstrela = { f = "PlantasLuminosas", c = "04-luminosas", e = 1.3, t = {3.107,2.843,1.783}, o = {0.03,-1.144,0}, k = "nenhuma" },
	CoralEstrelaLuz = { f = "PlantasLuminosas", c = "04-luminosas", e = 1.3, t = {3.251,2.169,1.888}, o = {0.027,-1.774,0.001}, k = "nenhuma", neon = "#7fe6e0" },
	CordaoLume = { f = "PlantasLuminosas", c = "04-luminosas", e = 1.3, t = {1.516,3.921,1.017}, o = {-0.006,1.91,-0.009}, k = "nenhuma" },
	CordaoLumeLuz = { f = "PlantasLuminosas", c = "04-luminosas", e = 1.3, t = {1.144,2.73,0.685}, o = {0.086,2.965,0.013}, k = "nenhuma", neon = "#7fe6e0" },
	CortinaDePedra = { f = "Cavernas", c = "08-cavernas", e = 1.8, t = {8.343,5.461,2.989}, o = {-0.005,2.483,0.002}, k = "solida" },
	CristalCiano = { f = "Cavernas", c = "08-cavernas", e = 1.8, t = {5.207,6.131,4.064}, o = {0.346,-2.715,-0.022}, k = "solida" },
	CristalCianoLuz = { f = "Cavernas", c = "08-cavernas", e = 1.8, t = {3.3,1.039,1.29}, o = {0.029,-0.814,-0.925}, k = "nenhuma", neon = "#7fe6e0" },
	CristalLilas = { f = "Cavernas", c = "08-cavernas", e = 1.8, t = {5.099,3.845,4.742}, o = {0.134,-1.622,0.112}, k = "solida" },
	CristalLilasLuz = { f = "Cavernas", c = "08-cavernas", e = 1.8, t = {3.017,0.969,2.976}, o = {0,-1.716,-0.01}, k = "nenhuma", neon = "#c3a8ff" },
	EscadariaDagua = { f = "PedrasDeCachoeira", c = "09-cachoeiras", e = 1.8, t = {14.018,9.482,12.689}, o = {-0.01,-3.941,0.072}, k = "solida" },
	EstalactiteA = { f = "Cavernas", c = "08-cavernas", e = 1.8, t = {6.061,6.942,4.5}, o = {-0.005,3.129,0.028}, k = "solida" },
	EstalactiteB = { f = "Cavernas", c = "08-cavernas", e = 1.8, t = {4.691,9.934,4.176}, o = {0.21,4.633,0.279}, k = "solida" },
	EstalagmiteA = { f = "Cavernas", c = "08-cavernas", e = 1.8, t = {5.52,5.6,4.056}, o = {-0.236,-2.3,-0.109}, k = "solida" },
	EstalagmiteB = { f = "Cavernas", c = "08-cavernas", e = 1.8, t = {3.927,6.195,4.118}, o = {0.087,-2.698,-0.277}, k = "solida" },
	FetoArvore = { f = "Samambaias", c = "02-arbustos-e-flores", e = 1.5, t = {7.827,8.135,8.668}, o = {-0.673,-3.806,-0.111}, k = "tronco", col = {-0.794,-0.207,0.422,3.307} },
	FlorA = { f = "Flores", c = "02-arbustos-e-flores", e = 1.3, t = {2.535,4.114,2.465}, o = {0.105,-1.996,-0.042}, k = "nenhuma" },
	FlorB = { f = "Flores", c = "02-arbustos-e-flores", e = 1.3, t = {2.126,4.388,2.304}, o = {-0.033,-2.133,-0.005}, k = "nenhuma" },
	FlorC = { f = "Flores", c = "02-arbustos-e-flores", e = 1.3, t = {2.998,2.444,2.713}, o = {0.007,-1.163,0.049}, k = "nenhuma" },
	FlorD = { f = "Flores", c = "02-arbustos-e-flores", e = 1.3, t = {2.824,3.846,2.968}, o = {-0.011,-1.858,-0.037}, k = "nenhuma" },
	FlorE = { f = "Flores", c = "02-arbustos-e-flores", e = 1.3, t = {3.876,3.42,3.788}, o = {0.113,-1.606,0.183}, k = "nenhuma" },
	FlorF = { f = "Flores", c = "02-arbustos-e-flores", e = 1.3, t = {2.973,0.915,3.306}, o = {0.028,-0.401,-0.077}, k = "nenhuma" },
	FlorLua = { f = "PlantasLuminosas", c = "04-luminosas", e = 1.3, t = {4.997,1.957,4.562}, o = {-0.078,-0.405,-0.093}, k = "nenhuma" },
	FlorLuaLuz = { f = "PlantasLuminosas", c = "04-luminosas", e = 1.3, t = {0.741,0.9,0.722}, o = {0,-0.87,-0.019}, k = "nenhuma", neon = "#c3a8ff" },
	GalhosA = { f = "Troncos", c = "06-troncos-e-raizes", e = 2.0, t = {5.496,0.884,3.49}, o = {-0.213,-0.322,-0.556}, k = "nenhuma" },
	GalhosB = { f = "Troncos", c = "06-troncos-e-raizes", e = 2.0, t = {6.108,1.811,3.594}, o = {0.001,-0.755,0.171}, k = "nenhuma" },
	IrisDeMargem = { f = "PlantasAquaticas", c = "07-agua-e-margem", e = 1.6, t = {4.982,4.582,1.366}, o = {-0.033,-2.057,-0.322}, k = "nenhuma" },
	Junco = { f = "PlantasAquaticas", c = "07-agua-e-margem", e = 1.6, t = {2.108,3.675,2.25}, o = {-0.327,-1.71,-0.11}, k = "nenhuma" },
	LabioDeQueda = { f = "PedrasDeCachoeira", c = "09-cachoeiras", e = 1.8, t = {18.35,13.158,9.891}, o = {-0.25,-5.579,-0.199}, k = "solida" },
	LanternaDeBrejo = { f = "PlantasLuminosas", c = "04-luminosas", e = 1.3, t = {2.767,3.229,2.231}, o = {-0.051,-1.545,0.113}, k = "nenhuma" },
	LanternaDeBrejoLuz = { f = "PlantasLuminosas", c = "04-luminosas", e = 1.3, t = {2.279,1.661,1.975}, o = {-0.015,-1.559,0.173}, k = "nenhuma", neon = "#7fe6e0" },
	LinguaDeVeado = { f = "Samambaias", c = "02-arbustos-e-flores", e = 1.5, t = {3.67,2.202,3.046}, o = {-0.123,-1.039,-0.105}, k = "nenhuma" },
	LunariaA = { f = "Lunarias", c = "01-arvores", e = 2.2, t = {11.825,12.928,7.888}, o = {0.453,-5.803,0.969}, k = "tronco", col = {0.481,1.058,0.547,5.152} },
	LunariaALuz = { f = "Lunarias", c = "01-arvores", e = 2.2, t = {8.877,3.267,5.738}, o = {-0.087,-5.877,0.821}, k = "nenhuma", neon = "#7fe6e0" },
	LunariaB = { f = "Lunarias", c = "01-arvores", e = 2.2, t = {7.006,10.459,5.104}, o = {-0.288,-4.816,-0.146}, k = "tronco", col = {-0.291,-0.25,0.394,4.219} },
	LunariaBLuz = { f = "Lunarias", c = "01-arvores", e = 2.2, t = {6.128,3.742,1.97}, o = {-0.563,-5.323,-0.376}, k = "nenhuma", neon = "#7fe6e0" },
	LunariaC = { f = "Lunarias", c = "01-arvores", e = 2.2, t = {5.526,5.928,4.021}, o = {-0.014,-2.64,-0.225}, k = "tronco", col = {-0.03,-0.219,0.114,2.354} },
	LunariaCLuz = { f = "Lunarias", c = "01-arvores", e = 2.2, t = {3.404,2.949,2.398}, o = {-0.17,-2.281,0.21}, k = "nenhuma", neon = "#7fe6e0" },
	Ninfeia = { f = "PlantasAquaticas", c = "07-agua-e-margem", e = 1.6, t = {4.024,0.585,3.819}, o = {-0.065,-0.222,0.11}, k = "nenhuma" },
	ParedeMolhada = { f = "PedrasDeCachoeira", c = "09-cachoeiras", e = 1.8, t = {12.583,15.088,6.526}, o = {-0.791,-6.644,-0.066}, k = "solida" },
	PedraDaQueda = { f = "PedrasDeCachoeira", c = "09-cachoeiras", e = 1.8, t = {6.773,9.228,5.569}, o = {-0.189,-3.914,-0.238}, k = "solida" },
	PedrasDeMargem = { f = "PlantasAquaticas", c = "07-agua-e-margem", e = 1.6, t = {7.852,1.785,4.624}, o = {-0.33,-0.442,0.214}, k = "solida" },
	PenhascoA = { f = "Penhascos", c = "05-rochas", e = 1.6, t = {24.007,23.297,11.593}, o = {-0.043,-10.449,-0.574}, k = "solida" },
	PenhascoB = { f = "Penhascos", c = "05-rochas", e = 1.6, t = {13.099,25.523,10.555}, o = {-0.463,-11.562,-0.042}, k = "solida" },
	PenhascoD = { f = "Penhascos", c = "05-rochas", e = 1.6, t = {20.28,14.587,9.846}, o = {-0.825,-6.093,0.012}, k = "solida" },
	PinheiroA = { f = "Pinheiros", c = "01-arvores", e = 2.6, t = {5.927,19.726,5.799}, o = {-0.18,-9.447,-0.122}, k = "tronco", col = {-0.166,-0.171,1.255,6} },
	PinheiroB = { f = "Pinheiros", c = "01-arvores", e = 2.6, t = {8.111,14.346,8.628}, o = {0.133,-6.737,0.043}, k = "tronco", col = {-0.043,0.067,0.904,5.842} },
	PinheiroC = { f = "Pinheiros", c = "01-arvores", e = 2.6, t = {7.474,14.736,4.708}, o = {-1.577,-6.942,-0.038}, k = "tronco", col = {-2.038,0.23,0.603,6} },
	PinheiroD = { f = "Pinheiros", c = "01-arvores", e = 2.6, t = {3.542,7.118,3.964}, o = {0.075,-3.351,-0.026}, k = "tronco", col = {0.112,-0.057,0.449,2.902} },
	PlantaEspiral = { f = "PlantasFantasia", c = "03-cogumelos-e-fantasia", e = 1.5, t = {3.449,5.171,2.744}, o = {-0.272,-2.465,-0.081}, k = "nenhuma" },
	PlantaGuardaSol = { f = "PlantasFantasia", c = "03-cogumelos-e-fantasia", e = 1.5, t = {3.615,6.1,3.696}, o = {-0.214,-2.87,0.028}, k = "nenhuma" },
	PlantaHarpa = { f = "PlantasFantasia", c = "03-cogumelos-e-fantasia", e = 1.5, t = {4.724,5.945,3.217}, o = {0.154,-2.617,-0.199}, k = "nenhuma" },
	PlantaJarra = { f = "PlantasFantasia", c = "03-cogumelos-e-fantasia", e = 1.5, t = {4.375,3.73,4.307}, o = {0.188,-1.689,-0.212}, k = "nenhuma" },
	PlantaLeque = { f = "PlantasFantasia", c = "03-cogumelos-e-fantasia", e = 1.5, t = {6.986,4.416,2.337}, o = {0,-1.858,-0.7}, k = "nenhuma" },
	RaizArco = { f = "RaizesExpostas", c = "06-troncos-e-raizes", e = 1.8, t = {15.131,9.588,4.432}, o = {-0.142,-3.331,0.035}, k = "solida" },
	RaizBarranco = { f = "RaizesExpostas", c = "06-troncos-e-raizes", e = 1.8, t = {8.942,6.254,5.552}, o = {-0,-2.727,0.617}, k = "solida" },
	RaizGarra = { f = "RaizesExpostas", c = "06-troncos-e-raizes", e = 1.8, t = {8.472,8.228,6.752}, o = {0.248,-3.614,-0.106}, k = "solida" },
	RaizJoelho = { f = "RaizesExpostas", c = "06-troncos-e-raizes", e = 1.8, t = {5.631,4.182,3.114}, o = {0.553,-1.319,-0.675}, k = "solida" },
	RaizPendente = { f = "Cavernas", c = "08-cavernas", e = 1.8, t = {3.943,6.868,2.913}, o = {0.028,3.296,-0.103}, k = "nenhuma" },
	RaizRasteira = { f = "RaizesExpostas", c = "06-troncos-e-raizes", e = 1.8, t = {10.588,1.807,5.131}, o = {-0.03,-0.24,0.666}, k = "solida" },
	RelvaA = { f = "Relvas", c = "02-arbustos-e-flores", e = 1.3, t = {2.103,1.374,1.852}, o = {-0.242,-0.559,0.124}, k = "nenhuma" },
	RelvaB = { f = "Relvas", c = "02-arbustos-e-flores", e = 1.3, t = {3.132,2.599,3.758}, o = {-0.231,-1.178,-0.087}, k = "nenhuma" },
	RelvaC = { f = "Relvas", c = "02-arbustos-e-flores", e = 1.3, t = {2.545,5.167,1.986}, o = {-0.417,-2.483,-0.075}, k = "nenhuma" },
	RelvaD = { f = "Relvas", c = "02-arbustos-e-flores", e = 1.3, t = {3.102,4.985,2.657}, o = {-0.232,-2.383,-0.045}, k = "nenhuma" },
	RelvaE = { f = "Relvas", c = "02-arbustos-e-flores", e = 1.3, t = {6.704,1.919,1.874}, o = {0,-0.843,0.041}, k = "nenhuma" },
	RochaA = { f = "Rochas", c = "05-rochas", e = 1.8, t = {9.093,6.004,5.24}, o = {0.843,-2.052,0.004}, k = "solida" },
	RochaB = { f = "Rochas", c = "05-rochas", e = 1.8, t = {6.661,9.24,3.699}, o = {0.268,-4.02,-0.376}, k = "solida" },
	RochaC = { f = "Rochas", c = "05-rochas", e = 1.8, t = {5.42,7.093,4.21}, o = {0.429,-2.796,0.018}, k = "solida" },
	RochaD = { f = "Rochas", c = "05-rochas", e = 1.8, t = {8.459,5.899,5.202}, o = {-0.028,-1.9,-0.177}, k = "solida" },
	RochaE = { f = "Rochas", c = "05-rochas", e = 1.8, t = {6.762,2.613,5.177}, o = {-0.13,-0.956,-0.004}, k = "solida" },
	RochaF = { f = "Rochas", c = "05-rochas", e = 1.8, t = {4.594,0.832,5.137}, o = {-0.035,-0.256,0.028}, k = "solida" },
	SalgueiroA = { f = "Salgueiros", c = "01-arvores", e = 2.4, t = {12.13,11.872,9.408}, o = {-0.018,-5.486,1.307}, k = "tronco", col = {-0.163,1.354,0.635,4.797} },
	SalgueiroB = { f = "Salgueiros", c = "01-arvores", e = 2.4, t = {13.444,9.759,7.158}, o = {-2.142,-4.443,0.535}, k = "tronco", col = {-3.139,1.064,0.434,3.915} },
	SalgueiroC = { f = "Salgueiros", c = "01-arvores", e = 2.4, t = {5.181,7.981,5.262}, o = {0.059,-3.582,0.024}, k = "tronco", col = {0.058,-0.051,0.358,3.18} },
	SamambaiaA = { f = "Samambaias", c = "02-arbustos-e-flores", e = 1.5, t = {5.489,2.836,5.328}, o = {-0.202,-0.887,0.272}, k = "nenhuma" },
	SamambaiaB = { f = "Samambaias", c = "02-arbustos-e-flores", e = 1.5, t = {4.844,1.945,4.639}, o = {0.086,-0.899,-0.156}, k = "nenhuma" },
	SamambaiaPendente = { f = "Samambaias", c = "02-arbustos-e-flores", e = 1.5, t = {3.008,3.586,1.714}, o = {-0.017,-1.487,-0.221}, k = "nenhuma" },
	SecaA = { f = "ArvoresSecas", c = "01-arvores", e = 2.3, t = {5.627,10.827,5.091}, o = {-0.041,-4.957,-0.544}, k = "tronco", col = {-0.023,-0.368,0.674,4.356} },
	SecaB = { f = "ArvoresSecas", c = "01-arvores", e = 2.3, t = {7.362,10.843,5.138}, o = {-0.228,-4.977,0.395}, k = "tronco", col = {-0.327,0.395,0.606,4.367} },
	SecaC = { f = "ArvoresSecas", c = "01-arvores", e = 2.3, t = {10.616,10.473,5.621}, o = {-0.991,-4.793,-0.11}, k = "tronco", col = {-2.423,0.094,0.652,4.212} },
	SinoLumeB = { f = "PlantasLuminosas", c = "04-luminosas", e = 1.3, t = {3.659,3.317,3.151}, o = {0.073,-1.599,0.004}, k = "nenhuma" },
	SinoLumeBLuz = { f = "PlantasLuminosas", c = "04-luminosas", e = 1.3, t = {2.296,1.78,1.923}, o = {-0.208,-1.144,0.17}, k = "nenhuma", neon = "#7fe6e0" },
	Taboa = { f = "PlantasAquaticas", c = "07-agua-e-margem", e = 1.6, t = {3.243,6.7,3.001}, o = {0.171,-3.218,0.257}, k = "nenhuma" },
	TapeteDeEstrelas = { f = "PlantasLuminosas", c = "04-luminosas", e = 1.3, t = {4.879,0.94,4.589}, o = {0.042,-0.41,-0.039}, k = "nenhuma" },
	TapeteDeEstrelasLuz = { f = "PlantasLuminosas", c = "04-luminosas", e = 1.3, t = {2.87,0.553,2.396}, o = {-0.034,-0.806,-0.01}, k = "nenhuma", neon = "#c3a8ff" },
	TocoA = { f = "Troncos", c = "06-troncos-e-raizes", e = 2.0, t = {4.494,5.093,6.681}, o = {-0.044,-2.197,0.062}, k = "solida" },
	TocoB = { f = "Troncos", c = "06-troncos-e-raizes", e = 2.0, t = {6.295,4.198,5.227}, o = {-0.224,-1.749,-0.178}, k = "solida" },
	TrevoA = { f = "Relvas", c = "02-arbustos-e-flores", e = 1.3, t = {2.97,0.876,2.717}, o = {0.02,-0.378,0.003}, k = "nenhuma" },
	TroncoA = { f = "Troncos", c = "06-troncos-e-raizes", e = 2.0, t = {11.048,4.535,4.86}, o = {-0.365,-1.817,0.086}, k = "solida" },
	TroncoB = { f = "Troncos", c = "06-troncos-e-raizes", e = 2.0, t = {10.082,2.476,3.371}, o = {0.229,-0.838,0.297}, k = "solida" },
	TroncoC = { f = "Troncos", c = "06-troncos-e-raizes", e = 2.0, t = {12.135,4.608,2.154}, o = {0.263,-1.804,-0.07}, k = "solida" },
	VitoriaRegia = { f = "PlantasAquaticas", c = "07-agua-e-margem", e = 1.6, t = {7.021,0.648,5.888}, o = {0.055,-0.254,0.193}, k = "nenhuma" },
}
local SS = game:GetService("ServerStorage")
local function pasta(pai, nome) local p = pai:FindFirstChild(nome) if not p then p = Instance.new("Folder") p.Name = nome p.Parent = pai end return p end
local function v3(t) return Vector3.new(t[1], t[2], t[3]) end
local function limpo(n) return (n:gsub("%.%d+$", ""):gsub("_[Nn]ode$", ""):gsub("_[Mm]esh$", "")) end
local raiz, achadas, feitas = pasta(SS, "Natureza"), {}, 0
for _, p in workspace:GetDescendants() do
	if p:IsA("MeshPart") then local n = if PECAS[p.Name] then p.Name else limpo(p.Name); if not PECAS[n] and p.Parent then n = limpo(p.Parent.Name) end; if PECAS[n] and not achadas[n] then achadas[n] = p end end
end
for nome, d in PECAS do
	local origem = achadas[nome]
	if d.neon or not origem then continue end
	local cat = pasta(raiz, d.c); local velho = cat:FindFirstChild(nome); if velho then velho:Destroy() end
	local m = Instance.new("Model"); m.Name = nome; m:SetAttribute("Familia", d.f); m:SetAttribute("Colisao", d.k)
	for _, n in { nome, nome .. "Luz" } do
		local q, o = PECAS[n], achadas[n]; if not q or not o then continue end
		local p = o:Clone(); p.Name = n; p.Size = v3(q.t) * q.e; p.Anchored = true; p.PivotOffset = CFrame.new(v3(q.o) * q.e); p.CFrame = CFrame.new(-v3(q.o) * q.e)
		p.CanCollide = q.k == "solida"; p.CanTouch = false; p.CanQuery = q.k ~= "nenhuma"; p.CastShadow = not q.neon and q.t[2] * q.e > 2.5
		if q.neon then for _, s in p:GetChildren() do if s:IsA("SurfaceAppearance") then s:Destroy() end end; p.Material = Enum.Material.Neon; local c = Color3.fromHex(q.neon); p.Color = Color3.new(c.R * .62, c.G * .62, c.B * .62) end
		p.Parent = m; if n == nome then m.PrimaryPart = p end
		if q.col then
			local r, h = q.col[3] * q.e, q.col[4] * q.e; local c = Instance.new("Part"); c.Name = "Colisao"; c.Shape = Enum.PartType.Cylinder; c.Size = Vector3.new(h, r * 2, r * 2); c.Transparency = 1; c.Anchored = true; c.CanTouch = false; c.CastShadow = false
			c.CFrame = CFrame.new((q.col[1] - q.o[1]) * q.e, h / 2, (q.col[2] - q.o[3]) * q.e) * CFrame.Angles(0, 0, math.rad(90)); c.Parent = m
		end
	end
	m.Parent = cat; feitas += 1
end
local faltam = {}; for n, d in PECAS do if not d.neon and not achadas[n] then table.insert(faltam, n) end end
print(("Natureza: %d pecas prontas em ServerStorage.Natureza; %d ainda nao importadas."):format(feitas, #faltam)); if #faltam > 0 then table.sort(faltam); print("Faltam: " .. table.concat(faltam, ", ")) end
return feitas
