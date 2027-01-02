--!nocheck
-- Recebe do jogador qual animacao ele fez, confere e repassa aos outros. Limite de pedidos e nomes conferidos: nada aqui da dano nem muda a velocidade.
local Players, RS = game:GetService("Players"), game:GetService("ReplicatedStorage"); local Raiz = RS:WaitForChild("GladiatorAnimacoes"); local Rede = Raiz:WaitForChild("Rede"); local Arsenal = require(script.Parent:WaitForChild("Arsenal"))
local LIVRE = { equipar = true, guardar = true, pesado = true, contra = true, inspecionar = true, disparar = true, recarregar = true, mirar_entra = true }; local ESTADO = { defesa = "Defesa", mira = "Mira", alerta = "Alerta" }; local CHEIO, VOLTA = 30, 14; local balde = setmetatable({}, { __mode = "k" })
Rede.Acao.OnServerEvent:Connect(function(p, tipo, a, b)
	local t = os.clock(); local q = balde[p]; if not q then q = { n = CHEIO, t = t }; balde[p] = q end; q.n = math.min(CHEIO, q.n + (t - q.t) * VOLTA); q.t = t; if q.n < 1 then return end; q.n -= 1
	local c = p.Character; local h = c and c:FindFirstChildOfClass("Humanoid"); if not h or h.Health <= 0 or type(tipo) ~= "string" then return end; local arma = c:GetAttribute("Arma"); if not arma then return end
	if tipo == "acao" then if type(a) ~= "string" or not (LIVRE[a] or string.match(a, "^leve[1-5]$")) then return end; if a ~= "equipar" and not c:GetAttribute("Sacada") then return end; Arsenal.toca(c, a, arma)
	elseif tipo == "estado" then local n = type(a) == "string" and ESTADO[a]; if n and type(b) == "boolean" then c:SetAttribute(n, b) end
	elseif tipo == "mira" then if type(a) == "number" and a == a then c:SetAttribute("Altura", math.clamp(math.round(a * 50) / 50, -1.2, 1.2)) end end
end)
local function entra(p) local function nasce(c) Arsenal.nasceu(p, c) end; p.CharacterAdded:Connect(nasce); if p.Character then nasce(p.Character) end end
Players.PlayerAdded:Connect(entra); for _, p in Players:GetPlayers() do task.spawn(entra, p) end
