--!nonstrict
-- O que cada jogador tem. So o servidor escreve aqui; o cliente recebe copias.
local RS, DSS, Players = game:GetService("ReplicatedStorage"), game:GetService("DataStoreService"), game:GetService("Players"); local Raiz = RS:WaitForChild("GladiatorInterface"); local Catalogo = require(Raiz.Catalogo); local Rede = Raiz.Rede
local P = { de = {} }; local loja; pcall(function() loja = DSS:GetDataStore("Perfil_v1") end); local SALVA = { "fama", "vitorias", "derrotas", "sequencia", "melhorSequencia", "ajustes", "teclas" }
local function inteiro(v) return if type(v) == "number" and v == v and v >= 0 and v < 2 ^ 40 then math.floor(v) else 0 end
-- Ajustes vindos do jogador: so chaves conhecidas, do tipo certo e dentro do limite
local OPC = { modo = { Leve = 1, Equilibrado = 1, Bonito = 1, Personalizado = 1 }, grama = { Curta = 1, Media = 1, Longa = 1 }, correr = { Segurar = 1, Alternar = 1 }, ladoAtalhos = { Esquerda = 1, Centro = 1, Direita = 1 } }; local LIM = { tamanho = { 80, 120 }, transparencia = { 0, 70 }, sensibilidade = { 20, 200 }, tamanhoBotoes = { 86, 125 } }
function P.limpaAjustes(t) local r = {}; if type(t) ~= "table" then return r end; for k, p in Catalogo.ajustes do local v = t[k]; if v == nil or type(v) ~= type(p) then continue end; if OPC[k] then if OPC[k][v] then r[k] = v end elseif type(p) == "number" then if v == v then local l = LIM[k] or { 0, 100 }; r[k] = math.clamp(math.round(v), l[1], l[2]) end else r[k] = v end end; return r end
local VALE = {}; for _, k in Enum.KeyCode:GetEnumItems() do VALE[k.Name] = true end
function P.limpaTeclas(t) local r = {}; if type(t) ~= "table" then return r end; for _, c in Catalogo.teclas do local v = t[c[1]]; if type(v) == "string" and #v < 24 and VALE[v] then r[c[1]] = v end end; return r end
function P.novo(salvo)
	local s = if type(salvo) == "table" then salvo else {}; local d: any = { moedas = 0, itens = {}, equipado = {}, atalhos = { "", "", "", "" }, habilidades = { "", "", "", "" }, pets = {}, petAtivo = "", ajustes = P.limpaAjustes(s.ajustes), teclas = P.limpaTeclas(s.teclas) }; for _, k in { "fama", "vitorias", "derrotas", "sequencia", "melhorSequencia" } do d[k] = inteiro(s[k]) end
	if Catalogo.DEMONSTRACAO then      -- kit de demonstracao: some quando os sistemas de verdade entrarem
		local uid = {}; for i, q in Catalogo.kit do local u = string.format("demo%02d", i); uid[q[1]] = u; d.itens[u] = { id = q[1], n = q[2], favorito = q[3] == true, bloqueado = false, nivel = 0 } end; for e, id in Catalogo.kitEquipado do d.equipado[e] = uid[id] end; for _, id in Catalogo.kitPets do d.pets[id] = { favorito = false } end; d.moedas = 2450; d.atalhos = { uid.KatanaLunar, uid.LancaTempestade, uid.PocaoVida, uid.PocaoFolego }; d.habilidades = { "CorteFlamejante", "PrisaoGlacial", "InvestidaEletrica", "BarreiraCelestial" }; d.petAtivo = "FenrirEspiritual"
		-- a arrumacao dos espacos e guardada, os itens nao
		if type(s.demo) == "table" then for i = 1, 4 do local a = type(s.demo.a) == "table" and s.demo.a[i]; if a == "" or (type(a) == "string" and d.itens[a]) then d.atalhos[i] = a end; local h = type(s.demo.h) == "table" and s.demo.h[i]; if h == "" or (type(h) == "string" and Catalogo.item[h] and Catalogo.item[h].tipo == "poder") then d.habilidades[i] = h end end end
	end
	return d
end
function P.envia(p, ...) local d = P.de[p]; if not d then return end; local r, n = {}, select("#", ...); if n == 0 then r = d.dados else for _, k in { ... } do r[k] = d.dados[k] end end; Rede.Estado:FireClient(p, r) end
function P.suja(p) local d = P.de[p]; if d then d.sujo = true end end
local function chave(p) return "u" .. p.UserId end
function P.carrega(p) if P.de[p] then return P.de[p] end; local salvo, ok = nil, loja ~= nil; if loja then for t = 1, 3 do ok, salvo = pcall(loja.GetAsync, loja, chave(p)); if ok then break end; task.wait(t) end end; if not p.Parent then return nil end; if P.de[p] then return P.de[p] end; P.de[p] = { dados = P.novo(if ok then salvo else nil), salva = ok, sujo = false, espera = {} }; return P.de[p] end
-- So grava se a leitura deu certo, para nunca apagar um perfil bom com um vazio
function P.salva(p) local d = P.de[p]; if not d or not d.salva or not d.sujo then return end; d.sujo = false; local r: any = {}; for _, k in SALVA do r[k] = d.dados[k] end; r.demo = { a = d.dados.atalhos, h = d.dados.habilidades }; local ok = pcall(loja.SetAsync, loja, chave(p), r); if not ok then d.sujo = true end; return ok end
function P.solta(p) P.salva(p); P.de[p] = nil end
return P
