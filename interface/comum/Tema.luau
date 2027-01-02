--!nonstrict
-- Cores, letra, tempos e sons da interface. Tudo que e visual sai daqui.
local function hex(h: string) return Color3.fromHex(h) end
local Tema = {}
Tema.cor = {
	pedra = hex("#3a3650"), pedraClara = hex("#565070"), pedraFunda = hex("#221d33"), noite = hex("#120d1c"), bronze = hex("#b07a45"), ouro = hex("#f0bd62"), pergaminho = hex("#ecdfc0"), pergaminhoEscuro = hex("#d2bd90"),
	tinta = hex("#2e2133"), tintaFraca = hex("#5f4a52"), claro = hex("#fbf0da"), claroFraco = hex("#cfc5dd"), ciano = hex("#67e0e0"), vinho = hex("#7c2e33"),
	vida = hex("#e2463c"), rastro = hex("#ffd9a0"), estamina = hex("#7cc74c"), cansado = hex("#d9a441"), fama = hex("#f0b43c"), erro = hex("#ff9c8a"), certo = hex("#a5e07c"), branco = hex("#ffffff"),
}
Tema.fonte = Font.fromEnum(Enum.Font.DenkOne)
Tema.letra = { titulo = 40, sub = 30, corpo = 25, pequeno = 21, mini = 18 }
Tema.tempo = .18                      -- entradas e saidas
Tema.movimento = true                 -- "reduzir movimento" desliga
Tema.fundo = .22                      -- transparencia dos paineis do HUD (ajustavel)
Tema.sons = {                         -- sons que ja vem com o Roblox; troque pelos do jogo quando existirem
	clique = { "rbxasset://sounds/button.wav", .35, 1.15 }, abrir = { "rbxasset://sounds/swordslash.wav", .16, .72 }, fechar = { "rbxasset://sounds/swordslash.wav", .12, .95 },
	pronto = { "rbxasset://sounds/electronicpingshort.wav", .22, 1.25 }, aviso = { "rbxasset://sounds/electronicpingshort.wav", .30, .9 }, erro = { "rbxasset://sounds/uuhhh.mp3", 0, 1 }, equipar = { "rbxasset://sounds/unsheath.wav", .35, 1 },
}
function Tema.toca(_nome: string) end       -- o cliente troca por uma funcao de verdade
return Tema
