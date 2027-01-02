--!nocheck
-- Fotos de estados especiais, usando o jogo de verdade dentro do simulador. Uso: lune run cenas.luau <cena>
local P = require("./palco"); local proc = require("@lune/process"); local S, D = P.S, P.S.D; local Enum = require("@lune/roblox").Enum
local function joga(ap, op) op = op or {}; op.aparelho = ap; local I = P.monta(op); I.menu.fecha(); S.passa(.5); return I end
local function ranking() for i, v in { 212, 187, 164, 151, 139, 122, 98, 91, 77, 64, 52, 41, 33, 27, 18, 9 } do S.lojas.Arena_vitorias_v1 = S.lojas.Arena_vitorias_v1 or {}; S.lojas.Arena_fama_v1 = S.lojas.Arena_fama_v1 or {}; S.lojas.Arena_vitorias_v1[tostring(100 + i)] = tostring(v); S.lojas.Arena_fama_v1[tostring(100 + i)] = tostring(v * 31) end; P.srvMod("Arena").esquece() end
local function prompt(tipo) local q = P.acha(S.env.workspace, "VerClassificacao"); S.sinal(S.servico("ProximityPromptService"), "PromptShown"):_dispara(q, Enum.ProximityPromptInputType[tipo]); S.passa(.4) end
local function combate(I, celular) P.tecla("Q"); S.passa(1.3); P.tecla("F"); S.passa(.2); S.eu.Character.Humanoid.Health = 64; P.tecla("Three"); S.eu.Character.Humanoid.Health = 58; I.ctx.avisa("Minério recebido", "Minério de Ferro x3", "item", { "reliquias", "MinerioFerro" }); S.passa(.5); if not celular then I.ctx.avisa("Vitória na Arena", "Sequência de 1. Você tem 25 de fama.", "fama", { "categorias", "Fama" }); S.passa(.35) end end
local C = {}
for _, ap in { "pc", "deitado", "emPe", "tablet", "pequeno" } do
	C[ap .. "-combate"] = function() local I = joga(ap); prompt(if ap == "pc" then "Keyboard" else "Touch"); combate(I, ap ~= "pc"); return "campo-norte" end
	C[ap .. "-perigo"] = function() joga(ap); S.eu.Character.Humanoid.Health = 14; P.srvMod("Corrida").de[S.eu].v = 9; S.passa(.55); return "campo-norte" end
	C[ap .. "-patente"] = function() local I = joga(ap); local A = P.srvMod("Arena"); for _ = 1, 4 do A.registrar(S.eu, true); S.passa(.1) end; S.passa(.9); return "campo-norte" end
	C[ap .. "-ranking"] = function() local I = joga(ap); ranking(); for _ = 1, 3 do P.srvMod("Arena").registrar(S.eu, true) end; S.passa(16); P.srvMod("Arena").esquece(); I.abre("Arena", "ranking"); S.passa(1); return "campo-norte" end
	C[ap .. "-erro"] = function() local I = joga(ap); S.semServidor = true; I.abre("Arena", "ranking"); S.passa(.9); return "campo-norte" end
	C[ap .. "-controles"] = function() local I = joga(ap); I.abre("Ajustes"); S.passa(.4); I.janelas.Ajustes.aoAbrir("controles"); S.passa(.3); return "campo-norte" end
	C[ap .. "-audio"] = function() local I = joga(ap); I.abre("Ajustes"); S.passa(.4); I.janelas.Ajustes.aoAbrir("audio"); S.passa(.3); return "campo-norte" end
	C[ap .. "-interface"] = function() local I = joga(ap); I.abre("Ajustes"); S.passa(.4); I.janelas.Ajustes.aoAbrir("interface"); S.passa(.3); return "campo-norte" end
	C[ap .. "-confirma"] = function() local I = joga(ap); I.abre("Ajustes"); S.passa(.4); S.env.task.spawn(function() I.ctx.confirma("Voltar ao padrão?", "Todos os seus ajustes e teclas voltam ao começo.", "Voltar ao padrão", "Cancelar") end); S.passa(.5); return "campo-norte" end
	C[ap .. "-vazio"] = function() local I = joga(ap, { vazio = true }); I.abre("Inventario"); S.passa(.6); return "campo-norte" end
	C[ap .. "-semImagem"] = function() local I = joga(ap, { semImagens = true }); I.abre("Inventario"); S.passa(.6); return "campo-norte" end
	C[ap .. "-botoesGrandes"] = function() local I = joga(ap); I.ctx.ajusta("tamanhoBotoes", 125); I.ctx.ajusta("ladoAtalhos", "Esquerda"); S.passa(.3); return "campo-norte" end
	C[ap .. "-creditos"] = function() local I = P.monta({ aparelho = ap }); P.clica(I.menu.botoes[3].raiz); S.passa(.3); return "mirante" end
end
local fundo = C[proc.args[1]](); P.foto(proc.args[1], fundo); print("ok")
