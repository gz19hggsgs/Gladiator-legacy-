--!nonstrict
-- Fama, vitorias, patentes e classificacao. Arena.registrar e para o sistema de PvP (etapa futura) chamar no servidor: nenhum pedido do cliente chega aqui.
local DSS, Players, UserService = game:GetService("DataStoreService"), game:GetService("Players"), game:GetService("UserService"); local RS = game:GetService("ReplicatedStorage"); local Raiz = RS:WaitForChild("GladiatorInterface"); local Catalogo = require(Raiz.Catalogo); local Perfil = require(script.Parent.Perfil)
local A = { GANHA = 25, PERDE = 10, LINHAS = 50 }; local lojas, cache, nomes, lendo = {}, {}, {}, {}; for _, k in { "vitorias", "fama" } do pcall(function() lojas[k] = DSS:GetOrderedDataStore("Arena_" .. k .. "_v1") end) end
local function grava(p, k, v) local l = lojas[k]; if l then task.spawn(function() pcall(l.SetAsync, l, tostring(p.UserId), math.floor(v)) end) end end
function A.registrar(p: Player, venceu: boolean)
	local q = Perfil.de[p]; if not q then return false end; local d = q.dados; local _, _, antes = Catalogo.patenteDe(d.fama); if venceu then d.vitorias += 1; d.sequencia += 1; d.melhorSequencia = math.max(d.melhorSequencia, d.sequencia); d.fama += A.GANHA + math.min(d.sequencia - 1, 5) * 5 else d.derrotas += 1; d.sequencia = 0; d.fama = math.max(0, d.fama - A.PERDE) end
	Perfil.suja(p); Perfil.envia(p, "fama", "vitorias", "derrotas", "sequencia", "melhorSequencia"); grava(p, "vitorias", d.vitorias); grava(p, "fama", d.fama); local pt, _, i = Catalogo.patenteDe(d.fama); if i > antes then Raiz.Rede.Aviso:FireClient(p, { patente = i }) else Raiz.Rede.Aviso:FireClient(p, { titulo = if venceu then "Vitória na Arena" else "Derrota na Arena", texto = if venceu then `Sequência de {d.sequencia}. Você tem {d.fama} de fama.` else `Você ficou com {d.fama} de fama.`, tipo = "fama", figura = { "categorias", "Fama" } }) end; return true
end
local function le(k) local l = lojas[k]; if not l then error("sem DataStore") end; local r = {}; for i, q in l:GetSortedAsync(false, A.LINHAS):GetCurrentPage() do local id = tonumber(q.key); if id then table.insert(r, { id = id, valor = q.value, pos = i }) end end; return r end
local function poeNomes(L) local falta = {}; for _, q in L do if not nomes[q.id] then table.insert(falta, q.id) end end; if #falta > 0 then pcall(function() for _, u in UserService:GetUserInfosByUserIdsAsync(falta) do nomes[u.Id] = u.DisplayName end end) end; for _, q in L do q.nome = nomes[q.id] or `Gladiador {q.id}` end end
function A.ranking(p, k)
	if k ~= "vitorias" and k ~= "fama" then return false, "Classificação desconhecida." end; local c = cache[k]
	if not c or os.clock() - c.t > 45 then while lendo[k] do task.wait(.1) end; c = cache[k]; if not c or os.clock() - c.t > 45 then lendo[k] = true; local ok, L = pcall(le, k); local famas = {}; if ok then poeNomes(L); if k == "fama" then for _, q in L do q.fama = q.valor end else local o2, F = pcall(le, "fama"); if o2 then for _, q in F do famas[q.id] = q.valor end end; for _, q in L do q.fama = famas[q.id] or 0 end end; c = { t = os.clock(), L = L }; cache[k] = c end; lendo[k] = nil; if not ok then return false, "A classificação não respondeu." end end end
	local minha = 0; for _, q in c.L do if q.id == p.UserId then minha = q.pos end end; return true, c.L, minha
end
function A.esquece() table.clear(cache) end
return A
