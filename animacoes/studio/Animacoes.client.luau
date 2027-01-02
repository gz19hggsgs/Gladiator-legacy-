--!nocheck
-- No aparelho de cada jogador: anima quem esta com equipamento (o proprio jogador, os outros e NPCs), desenha os efeitos e le teclado, controle e toque.
-- A interface pode chamar: ReplicatedStorage.GladiatorAnimacoes.Comando:Fire("atacar", true)   "defender", "sacar", "inspecionar", "recarregar"
local function S(n) return game:GetService(n) end
local Players, RS, CS, UIS, Run, Gui = S("Players"), S("ReplicatedStorage"), S("CollectionService"), S("UserInputService"), S("RunService"), S("GuiService"); local Raiz = RS:WaitForChild("GladiatorAnimacoes"); local Leitor, Tocador, Controle, Efeitos = require(Raiz:WaitForChild("Leitor")), require(Raiz:WaitForChild("Tocador")), require(Raiz:WaitForChild("Controle")), require(Raiz:WaitForChild("EfeitosGolpe"))
local eu = Players.LocalPlayer; local Acao = Raiz:WaitForChild("Rede"):WaitForChild("Acao"); local Dados = Raiz:WaitForChild("Dados"); local TAG = "Gladiador"; local V = {}; local meu
local function celular() return UIS.TouchEnabled and not UIS.KeyboardEnabled end; local LONGE, MEIO = 190, 80
local treme = CFrame.new(); local fx = Efeitos.novo({ mundo = workspace, leve = celular, calmo = function() return Gui.ReducedMotionEnabled or eu:GetAttribute("MenosMovimento") == true end, dono = function(t) return meu ~= nil and meu.t == t end, treme = function(cf) treme = cf end })
Run:BindToRenderStep("GL_Tremor", Enum.RenderPriority.Camera.Value + 2, function() if treme ~= CFrame.identity and treme.Position.Magnitude > .0005 then local cam = workspace.CurrentCamera; if cam then cam.CFrame *= treme end end end)
-- ------------------------------------------------------------------ quem esta na tela
local function item(id) local m = id and Dados:FindFirstChild(id); return m and Leitor.abrir(m) end
local function modelo(c, id) for _, m in c:GetChildren() do if m:GetAttribute("Equipamento") == id then return m end end; return nil end
local function monta(v)      -- confere o que esta no corpo e liga no tocador
	local c, t = v.c, v.t; local arma, escudo = c:GetAttribute("Arma"), c:GetAttribute("Escudo"); local ma, me = arma and modelo(c, arma), escudo and modelo(c, escudo)
	if v.ma ~= ma then v.ma = ma; if ma then t:arma(item(arma), ma) else t:arma() end; if v.k then v.k:zera() end end; if v.me ~= me then v.me = me; t:segundo(if me then item(escudo) else nil, me) end
	for _, m in c:GetChildren() do local id = m:GetAttribute("Equipamento"); if id and id ~= arma and id ~= escudo then local it = item(id); if it and not it.clipe.guarda and not (t.vestidas[id] and t.vestidas[id].modelo == m) then t:veste(it, m) end end end; for id, e in t.vestidas do if not e.modelo.Parent then t:tira(id) end end
	local sac = c:GetAttribute("Sacada") == true; if not v.k or not ma then t.estado.sacada = sac and ma ~= nil elseif sac and not t.estado.sacada and not t.acao[1] then t.estado.sacada = true end
end
local function acao(v, texto)      -- animacao pedida pelo servidor. Golpe meu ja tocou aqui: so aceita equipar, vestir, tirar e reacoes
	if not texto or v.vista == texto then return end; v.vista = texto; local nome, id = string.match(texto, "^([^|]+)|([^|]+)"); if not nome then return end; local arma = v.c:GetAttribute("Arma"); if v.k and id == arma and v.fiz[nome] then v.fiz[nome] -= 1; if v.fiz[nome] <= 0 then v.fiz[nome] = nil end; return end
	monta(v); if nome == "equipar" then v.t.estado.sacada = true end; v.t:toca(nome, { id = id, entra = if nome == "equipar" then 0 else nil, segura = nome == "guardar" }); if v.k then v.k.alerta = 4 end
end
local function sai(c) local v = V[c]; if not v then return end; V[c] = nil; for _, l in v.liga do l:Disconnect() end; v.t:destroi(); if meu == v then meu = nil end end
local function entra(c)
	if V[c] or not c:IsDescendantOf(workspace) then return end; local h = c:FindFirstChildOfClass("Humanoid"); if not h then return end; local t = Tocador.novo(c); if not t then return end      -- corpo R6 fica com as animacoes normais do Roblox
	local v = { c = c, t = t, h = h, raiz = c:FindFirstChild("HumanoidRootPart"), liga = {}, conta = 0, resto = 0, chao = true, fiz = {} }; V[c] = v; t.aoEvento = function(n, voz) if v.perto then fx:evento(t, n, voz) end end; t.aoPasso = function(l, m) if v.perto and v.dist < 45 then fx:passada(t, l, m) end end
	local function liga(s, f) table.insert(v.liga, s:Connect(f)) end; local function refaz() if V[c] == v and not v.pede then v.pede = true; task.defer(function() v.pede = nil; if V[c] == v then monta(v) end end) end end
	if c == eu.Character then meu = v; v.k = Controle.novo(t, { manda = function(tipo, a, b) if tipo == "acao" then v.fiz[a] = (v.fiz[a] or 0) + 1 end; Acao:FireServer(tipo, a, b) end }) end
	liga(c.ChildAdded, refaz); liga(c.ChildRemoved, refaz); for _, a in { "Arma", "Escudo", "Sacada" } do liga(c:GetAttributeChangedSignal(a), refaz) end; liga(c:GetAttributeChangedSignal("Acao"), function() acao(v, c:GetAttribute("Acao")) end); liga(h.Died, function() if v.k then v.k:zera() end end)
	if not v.k then local function copia() for a, k in { Defesa = "defesa", Mira = "mira", Alerta = "alerta" } do t.estado[k] = c:GetAttribute(a) == true end; t.estado.pitch = c:GetAttribute("Altura") or 0 end; for _, a in { "Defesa", "Mira", "Alerta", "Altura" } do liga(c:GetAttributeChangedSignal(a), copia) end; copia() end
	liga(c.AncestryChanged, function() if not c:IsDescendantOf(workspace) then sai(c) end end); v.vista = c:GetAttribute("Acao"); monta(v); local so = v.vista and string.match(v.vista, "^equipar|"); if so and meu == v then v.vista = nil; acao(v, c:GetAttribute("Acao")) end
end
local function tenta(c) for _ = 1, 20 do if V[c] or not c.Parent then return end; if c:FindFirstChildOfClass("Humanoid") and c:FindFirstChild("RightFoot") and c:FindFirstChild("Head") then entra(c); return end; task.wait(.1) end end
CS:GetInstanceAddedSignal(TAG):Connect(function(c) task.spawn(tenta, c) end); CS:GetInstanceRemovedSignal(TAG):Connect(sai); for _, c in CS:GetTagged(TAG) do task.spawn(tenta, c) end
-- ------------------------------------------------------------------ cada quadro, depois das animacoes normais e antes da fisica
local E = Enum.HumanoidStateType; local FORA = { [E.Swimming] = true, [E.Climbing] = true, [E.Seated] = true, [E.Dead] = true, [E.Physics] = true, [E.PlatformStanding] = true, [E.FallingDown] = true, [E.Ragdoll] = true, [E.GettingUp] = true }; local NOAR = { [E.Freefall] = true, [E.Jumping] = true, [E.Flying] = true }
local par = RaycastParams.new(); par.FilterType = Enum.RaycastFilterType.Exclude; local envio = 0
Run.PreSimulation:Connect(function(dt)
	local cam = workspace.CurrentCamera; local olho = cam and cam.CFrame or CFrame.new(); local movel = celular(); envio += dt
	for c, v in V do
		local r, h, t = v.raiz, v.h, v.t; if not r or not r.Parent then continue end; v.dist = (r.Position - olho.Position).Magnitude; v.perto = v.dist < (if movel then 90 else 150); v.conta += 1; v.resto += dt; if v ~= meu and (v.dist > (if movel then LONGE * .6 else LONGE) or v.dist > MEIO and v.conta % 3 ~= 0) then continue end; local d = v.resto; v.resto = 0
		local e = t.estado; local vel = r.CFrame:VectorToObjectSpace(r.AssemblyLinearVelocity); local plano = Vector3.new(vel.X, 0, vel.Z).Magnitude; e.velocidade = plano; e.rumo = if plano > 1 then math.clamp(math.atan2(-vel.X, -vel.Z), -math.pi, math.pi) else 0; if math.abs(e.rumo) < 1.75 then e.rumo = math.clamp(e.rumo, -1.15, 1.15) end; e.subindo = vel.Y > 1
		if v == meu then local st = h:GetState(); e.chao = not NOAR[st]; e.fora = FORA[st] == true else if v.conta % 5 == 0 then par.FilterDescendantsInstances = { c }; v.chao = workspace:Raycast(r.Position, Vector3.new(0, -(h.HipHeight + r.Size.Y / 2 + 1.3), 0), par) ~= nil end; e.chao = v.chao; e.fora = h.Sit or h.Health <= 0 end
		if v.k then
			if h.Health > 0 then v.k:passo(d) end; local foco = e.mira or e.defesa; if foco then local look = olho.LookVector; e.pitch = math.clamp(math.asin(math.clamp(look.Y, -1, 1)) + .08, -.9, .9); local f = Vector3.new(look.X, 0, look.Z); if f.Magnitude > .05 then r.CFrame = r.CFrame:Lerp(CFrame.lookAt(r.Position, r.Position + f), math.min(1, d * 14)) end; if e.mira and envio > .2 then envio = 0; if math.abs((v.alt or 9) - e.pitch) > .03 then v.alt = e.pitch; Acao:FireServer("mira", e.pitch) end end end
			if v.foco ~= foco then v.foco = foco; h.AutoRotate = not foco end
		end
		t:passo(d); fx:rastro(t)
	end
	fx:passo(dt)
end)
-- ------------------------------------------------------------------ comandos
local avisa = Raiz:WaitForChild("Aviso"); local function diz(ok, m) if ok == false and m then avisa:Fire(m) end end
local C = { atacar = function(v) local k = meu and meu.k; if not k then if v then diz(false, "Equipe uma arma primeiro.") end; return end; if v then diz(k:aperta()) else k:larga() end end, defender = function(v) local k = meu and meu.k; if k then diz(k:defender(v)) end end }; for _, n in { "sacar", "inspecionar", "recarregar" } do C[n] = function(v) local k = meu and meu.k; if v and k then diz(k[n](k)) end end end
Raiz:WaitForChild("Comando").Event:Connect(function(n, v) local f = C[n]; if f then f(v ~= false) end end)
local TECLA = { defender = "X", sacar = "T", inspecionar = "B", recarregar = "V" }; local PAD = { ButtonR2 = "atacar", ButtonL2 = "defender", ButtonR3 = "sacar" }
local function qual(i) if i.UserInputType == Enum.UserInputType.MouseButton1 then return "atacar" end; local k = i.KeyCode.Name; if PAD[k] then return PAD[k] end; for a, t in TECLA do if (eu:GetAttribute("Tecla_" .. a) or t) == k then return a end end; return nil end
UIS.InputBegan:Connect(function(i, usado) if usado or UIS:GetFocusedTextBox() or eu:GetAttribute("TelaAberta") then return end; local a = qual(i); if a then C[a](true) end end); UIS.InputEnded:Connect(function(i) local a = qual(i); if a == "atacar" or a == "defender" then C[a](false) end end)
-- celular sem a interface do jogo: botoes simples, com nome escrito. Com a interface, quem desenha os botoes e ela
if celular() and not RS:FindFirstChild("GladiatorInterface") then local CAS = S("ContextActionService"); for i, b in { { "atacar", "Atacar" }, { "defender", "Defender" }, { "sacar", "Arma" } } do local n = "GL_" .. b[1]; CAS:BindAction(n, function(_, st) if st == Enum.UserInputState.Begin then C[b[1]](true) elseif st == Enum.UserInputState.End then C[b[1]](false) end; return Enum.ContextActionResult.Pass end, true); CAS:SetTitle(n, b[2]); CAS:SetPosition(n, UDim2.new(1, -150 - 0 * i, 1, -130 - 60 * i)) end end
