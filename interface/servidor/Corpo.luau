--!nonstrict
-- Poe no corpo do personagem o que o perfil diz que esta em uso. Quem veste, tira e anima e o GladiatorArsenal (etapa das animacoes).
-- Sem as animacoes instaladas, coloca so o modelo. Sem os modelos, o resto da interface continua funcionando.
local RS, SS, SSS = game:GetService("ReplicatedStorage"), game:GetService("ServerStorage"), game:GetService("ServerScriptService"); local Catalogo = require(RS:WaitForChild("GladiatorInterface").Catalogo)
local Co = {}; local achado
local function modulo(pai, ...) local o = pai; for _, n in { ... } do o = o and o:FindFirstChild(n) end; if not o then return nil end; local ok, m = pcall(require, o); return if ok then m else nil end
local function simples()      -- so o encaixe: aparece no corpo, sem animacao
	local E = modulo(RS, "GladiatorEquipamentos", "Encaixe"); if not E then return nil end
	return { tem = function(c) local r = {}; for _, m in c:GetChildren() do local id = m:GetAttribute("Equipamento"); if id then r[id] = m end end; return r end, tirar = function(c, id) E.tirar(c, id); return true end, equipar = function(c, id) local ok = pcall(E.usar, c, id); if ok then return true end; return false, "Este equipamento ainda não foi importado." end }
end
function Co.arsenal() if not achado then achado = modulo(SSS, "GladiatorArsenal", "Arsenal") or simples() end; return achado end
-- A vitrine da interface precisa enxergar os modelos: o servidor deixa uma copia em ReplicatedStorage
function Co.prepara() if RS:FindFirstChild("Equipamentos") then return end; local o = SS:FindFirstChild("Equipamentos"); if o then local n = o:Clone(); n.Parent = RS end end
local function inteiro(c) local h = c and c.Parent and c:FindFirstChildOfClass("Humanoid"); return h ~= nil and h.Health > 0 end
local VEZ = { arma = 1, escudo = 2 }      -- arma antes do escudo, para o escudo achar a outra mao livre; a roupa vem por ultimo
function Co.arruma(p, d, calado: boolean?)
	local A, c = Co.arsenal(), p.Character; if not A or not inteiro(c) then return nil end; local quer, L = {}, {}; for _, uid in d.equipado do local v = d.itens[uid]; local t = v and Catalogo.item[v.id]; if t and t.classe then quer[t.id] = t; table.insert(L, t) end end
	local tem = {}; for id, m in A.tem(c) do if not m:GetAttribute("Saindo") then tem[id] = true end end; for id in tem do if not quer[id] then A.tirar(c, id, { calado = calado }) end end
	table.sort(L, function(a, b) local x, y = VEZ[a.tipo] or 3, VEZ[b.tipo] or 3; if x ~= y then return x < y end; return a.ordem < b.ordem end); local aviso; for _, t in L do if not tem[t.id] then local ok, m = A.equipar(c, t.id, { calado = calado }); if not ok and m then aviso = m end end end; return aviso
end
function Co.nasce(p, d) local c = p.Character; if not c then return end; if not c:WaitForChild("Humanoid", 10) then return end; c:WaitForChild("RightHand", 3); if p.Character == c then Co.arruma(p, d, true) end end
return Co
