--!nocheck
-- Servidor: coloca e tira equipamento do corpo e diz a todos qual animacao tocar. E por aqui que a interface equipa.
--   local Arsenal = require(game.ServerScriptService.GladiatorArsenal.Arsenal)
--   Arsenal.equipar(personagem, "MarteloColosso")     arma nas costas ou na cintura, e o personagem saca     { calado = true } coloca sem animacao
--   Arsenal.tirar(personagem, "MarteloColosso")       sem nome, tira tudo
--   Arsenal.toca(personagem, "bloqueio")              para o combate usar depois: reacao ao defender um golpe
local RS, CS, Players = game:GetService("ReplicatedStorage"), game:GetService("CollectionService"), game:GetService("Players"); local Raiz = RS:WaitForChild("GladiatorAnimacoes"); local Indice = require(Raiz.Indice)
local A = { TAG = "Gladiador", kit = setmetatable({}, { __mode = "k" }) }; local conta = 0; local TRONCO = { UpperTorso = Vector3.new(1.943, 1.698, 1.004), LowerTorso = Vector3.new(1.991, .401, 1.004) }
local function encaixe() return require(RS:WaitForChild("GladiatorEquipamentos"):WaitForChild("Encaixe")) end
function A.tipo(id) local i = type(id) == "string" and Indice[id]; if not i then return nil end; return if i.cat == 20 then "escudo" elseif i.cat >= 21 then "veste" else "arma" end
local function clipe(id, nome) local i = Indice[id]; for _, c in i and i.clipes or {} do if c[1] == nome then return c end end; return nil end; A.clipe = clipe
local function modelo(c, id) for _, m in c:GetChildren() do if m:GetAttribute("Equipamento") == id then return m end end; return nil end
function A.tem(c) local r = {}; for _, m in c:GetChildren() do local id = m:GetAttribute("Equipamento"); if id then r[id] = m end end; return r end
local function guarda(c, id, m)      -- deixa a arma presa nas costas ou na cintura
	local d = require(Raiz.Dados[id]); for _, h in d.mao do local p = m:FindFirstChild(h.peca); local w = p and p:FindFirstChild("Encaixe"); local t = h.coldre and c:FindFirstChild(h.coldre[1]); if w and t then local v = h.coldre[2]; local z = t.Size / TRONCO[h.coldre[1]]; w.Part0 = t; w.C0 = CFrame.new(v[1] * z.X, v[2] * z.Y, v[3] * z.Z, v[4], v[5], v[6], v[7], v[8], v[9], v[10], v[11], v[12]) end end
end
function A.toca(c, nome, id) id = id or c:GetAttribute("Arma"); local q = clipe(id, nome); if not q then return false end; conta += 1; local n = `{nome}|{id}|{conta}`; c:SetAttribute("Acao", n); if nome == "equipar" then c:SetAttribute("Sacada", true) elseif nome == "guardar" then task.delay(q[2], function() if c.Parent and c:GetAttribute("Acao") == n then c:SetAttribute("Sacada", false) end end) end; return true, q[2] end
local function lembra(c, id, v) local p = Players:GetPlayerFromCharacter(c); if p then A.kit[p] = A.kit[p] or {}; A.kit[p][id] = v end end
local function apaga(c, id, espera) local m = modelo(c, id); if not m then return end; m:SetAttribute("Saindo", true); m:SetAttribute("Equipamento", nil); if espera and espera > 0 then task.delay(espera, function() m:Destroy() end) else m:Destroy() end end
function A.tirar(c, id, op)
	if not id then for x in A.tem(c) do A.tirar(c, x, op) end; return true end; local m = modelo(c, id); if not m then return false, "Este equipamento não está no corpo." end; local calado = op and op.calado; lembra(c, id, nil); local t = A.tipo(id)
	if t == "veste" then local q = if calado then nil else clipe(id, "tirar"); if q then A.toca(c, "tirar", id) end; m:SetAttribute("Saindo", true); task.delay(if q then q[2] else 0, function() if m.Parent and m:GetAttribute("Saindo") then m:Destroy() end end); return true end
	if c:GetAttribute("Escudo") == id then c:SetAttribute("Escudo", nil); m:Destroy(); return true end; local sacada = c:GetAttribute("Sacada"); c:SetAttribute("Sacada", false); c:SetAttribute("Defesa", false); c:SetAttribute("Mira", false); c:SetAttribute("Arma", nil); m:Destroy(); local outro = c:GetAttribute("Escudo"); if outro then c:SetAttribute("Escudo", nil); c:SetAttribute("Arma", outro); c:SetAttribute("Sacada", sacada) end; return true
end
-- manopla e garra ocupam as maos: nao combinam com bracadeiras
local function briga(a, b) local x, y = Indice[a].cat, Indice[b].cat; return (x == 25 and (y == 17 or y == 18)) or (y == 25 and (x == 17 or x == 18)) end
function A.equipar(c, id, op)
	local t = A.tipo(id); if not t then return false, "Equipamento desconhecido." end; local h = c:FindFirstChildOfClass("Humanoid"); if not h or h.Health <= 0 then return false, "Espere voltar para a arena." end; if modelo(c, id) and not modelo(c, id):GetAttribute("Saindo") then return true end
	local calado = op and op.calado; local i = Indice[id]; local quieto = { calado = true }; for x in A.tem(c) do if briga(id, x) or (t == "veste" and A.tipo(x) == "veste" and Indice[x].cat == i.cat) then A.tirar(c, x, quieto) end end; local arma = c:GetAttribute("Arma"); local segunda = false
	if t == "arma" then if arma and A.tipo(arma) == "escudo" and i.uma then c:SetAttribute("Escudo", arma); c:SetAttribute("Arma", nil) else if arma then c:SetAttribute("Sacada", false); A.tirar(c, arma, quieto) end; local e = c:GetAttribute("Escudo"); if e and not i.uma then A.tirar(c, e, quieto) end end
	elseif t == "escudo" then local e = c:GetAttribute("Escudo"); if e then A.tirar(c, e, quieto) end; if arma and A.tipo(arma) == "arma" and Indice[arma].uma then segunda = true elseif arma then A.tirar(c, arma, quieto) end end
	local ok, m = pcall(encaixe().usar, c, id); if not ok then return false, "Este equipamento ainda não foi importado." end; if t ~= "veste" then guarda(c, id, m) end; lembra(c, id, true); CS:AddTag(c, A.TAG)
	if t == "veste" then if not calado then A.toca(c, "vestir", id) end elseif segunda then c:SetAttribute("Escudo", id) else c:SetAttribute("Sacada", false); c:SetAttribute("Defesa", false); c:SetAttribute("Mira", false); c:SetAttribute("Arma", id); if not calado then A.toca(c, "equipar", id) end end; return true
end
function A.nasceu(p, c) local k = A.kit[p]; if not k then return end; local L = {}; for id in k do table.insert(L, id) end; table.sort(L, function(a, b) return (A.tipo(a) == "escudo" and 1 or 0) < (A.tipo(b) == "escudo" and 1 or 0) end); c:WaitForChild("Humanoid", 10); c:WaitForChild("RightHand", 3); for _, id in L do A.equipar(c, id, { calado = true }) end end
return A
