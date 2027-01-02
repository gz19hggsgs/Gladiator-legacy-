--!nocheck
-- Cuida dos efeitos de repouso na tela de cada jogador: menos particulas no celular, nada longe, nada com "Particulas" desligado em Ajustes, sem piscar para quem pediu menos movimento.
-- Tambem gira as pecas soltas (aneis do astrolabio). Nao tem combate: os rastros ficam desligados ate alguem chamar.
local CS, UIS, Run, Gui = game:GetService("CollectionService"), game:GetService("UserInputService"), game:GetService("RunService"), game:GetService("GuiService"); local eu = game:GetService("Players").LocalPlayer
local TAG, PERTO, GIRA_ATE, PASSO = "EquipamentoVivo", 90, 60, .4; local vivos = {}
local function celular() return UIS.TouchEnabled and not UIS.KeyboardEnabled end
local function entra(m)
	if vivos[m] then return end; if not m:IsDescendantOf(workspace) then return end
	local v = { emissores = {}, luzes = {}, juntas = {}, ligado = nil }
	for _, d in m:GetDescendants() do
		if d:IsA("ParticleEmitter") and d:GetAttribute("Taxa") then table.insert(v.emissores, d) elseif d:IsA("PointLight") and d.Name == "Luz" then table.insert(v.luzes, { d, d.Brightness }) elseif d:IsA("Motor6D") and d:GetAttribute("Gira") then table.insert(v.juntas, { d, d.C0, math.rad(d:GetAttribute("Gira")) }) end
	end
	v.fase = (#m.Name * 1.7) % 6.28; vivos[m] = v
end
local function sai(m) vivos[m] = nil end
local function acerta(m, v, perto)
	local quer, movel, calmo = perto and eu:GetAttribute("AguaViva") ~= false, celular(), Gui.ReducedMotionEnabled      -- AguaViva = opcao Particulas da tela de Ajustes
	local chave = `{quer}{movel}{calmo}{perto}`; if v.ligado == chave then return end; v.ligado = chave
	for _, e in v.emissores do e.Enabled = quer and not (calmo and e:GetAttribute("Pisca")); e.Rate = e:GetAttribute("Taxa") * (if movel then .5 else 1) end
	for _, l in v.luzes do l[1].Enabled = quer and not movel end
end
for _, m in CS:GetTagged(TAG) do entra(m) end; CS:GetInstanceAddedSignal(TAG):Connect(entra); CS:GetInstanceRemovedSignal(TAG):Connect(sai)
local soma, tempo = PASSO, 0
Run.Heartbeat:Connect(function(dt)
	soma += dt; tempo += dt; local cam = workspace.CurrentCamera; if not cam then return end; local aqui = cam.CFrame.Position
	if soma >= PASSO then soma = 0; for m, v in vivos do if not m.Parent then vivos[m] = nil continue end; v.longe = (m:GetPivot().Position - aqui).Magnitude; acerta(m, v, v.longe < PERTO) end end
	for _, v in vivos do
		if (v.longe or 1e9) > GIRA_ATE then continue end
		for _, j in v.juntas do j[1].C0 = j[2] * CFrame.Angles(0, tempo * j[3], 0) end
		if not celular() then for _, l in v.luzes do l[1].Brightness = l[2] * (1 + .12 * math.sin(tempo * 1.6 + v.fase)) end end      -- respira devagar, nunca apaga
	end
end)
