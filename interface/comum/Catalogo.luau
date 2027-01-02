--!nonstrict
-- Tudo que existe no jogo: raridades, categorias, itens, pets, habilidades e patentes. Os numeros sao de demonstracao ate a etapa de combate.
local hex = Color3.fromHex
local C = {}
C.DEMONSTRACAO = true                 -- true: cada jogador recebe o kit de demonstracao (nao e salvo). false: comeca vazio
C.raridades = {                       -- cor: moldura | tinta: texto sobre pergaminho | clara: texto sobre pedra
	{ id = "Comum", nome = "Comum", cor = hex("#8f8a9e"), tinta = hex("#4d4760"), clara = hex("#d5cfe2") },
	{ id = "Incomum", nome = "Incomum", cor = hex("#5f9f4c"), tinta = hex("#2c5a1f"), clara = hex("#a5e08c") },
	{ id = "Raro", nome = "Raro", cor = hex("#3f7fc4"), tinta = hex("#1f4f86"), clara = hex("#9ccbff") },
	{ id = "Epico", nome = "Épico", cor = hex("#8a50c8"), tinta = hex("#5d2a96"), clara = hex("#d7b0ff") },
	{ id = "Lendario", nome = "Lendário", cor = hex("#dd9422"), tinta = hex("#7d4700"), clara = hex("#ffcf70") },
	{ id = "Mitico", nome = "Mítico", cor = hex("#c93a3f"), tinta = hex("#96212a"), clara = hex("#ffab9f") },
	{ id = "Ancestral", nome = "Ancestral", cor = hex("#1f9a92"), tinta = hex("#0d5b56"), clara = hex("#8ceee2") },
	{ id = "Divino", nome = "Divino", cor = hex("#f0d98c"), tinta = hex("#6b5108"), clara = hex("#fff2bf") },
}
C.raridade = {}; for i, r in C.raridades do r.ordem = i; C.raridade[r.id] = r end
C.categorias = {
	{ id = "Armas", nome = "Armas" }, { id = "Armaduras", nome = "Armaduras" }, { id = "Escudos", nome = "Escudos" }, { id = "Acessorios", nome = "Acessórios" }, { id = "Artefatos", nome = "Artefatos" }, { id = "Perks", nome = "Perks" },
	{ id = "Poderes", nome = "Poderes" }, { id = "Pets", nome = "Pets" }, { id = "Minerios", nome = "Minérios" }, { id = "Materiais", nome = "Materiais" }, { id = "Receitas", nome = "Receitas" }, { id = "Consumiveis", nome = "Consumíveis" },
}
C.categoria = {}; for i, c in C.categorias do c.ordem = i; C.categoria[c.id] = c end
C.atributos = { { "dano", "Dano" }, { "defesa", "Defesa" }, { "vida", "Vida" }, { "estamina", "Estamina" }, { "velocidade", "Velocidade" }, { "critico", "Crítico", "%" }, { "alcance", "Alcance" } }
-- espacos do personagem. aceita = tipo de item que entra ali
C.espacos = {
	{ id = "capacete", nome = "Capacete", aceita = "capacete" }, { id = "peitoral", nome = "Peitoral", aceita = "peitoral" }, { id = "luvas", nome = "Braçadeiras", aceita = "luvas" }, { id = "pernas", nome = "Grevas", aceita = "pernas" }, { id = "capa", nome = "Manto", aceita = "capa" },
	{ id = "arma", nome = "Arma", aceita = "arma" }, { id = "escudo", nome = "Escudo", aceita = "escudo" }, { id = "anel", nome = "Anel", aceita = "anel" }, { id = "amuleto", nome = "Amuleto", aceita = "amuleto" },
	{ id = "artefato1", nome = "Artefato 1", aceita = "artefato" }, { id = "artefato2", nome = "Artefato 2", aceita = "artefato" }, { id = "artefato3", nome = "Artefato 3", aceita = "artefato" }, { id = "perk1", nome = "Perk 1", aceita = "perk" }, { id = "perk2", nome = "Perk 2", aceita = "perk" },
}
C.espaco = {}; for i, e in C.espacos do e.ordem = i; C.espaco[e.id] = e end
local A, R = "arsenal", "reliquias"
C.itens = {
	{ id = "GladioRecruta", nome = "Gládio do Recruta", cat = "Armas", rar = "Comum", tipo = "arma", folha = A, atr = { dano = 12, velocidade = 8, critico = 3 }, texto = "Curto, torto e confiável. Todo nome gravado na Arena começou com um destes." },
	{ id = "MachadoCrescente", nome = "Machado Crescente", cat = "Armas", rar = "Raro", tipo = "arma", folha = A, atr = { dano = 26, velocidade = 4, critico = 6 }, texto = "Forjado em Ironhold na noite em que a lua apareceu partida." },
	{ id = "KatanaLunar", nome = "Katana Lunar", cat = "Armas", rar = "Epico", tipo = "arma", folha = A, atr = { dano = 31, velocidade = 10, critico = 14 }, texto = "O fio só aparece inteiro sob luar. De dia, parece cega." },
	{ id = "LancaTempestade", nome = "Lança da Tempestade", cat = "Armas", rar = "Lendario", tipo = "arma", folha = A, atr = { dano = 38, velocidade = 7, alcance = 9 }, texto = "Aponta sozinha para a nuvem mais próxima." },
	{ id = "MarteloColosso", nome = "Martelo do Colosso", cat = "Armas", rar = "Mitico", tipo = "arma", folha = A, atr = { dano = 55, velocidade = 2, vida = 40 }, texto = "Um pedaço do punho do Colosso. Ainda está quente por dentro." },
	{ id = "ArcoEspiritual", nome = "Arco Espiritual", cat = "Armas", rar = "Ancestral", tipo = "arma", folha = A, atr = { dano = 44, alcance = 16, critico = 12 }, texto = "Galhada de um cervo que escolheu virar arco." },
	{ id = "LaminaPrimeiro", nome = "Lâmina do Primeiro Gladiador", cat = "Armas", rar = "Divino", tipo = "arma", folha = A, atr = { dano = 68, velocidade = 9, critico = 18 }, texto = "Ninguém lembra o nome de quem a empunhou. A lâmina lembra." },
	{ id = "EscudoStonehaven", nome = "Escudo de Stonehaven", cat = "Escudos", rar = "Incomum", tipo = "escudo", folha = A, atr = { defesa = 14, vida = 10 }, texto = "Tábuas de barco, umbo de ferro e muita teimosia." },
	{ id = "EscudoDraconico", nome = "Escudo Dracônico", cat = "Escudos", rar = "Epico", tipo = "escudo", folha = A, atr = { defesa = 33, vida = 35 }, texto = "O olho no centro acompanha quem ataca primeiro." },
	{ id = "ElmoGladiador", nome = "Elmo do Gladiador", cat = "Armaduras", rar = "Raro", tipo = "capacete", folha = A, atr = { defesa = 16, vida = 15 }, texto = "A crista vermelha é para a última fileira também enxergar você." },
	{ id = "PeitoralBronze", nome = "Peitoral de Bronze", cat = "Armaduras", rar = "Incomum", tipo = "peitoral", folha = A, atr = { defesa = 20, velocidade = -1 }, texto = "Músculos de bronze, para os dias em que os seus faltarem." },
	{ id = "BracadeirasCouro", nome = "Braçadeiras de Couro", cat = "Armaduras", rar = "Comum", tipo = "luvas", folha = A, atr = { defesa = 5, velocidade = 1 }, texto = "Três fivelas. Uma delas sempre solta." },
	{ id = "GrevasFerro", nome = "Grevas de Ferro", cat = "Armaduras", rar = "Raro", tipo = "pernas", folha = A, atr = { defesa = 15, estamina = -5 }, texto = "Pesadas na subida, ótimas para ficar de pé." },
	{ id = "MantoBrumas", nome = "Manto das Brumas", cat = "Armaduras", rar = "Epico", tipo = "capa", folha = A, atr = { defesa = 8, estamina = 25, velocidade = 2 }, texto = "Costurado com a neblina do Lago das Brumas." },
	{ id = "AnelCobre", nome = "Anel de Cobre", cat = "Acessorios", rar = "Comum", tipo = "anel", folha = A, atr = { critico = 2 }, texto = "Deixa o dedo verde e a mão mais firme." },
	{ id = "AmuletoLunar", nome = "Amuleto Lunar", cat = "Acessorios", rar = "Lendario", tipo = "amuleto", folha = A, atr = { vida = 30, estamina = 30, critico = 8 }, texto = "A gota brilha mais quando o perigo está atrás de você." },
	{ id = "CoracaoDraconico", nome = "Coração Dracônico", cat = "Artefatos", rar = "Mitico", tipo = "artefato", folha = R, atr = { vida = 80, dano = 10 }, texto = "Bate uma vez por minuto. Conte com ele." },
	{ id = "AmpulhetaEter", nome = "Ampulheta do Éter", cat = "Artefatos", rar = "Ancestral", tipo = "artefato", folha = R, atr = { estamina = 45, velocidade = 3 }, texto = "A areia sobe. Ninguém em Eldoria quis explicar." },
	{ id = "PlumaCelestial", nome = "Pluma Celestial", cat = "Artefatos", rar = "Divino", tipo = "artefato", folha = R, atr = { velocidade = 5, critico = 15 }, texto = "Caiu há cem anos e ainda não tocou o chão." },
	{ id = "PerkDuelista", nome = "Duelista", cat = "Perks", rar = "Raro", tipo = "perk", folha = R, atr = { dano = 6, critico = 5 }, texto = "Um contra um, o golpe sai mais certo." },
	{ id = "PerkResistencia", nome = "Última Resistência", cat = "Perks", rar = "Epico", tipo = "perk", folha = R, atr = { vida = 25, defesa = 10 }, texto = "Quanto menos vida sobra, mais difícil é tirar o resto." },
	{ id = "CorteFlamejante", nome = "Corte Flamejante", cat = "Poderes", rar = "Raro", tipo = "poder", folha = R, recarga = 6, custo = 15, texto = "Um arco de fogo na ponta da lâmina." },
	{ id = "PrisaoGlacial", nome = "Prisão Glacial", cat = "Poderes", rar = "Epico", tipo = "poder", folha = R, recarga = 14, custo = 30, texto = "Fecha um anel de gelo em volta do alvo." },
	{ id = "InvestidaEletrica", nome = "Investida Elétrica", cat = "Poderes", rar = "Raro", tipo = "poder", folha = R, recarga = 9, custo = 25, texto = "Atravessa a arena antes do trovão." },
	{ id = "BarreiraCelestial", nome = "Barreira Celestial", cat = "Poderes", rar = "Lendario", tipo = "poder", folha = R, recarga = 24, custo = 35, texto = "Asas de luz que aguentam um golpe inteiro." },
	{ id = "MinerioFerro", nome = "Minério de Ferro", cat = "Minerios", rar = "Comum", folha = R, pilha = true, texto = "A base de quase tudo que corta ou protege." },
	{ id = "CristalArcano", nome = "Cristal Arcano", cat = "Minerios", rar = "Epico", folha = R, pilha = true, texto = "Zumbe baixinho perto de quem usa poderes." },
	{ id = "CogumeloCobre", nome = "Cogumelo Cobre", cat = "Materiais", rar = "Incomum", folha = R, pilha = true, texto = "Nasce em círculo na Mata dos Cogumelos. Não pise no meio." },
	{ id = "FolhaAncestral", nome = "Folha Ancestral", cat = "Materiais", rar = "Raro", folha = R, pilha = true, texto = "A árvore-mãe de Eldoria só solta folhas para quem pede." },
	{ id = "ReceitaMithril", nome = "Receita: Espada de Mithril", cat = "Receitas", rar = "Lendario", folha = R, texto = "Falta a última linha. O ferreiro diz que sabe de cor." },
	{ id = "PocaoVida", nome = "Poção de Vida", cat = "Consumiveis", rar = "Comum", tipo = "consumivel", folha = R, pilha = true, usa = { vida = 40 }, recarga = 8, texto = "Recupera 40 de vida. Gosto de ferrugem e morango." },
	{ id = "PocaoFolego", nome = "Poção de Fôlego", cat = "Consumiveis", rar = "Incomum", tipo = "consumivel", folha = R, pilha = true, usa = { estamina = 60 }, recarga = 8, texto = "Recupera 60 de estamina. Arde, mas você corre." },
}
C.item = {}; for i, t in C.itens do t.ordem = i; C.item[t.id] = t end
C.pets = {
	{ id = "FenrirEspiritual", nome = "Fenrir Espiritual", rar = "Lendario", elemento = "Gelo", efeito = "+8% de dano em alvos com pouca vida", texto = "Uiva só quando você vence." },
	{ id = "FenixCarmesim", nome = "Fênix Carmesim", rar = "Mitico", elemento = "Fogo", efeito = "Recupera 2 de vida por segundo fora de combate", texto = "Já morreu nove vezes. Ficou convencida." },
	{ id = "RaposaVazio", nome = "Raposa do Vazio", rar = "Epico", elemento = "Sombra", efeito = "+6% de chance de crítico", texto = "Some quando você olha de canto." },
	{ id = "DragaoCelestial", nome = "Dragão Celestial", rar = "Divino", elemento = "Céu", efeito = "+12% de força dos poderes", texto = "Pequeno por enquanto." },
	{ id = "TartarugaCristal", nome = "Tartaruga de Cristal", rar = "Raro", elemento = "Terra", efeito = "+10 de defesa", texto = "Carrega um jardim e não cobra frete." },
	{ id = "CorujaTempestade", nome = "Coruja da Tempestade", rar = "Epico", elemento = "Raio", efeito = "-8% de recarga dos poderes", texto = "Julga você em silêncio." },
	{ id = "TigreEspectral", nome = "Tigre Espectral", rar = "Lendario", elemento = "Espírito", efeito = "+5% de velocidade", texto = "As listras acendem quando ele corre." },
	{ id = "CervoAncestral", nome = "Cervo Ancestral", rar = "Ancestral", elemento = "Natureza", efeito = "+20 de estamina máxima", texto = "Floresce no inverno, por teimosia." },
}
C.pet = {}; for i, p in C.pets do p.ordem = i; p.folha = "espiritos"; C.pet[p.id] = p end
C.patentes = {
	{ id = "Recruta", nome = "Recruta", fama = 0 }, { id = "Combatente", nome = "Combatente", fama = 100 }, { id = "Gladiador", nome = "Gladiador", fama = 300 }, { id = "Veterano", nome = "Veterano", fama = 700 },
	{ id = "Campeao", nome = "Campeão", fama = 1500 }, { id = "MestreDaArena", nome = "Mestre da Arena", fama = 3000 }, { id = "GladiadorLendario", nome = "Gladiador Lendário", fama = 6000 }, { id = "Imortal", nome = "Imortal", fama = 12000 },
}
function C.patenteDe(fama: number) local p, i = C.patentes[1], 1; for k, q in C.patentes do if fama >= q.fama then p, i = q, k end end; return p, C.patentes[i + 1], i end
C.lugares = { { nome = "Arena", x = 0, z = 0, raio = 280, arena = true }, { nome = "Valdora", x = 350, z = 1150, raio = 210 }, { nome = "Silverbrook", x = -950, z = 880, raio = 210 }, { nome = "Ironhold", x = 450, z = -1180, raio = 200 }, { nome = "Stonehaven", x = 1250, z = -350, raio = 200 }, { nome = "Eldoria", x = -1150, z = -650, raio = 200 }, { nome = "Ravenwood", x = 1150, z = 650, raio = 200 } }
C.LADO = 4096                         -- tamanho do mapa em studs
function C.lugarEm(x: number, z: number) local m, d = nil, 1e9; for _, l in C.lugares do local q = math.sqrt((x - l.x) ^ 2 + (z - l.z) ^ 2); if q < l.raio * 1.35 and q < d then m, d = l, q end end; return m end
-- kit de demonstracao: { item, quantidade, favorito }
C.kit = { { "GladioRecruta", 1 }, { "MachadoCrescente", 1 }, { "KatanaLunar", 1, true }, { "LancaTempestade", 1 }, { "MarteloColosso", 1 }, { "ArcoEspiritual", 1 }, { "LaminaPrimeiro", 1, true }, { "EscudoStonehaven", 1 }, { "EscudoDraconico", 1 }, { "ElmoGladiador", 1 }, { "PeitoralBronze", 1 }, { "BracadeirasCouro", 1 }, { "GrevasFerro", 1 }, { "MantoBrumas", 1 }, { "AnelCobre", 1 }, { "AmuletoLunar", 1 }, { "CoracaoDraconico", 1 }, { "AmpulhetaEter", 1 }, { "PlumaCelestial", 1 }, { "PerkDuelista", 1 }, { "PerkResistencia", 1 }, { "CorteFlamejante", 1 }, { "PrisaoGlacial", 1 }, { "InvestidaEletrica", 1 }, { "BarreiraCelestial", 1 }, { "MinerioFerro", 48 }, { "CristalArcano", 7 }, { "CogumeloCobre", 23 }, { "FolhaAncestral", 5 }, { "ReceitaMithril", 1 }, { "PocaoVida", 12 }, { "PocaoFolego", 8 } }
C.kitPets = { "FenrirEspiritual", "RaposaVazio", "TartarugaCristal", "CorujaTempestade", "FenixCarmesim", "CervoAncestral" }
C.kitEquipado = { capacete = "ElmoGladiador", peitoral = "PeitoralBronze", arma = "KatanaLunar", escudo = "EscudoStonehaven", anel = "AnelCobre", artefato1 = "CoracaoDraconico", perk1 = "PerkDuelista" }
C.ajustes = {                         -- padrao de tudo que o jogador pode mudar
	modo = "Equilibrado", grama = "Media", sombras = true, particulas = true, efeitos = true, tamanho = 100, transparencia = 22, reduzir = false,
	geral = 80, musica = 60, ambiente = 70, sfx = 80, interface = 70, sensibilidade = 100, correr = "Segurar", tamanhoBotoes = 100, ladoAtalhos = "Centro",
}
C.teclas = { { "correr", "Correr", "LeftShift" }, { "hab1", "Habilidade 1", "Q" }, { "hab2", "Habilidade 2", "R" }, { "hab3", "Habilidade 3", "F" }, { "hab4", "Habilidade 4", "G" }, { "ata1", "Acesso rápido 1", "One" }, { "ata2", "Acesso rápido 2", "Two" }, { "ata3", "Acesso rápido 3", "Three" }, { "ata4", "Acesso rápido 4", "Four" }, { "Inventario", "Inventário", "I" }, { "Equipamento", "Equipamento", "C" }, { "Pets", "Pets", "P" }, { "Arena", "Arena", "L" }, { "Mapa", "Mapa", "M" }, { "Ajustes", "Ajustes", "O" } }
C.controle = { correr = "ButtonL3", hab1 = "ButtonY", hab2 = "ButtonB", hab3 = "ButtonL1", hab4 = "ButtonR1", ata1 = "DPadUp", ata2 = "DPadRight", ata3 = "DPadDown", ata4 = "DPadLeft", Menu = "ButtonSelect" }
return C
