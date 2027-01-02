--!nocheck
-- Encaixa equipamento no corpo, so a aparencia: sem dano, sem habilidade. Use no servidor ou na barra de comandos.
--   local Encaixe = require(game.ReplicatedStorage.GladiatorEquipamentos.Encaixe)
--   Encaixe.segurar(personagem, "KatanaLunar")     arma na mao certa (par, escudo e livro ja sabem a deles)
--   Encaixe.segurar(personagem, "EscudoDraconico", "pronto")     besta e escudo na posicao de braco levantado (as outras armas ignoram)
--   Encaixe.vestir(personagem, "ElmoGladiador")    armadura, manopla e garra, parte por parte do corpo
--   Encaixe.tirar(personagem, "ElmoGladiador")     sem nome, tira tudo
local E = {}
local GARRA = CFrame.new(0, -.15, 0) * CFrame.Angles(math.rad(-90), 0, 0)      -- igual ao RightGripAttachment do Roblox: +Y para a frente, -Z para o chao
-- corpo R6: cada pedaco de armadura vai para o braco, a perna ou o tronco inteiro. { parte, centro em y, escala em y }
local R6 = { Head = { "Head", 0, 1 }, UpperTorso = { "Torso", .19, .953 }, LowerTorso = { "Torso", -.81, .953 } }
for _, l in { "Left", "Right" } do R6[l .. "UpperArm"] = { l .. " Arm", .40, .965 }; R6[l .. "LowerArm"] = { l .. " Arm", -.208, .965 }; R6[l .. "Hand"] = { l .. " Arm", -.849, .965 }; R6[l .. "UpperLeg"] = { l .. " Leg", .434, .833 }; R6[l .. "LowerLeg"] = { l .. " Leg", -.285, .833 }; R6[l .. "Foot"] = { l .. " Leg", -.87, .833 } end
local BASE = { Head = { 1.2, 1.2, 1.2 }, UpperTorso = { 1.943, 1.698, 1.004 }, LowerTorso = { 1.991, .401, 1.004 }, UpperArm = { 1.001, 1.242, 1.002 }, LowerArm = { 1.001, 1.118, 1.002 }, Hand = { .984, .316, 1.028 }, UpperLeg = { .993, 1.363, .973 }, LowerLeg = { .993, 1.301, .973 }, Foot = { 1.009, .312, 1.001 } }
E.R6, E.BASE, E.GARRA = R6, BASE, GARRA
local function pasta() local r = game:GetService("ServerStorage"):FindFirstChild("Equipamentos"); return r or game:GetService("ReplicatedStorage"):FindFirstChild("Equipamentos") end
function E.achar(id) if typeof(id) == "Instance" then return id end; local r = pasta(); local m = r and r:FindFirstChild(id, true); assert(m and m:IsA("Model"), "Nao achei o equipamento " .. tostring(id) .. " em ServerStorage.Equipamentos"); return m end
local function solta(m) for _, p in m:GetDescendants() do if p:IsA("BasePart") then p.Anchored = false; p.CanCollide = false; p.CanTouch = false; p.CanQuery = false; p.Massless = true end end end
local function solda(a, b, c0, c1) local w = Instance.new("Weld"); w.Name = "Encaixe"; w.Part0 = a; w.Part1 = b; w.C0 = c0; w.C1 = c1; w.Parent = b; b.CFrame = a.CFrame * c0 * c1:Inverse(); return w end
local function mao(c, lado) local m = c:FindFirstChild(lado .. "Hand"); if m then local a = m:FindFirstChild(lado .. "GripAttachment"); return m, a and a.CFrame or GARRA, math.clamp(m.Size.X / .984, .6, 1.8) end; m = c:FindFirstChild(lado .. " Arm"); if m then local a = m:FindFirstChild(lado .. "GripAttachment"); return m, a and a.CFrame or CFrame.new(0, -1, 0) * CFrame.Angles(math.rad(-90), 0, 0), 1 end end
local function arruma(m)         -- depois de mover a peca principal, as soltas (corda, flecha, aneis) acompanham pelas juntas
	for _ = 1, 8 do for _, j in m:GetDescendants() do if j:IsA("Motor6D") or (j:IsA("Weld") and j.Name ~= "Encaixe") then if j.Part0 and j.Part1 then j.Part1.CFrame = j.Part0.CFrame * j.C0 * j.C1:Inverse() end end end end
end
function E.tirar(c, id) for _, m in c:GetChildren() do if m:GetAttribute("Equipamento") and (not id or m:GetAttribute("Equipamento") == id) then m:Destroy() end end end
function E.segurar(c, id, pose)
	local orig = E.achar(id); E.tirar(c, orig.Name); local m = orig:Clone(); m:SetAttribute("Equipamento", orig.Name); solta(m); local postas = 0; local escala = 1
	for _, lado in { "Right", "Left" } do local h, _, e = mao(c, lado); if h then escala = e; break end end; if math.abs(escala - 1) > .02 then m:ScaleTo(escala) end
	local usadas = {}; m.Parent = c
	for _, par in { { "PegadaDireita", "Right" }, { "PegadaEsquerda", "Left" } } do for _, a in m:GetDescendants() do if a:IsA("Attachment") and a.Name == par[1] and not usadas[a.Parent] then local h, g = mao(c, par[2]); if h then usadas[a.Parent] = true; local outra = pose == "pronto" and a.Parent:FindFirstChild((a.Name:gsub("Pegada", "Pronto"))); solda(h, a.Parent, g, if outra then outra.CFrame else a.CFrame); postas += 1 end end end end
	assert(postas > 0, orig.Name .. ": sem mao para segurar"); arruma(m); return m
end
function E.vestir(c, id)
	local orig = E.achar(id); E.tirar(c, orig.Name); local m = orig:Clone(); m:SetAttribute("Equipamento", orig.Name); solta(m); m.Parent = c; local postas = 0
	for _, a in m:GetDescendants() do
		if a:IsA("Attachment") and a.Name == "Corpo" then
			local p, parte = a.Parent, a:GetAttribute("Parte"); local alvo = c:FindFirstChild(parte); local esc, c0 = nil, CFrame.new()
			if alvo then local b = BASE[parte] or BASE[parte:gsub("^Left", ""):gsub("^Right", "")]; esc = Vector3.new(alvo.Size.X / b[1], alvo.Size.Y / b[2], alvo.Size.Z / b[3]); if parte == "Head" then local k = math.min(esc.X, esc.Y, esc.Z); local mal = alvo:FindFirstChildOfClass("SpecialMesh"); if mal and alvo.Size.X > 1.5 then k = 1 end; esc = Vector3.new(k, k, k) end
			else local q = R6[parte]; alvo = c:FindFirstChild(q[1]); if alvo then esc = Vector3.new(1, q[3], 1); c0 = CFrame.new(0, q[2], 0) end end
			if alvo then
				local giro = a.CFrame.Rotation; local s = giro:VectorToWorldSpace(esc); s = Vector3.new(math.abs(s.X), math.abs(s.Y), math.abs(s.Z)); local pos = a.CFrame.Position; p.Size = p.Size * s
				for _, x in p:GetChildren() do if x:IsA("Attachment") then x.CFrame = CFrame.new(x.CFrame.Position * s) * x.CFrame.Rotation end end
				solda(alvo, p, c0, CFrame.new(pos * s) * giro); postas += 1
			end
		end
	end
	assert(postas > 0, orig.Name .. ": nenhuma parte do corpo combina"); return m
end
function E.usar(c, id) local m = E.achar(id); return if m:GetAttribute("Uso") == "vestir" then E.vestir(c, m) else E.segurar(c, m) end
return E
