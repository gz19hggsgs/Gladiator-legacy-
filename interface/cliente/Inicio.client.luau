--!nonstrict
-- Monta a interface no aparelho do jogador: telas, teclas, toque, controle, ajustes e avisos. Uma janela por vez.
local function S(n) return game:GetService(n) end
local Players, UIS, GuiService, Run, RS, SoundService, StarterGui, Lighting = S("Players"), S("UserInputService"), S("GuiService"), S("RunService"), S("ReplicatedStorage"), S("SoundService"), S("StarterGui"), S("Lighting")
local Raiz = RS:WaitForChild("GladiatorInterface"); local Tema, Estado, Catalogo, Imagens = require(Raiz:WaitForChild("Tema")), require(Raiz:WaitForChild("Estado")), require(Raiz:WaitForChild("Catalogo")), require(Raiz:WaitForChild("Imagens")); local Base, Painel = require(Raiz.Componentes.Base), require(Raiz.Componentes.Painel); local Telas = Raiz.Telas; local Rede = Raiz:WaitForChild("Rede")
local eu = Players.LocalPlayer; local gui = eu:WaitForChild("PlayerGui"); local ctx: any = { eu = eu, gui = gui }; ctx.tempo = function() return workspace:GetServerTimeNow() end; ctx.estamina = function() return eu:GetAttribute("Estamina") or 100 end

-- ---------------------------------------------------------------- camadas
local raizes = {}
local function camada(nome, ordem, borda, cheia) local g = Base.novo("ScreenGui", { Name = nome, DisplayOrder = ordem, ScreenInsets = borda, ResetOnSpawn = false, ZIndexBehavior = Enum.ZIndexBehavior.Sibling, Parent = gui }); if cheia then return g, g end; local f = Base.caixa({ Name = "Raiz", Size = Base.tudo, Parent = g }); local e = Base.novo("UIScale", { Parent = f }); table.insert(raizes, { f, e }); return f, g end
local SEGURO, TUDO = Enum.ScreenInsets.CoreUISafeInsets, Enum.ScreenInsets.None; local efeitos = camada("GL_Efeitos", 0, TUDO, true); local guiHud, guiFundo, guiMenu, guiMenuFundo, guiJan
ctx.hud, guiHud = camada("GL_HUD", 1, SEGURO); ctx.menuFundo, guiMenuFundo = camada("GL_MenuFundo", 5, TUDO, true); ctx.menu, guiMenu = camada("GL_Menu", 6, SEGURO); ctx.fundo, guiFundo = camada("GL_Fundo", 9, TUDO, true); ctx.janelas, guiJan = camada("GL_Janelas", 10, SEGURO); ctx.avisos = camada("GL_Avisos", 20, SEGURO)
local veu = Base.novo("TextButton", { Name = "Veu", Text = "", BackgroundColor3 = Tema.cor.noite, BackgroundTransparency = 1, Size = Base.tudo, Visible = false, Selectable = false, Modal = true, Parent = ctx.fundo })
local perigo = Base.caixa({ Name = "Perigo", Size = Base.tudo, Visible = false, Parent = efeitos }); for i, q in { { UDim2.fromScale(1, .22), UDim2.new(), 90 }, { UDim2.fromScale(1, .22), UDim2.fromScale(0, .78), 270 }, { UDim2.fromScale(.12, 1), UDim2.new(), 0 }, { UDim2.fromScale(.12, 1), UDim2.fromScale(.88, 0), 180 } } do Base.novo("Frame", { Name = "Beira" .. i, Size = q[1], Position = q[2], BackgroundColor3 = Color3.fromHex("#8f1620"), Parent = perigo }, { Base.novo("UIGradient", { Rotation = q[3], Transparency = NumberSequence.new(.66, 1) }) }) end; function ctx.perigo(v) perigo.Visible = v end

-- ---------------------------------------------------------------- medidas
local function medidas() local cam = workspace.CurrentCamera; local v = cam and cam.ViewportSize or Vector2.new(1280, 720); if v.X < 2 then v = Vector2.new(1280, 720) end; local toque = UIS.PreferredInput == Enum.PreferredInput.Touch; local curta = math.min(v.X, v.Y); local e = math.clamp(curta / (if toque and curta > 500 then 860 else 1080), .78, 1.9) * Estado.ajuste("tamanho") / 100; local a = guiJan.AbsoluteSize; if a.X < 2 then a = v end; local w, h = a.X / e, a.Y / e; local ret = w < h; return { telaW = v.X, telaH = v.Y, e = e, w = w, h = h, toque = toque, retrato = ret, curto = not ret and h < 600, estreito = not toque and w < 1740, mini = if toque then (if ret then 118 else 128) else 216, controle = UIS.PreferredInput == Enum.PreferredInput.Gamepad } end
ctx.L = medidas()
local NOME = { LeftShift = "Shift", RightShift = "Shift D", LeftControl = "Ctrl", RightControl = "Ctrl D", LeftAlt = "Alt", RightAlt = "Alt D", Tab = "Tab", CapsLock = "Caps", One = "1", Two = "2", Three = "3", Four = "4", Five = "5", Six = "6", Seven = "7", Eight = "8", Nine = "9", Zero = "0", ButtonSelect = "Select", ButtonL1 = "LB", ButtonR1 = "RB", ButtonL2 = "LT", ButtonR2 = "RT", ButtonL3 = "L3", ButtonR3 = "R3", ButtonX = "X", ButtonY = "Y", ButtonA = "A", ButtonB = "B", DPadUp = "Cima", DPadDown = "Baixo", DPadLeft = "Esq", DPadRight = "Dir", Backquote = "'", Comma = ",", Period = ".", Semicolon = ";", LeftBracket = "[", RightBracket = "]", Minus = "-", Equals = "=" }
function ctx.nomeTecla(k: string) return NOME[k] or k end
function ctx.dica(acao: string) if ctx.L.controle then local c = Catalogo.controle[acao]; return if c then ctx.nomeTecla(c) else "" end; return ctx.nomeTecla(Estado.tecla(acao)) end
function ctx.foca(o) if ctx.L.controle and o then GuiService.SelectedObject = o end end

-- ---------------------------------------------------------------- som e ajustes
local grupos = {}; local function grupo(n, pai) local g = Base.novo("SoundGroup", { Name = n, Parent = pai }); grupos[n] = g; return g end; local geral = grupo("GL_Geral", SoundService); for _, n in { "Musica", "Ambiente", "Efeitos", "Interface" } do grupo(n, geral) end
local sons = {}; for n, q in Tema.sons do if q[2] > 0 then sons[n] = Base.novo("Sound", { Name = n, SoundId = q[1], Volume = q[2], PlaybackSpeed = q[3], SoundGroup = grupos.Interface, Parent = grupos.Interface }) end end; function Tema.toca(n) local s = sons[n]; if s then s:Play() end end
workspace.DescendantAdded:Connect(function(e) if e:IsA("ParticleEmitter") and not Estado.ajuste("particulas") and e:FindFirstAncestor("Mundo") then e.Enabled = false end end)      -- trechos do mapa que chegam depois
local GRAMA = { Curta = { 40, 56 }, Media = { 52, 96 }, Longa = { 68, 136 } }      -- raio do gramado no celular e no PC
local function aplica(k)
	local a = Estado.ajuste; if not k or k == "sombras" then Lighting.GlobalShadows = a("sombras") end; if not k or k == "efeitos" then for _, e in Lighting:GetChildren() do if e:IsA("BloomEffect") or e:IsA("SunRaysEffect") or e:IsA("DepthOfFieldEffect") then e.Enabled = a("efeitos") end end end
	if not k or k == "grama" then eu:SetAttribute("RaioGramado", GRAMA[a("grama")][if UIS.TouchEnabled and not UIS.KeyboardEnabled then 1 else 2]) end; if not k or k == "particulas" then eu:SetAttribute("AguaViva", a("particulas")); local m = workspace:FindFirstChild("Mundo"); if m then for _, e in m:GetDescendants() do if e:IsA("ParticleEmitter") then e.Enabled = a("particulas") end end end end
	if not k or k == "transparencia" then Painel.transparencia(a("transparencia") / 100) end; if not k or k == "reduzir" then Tema.movimento = not (a("reduzir") or GuiService.ReducedMotionEnabled) end; if not k or k == "sensibilidade" then UIS.MouseDeltaSensitivity = a("sensibilidade") / 100 end; for n, q in { geral = "GL_Geral", musica = "Musica", ambiente = "Ambiente", sfx = "Efeitos", interface = "Interface" } do if not k or k == n then grupos[q].Volume = a(n) / 100 end end
end

-- ---------------------------------------------------------------- conversa com o servidor
function ctx.pedir(acao, ...) local r = table.pack(pcall(Rede.Pedir.InvokeServer, Rede.Pedir, acao, ...)); if not r[1] then return false, "Sem conexão com o servidor. Tente de novo." end; return table.unpack(r, 2, r.n) end
local manda = 0; local function guarda() manda += 1; local v = manda; task.delay(.8, function() if v == manda then ctx.pedir("ajustes", Estado.dados.ajustes, Estado.dados.teclas) end end) end
local notif = require(Telas.Notificacoes).criar(ctx); ctx.avisa = notif.avisa; ctx.confirma = notif.confirma; local hud, hab, ata, mini = require(Telas.Hud).criar(ctx), require(Telas.Habilidades).criar(ctx), require(Telas.AcessoRapido).criar(ctx), require(Telas.Mapa).mini(ctx); require(Telas.Interacao).criar(ctx)
local janelas, aberta = {}, nil; local MODULO = { Inventario = "Inventario", Equipamento = "Equipamento", Pets = "Pets", Arena = "Arena", Ajustes = "Ajustes", Mapa = "Mapa" }; local menu

-- ---------------------------------------------------------------- janelas
local function visivel() guiHud.Enabled = not (menu and menu.aberto) and not (aberta ~= nil and ctx.L.toque) end
local function janela(n) local j = janelas[n]; if not j then j = if n == "Menu" then require(Telas.MenuPrincipal).bolso(ctx) else require(Telas[MODULO[n]]).criar(ctx); janelas[n] = j; j.arruma(ctx.L) end; return j end      -- cada tela so e montada na primeira vez
function ctx.fecha() if not aberta then return end; local j = janelas[aberta]; aberta = nil; j.fecha(); if j.aoFechar then j.aoFechar() end; Base.anima(veu, { BackgroundTransparency = 1 }, Tema.tempo, nil, function() if not aberta then veu.Visible = false end end); GuiService.SelectedObject = nil; if menu.aberto then ctx.foca(menu.botoes[1].raiz) end; visivel() end
function ctx.abre(n, arg) if aberta == n then if arg == nil then ctx.fecha() else janelas[n].aoAbrir(arg) end; return end; if aberta then local j = janelas[aberta]; aberta = nil; j.fecha(); if j.aoFechar then j.aoFechar() end end; local j = janela(n); aberta = n; veu.Visible = true; Base.anima(veu, { BackgroundTransparency = .42 }); Tema.toca("abrir"); j.abre(); if j.aoAbrir then j.aoAbrir(arg) end; ctx.foca(j.fechar.raiz); visivel() end
veu.Activated:Connect(function() if not ctx.L.toque then ctx.fecha() end end)
local function arranja() ctx.L = medidas(); local L = ctx.L; for _, r in raizes do r[2].Scale = L.e; r[1].Size = UDim2.fromScale(1 / L.e, 1 / L.e) end; hud.arranja(L); hab.arranja(L); ata.arranja(L); mini.arranja(L); notif.arranja(L); if menu then menu.arranja(L) end; for _, j in janelas do j.arruma(L) end; visivel() end
function ctx.ajusta(k, v) if k == nil then Estado.dados.ajustes = {}; Estado.dados.teclas = {}; aplica(); arranja() else Estado.dados.ajustes[k] = v; aplica(k); if k == "tamanho" or k == "tamanhoBotoes" or k == "ladoAtalhos" then arranja() end end; guarda() end
function ctx.troca(acao, tecla) Estado.dados.teclas[acao] = tecla; hud.arranja(ctx.L); hab.arranja(ctx.L); ata.arranja(ctx.L); mini.dica(); guarda() end

-- ---------------------------------------------------------------- personagem, corrida e entrada
local correndo = false; local function corre(v) if correndo == v then return end; correndo = v; Rede.Correr:FireServer(v); hud.correndo(v) end; function ctx.correr() corre(not correndo) end
function ctx.onde() local c = eu.Character; local r = c and c:FindFirstChild("HumanoidRootPart"); if not r then return 0, 0, 0 end; local p, f = r.Position, r.CFrame.LookVector; return p.X, p.Z, math.deg(math.atan2(f.X, -f.Z)) end
local vidaLiga; local function personagem(c) local h = c:WaitForChild("Humanoid", 10); if not h then return end; if vidaLiga then vidaLiga:Disconnect() end; local function v() hud.vida(h.Health, h.MaxHealth) end; vidaLiga = h.HealthChanged:Connect(v); v(); corre(false); local q = janelas.Equipamento; if q then q.renasceu() end end
eu.CharacterAdded:Connect(personagem); if eu.Character then task.spawn(personagem, eu.Character) end
local function folego() hud.estamina(eu:GetAttribute("Estamina") or 100, eu:GetAttribute("EstaminaMax") or 100, eu:GetAttribute("Cansado") == true) end; for _, a in { "Estamina", "EstaminaMax", "Cansado" } do eu:GetAttributeChangedSignal(a):Connect(folego) end; eu:GetAttributeChangedSignal("Cansado"):Connect(function() if eu:GetAttribute("Cansado") then corre(false) end end); folego()
local function controles(v) GuiService.TouchControlsEnabled = v; pcall(function() local pm = eu.PlayerScripts:FindFirstChild("PlayerModule"); if pm then local c = (require(pm) :: any):GetControls(); if v then c:Enable() else c:Disable() end end end) end
function ctx.guiMenu(v) guiMenu.Enabled = v; guiMenuFundo.Enabled = v; visivel(); controles(not v); pcall(function() StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.Chat, not v) end) end; function ctx.jogar() Tema.toca("abrir"); GuiService.SelectedObject = nil end; function ctx.inicio() ctx.fecha(); corre(false); menu.abre() end; function ctx.chegou(n) if not menu.aberto then notif.faixa(n, if n == "Arena" then "Onde todo nome começa" else "Você chegou") end end
menu = require(Telas.MenuPrincipal).criar(ctx)
local ACAO = {}; for i = 1, 4 do ACAO["hab" .. i] = function() hab.usa(i) end; ACAO["ata" .. i] = function() ata.usa(i) end end
local function qualAcao(k) local n = k.Name; for a, c in Catalogo.controle do if c == n then return a end end; for _, t in Catalogo.teclas do if Estado.tecla(t[1]) == n then return t[1] end end; return nil end
UIS.InputBegan:Connect(function(i, usado)
	local k = i.KeyCode; if k.Value == 0 then return end; local aj = janelas.Ajustes; if aj and aberta == "Ajustes" and i.UserInputType == Enum.UserInputType.Keyboard and aj.tecla(k) then return end
	if k == Enum.KeyCode.ButtonB then if notif.cancela() then return end; if aberta then ctx.fecha(); return end; if menu.aberto then if menu.creditos.Visible then menu.voltaCreditos() end; return end end
	if usado or UIS:GetFocusedTextBox() then return end; local a = qualAcao(k); if not a or menu.aberto then return end
	if a == "Menu" or MODULO[a] then ctx.abre(a); return end; if aberta then return end
	if a == "correr" then if Estado.ajuste("correr") == "Alternar" or k == Enum.KeyCode.ButtonL3 then corre(not correndo) else corre(true) end elseif ACAO[a] then ACAO[a]() end
end)
UIS.InputEnded:Connect(function(i) if i.KeyCode.Value ~= 0 and i.KeyCode ~= Enum.KeyCode.ButtonL3 and Estado.ajuste("correr") == "Segurar" and Estado.tecla("correr") == i.KeyCode.Name then corre(false) end end)

-- ---------------------------------------------------------------- estado e avisos do servidor
Estado.mudou:liga(function(k) if k == "ajustes" then aplica(); arranja() elseif k == "teclas" then arranja() end; hud.atualiza(k); if k == "habilidades" then hab.atualiza() end; if k == "atalhos" or k == "itens" or k == "equipado" then ata.atualiza() end; for n, j in janelas do if aberta == n and j.atualiza then j.atualiza(k) end end end)
Rede.Estado.OnClientEvent:Connect(function(p) Estado.recebe(p); menu.pronto() end)
Rede.Aviso.OnClientEvent:Connect(function(a) if a.patente then local p = Catalogo.patentes[a.patente]; notif.faixa(p.nome, "Nova patente alcançada", { "espiritos", p.id }, 4); Tema.toca("pronto") else ctx.avisa(a.titulo, a.texto, a.tipo, a.figura) end end)
task.spawn(function() for _ = 1, 8 do if pcall(function() for _, c in { Enum.CoreGuiType.Backpack, Enum.CoreGuiType.PlayerList, Enum.CoreGuiType.Health } do StarterGui:SetCoreGuiEnabled(c, false) end end) then break end; task.wait(.5) end end)
GuiService.AutoSelectGuiEnabled = false; aplica(); arranja(); menu.abre(); Rede.Pronto:FireServer()
local pend = false; local function depois() if pend then return end; pend = true; task.delay(.12, function() pend = false; arranja() end) end; local function olha() local c = workspace.CurrentCamera; if c then c:GetPropertyChangedSignal("ViewportSize"):Connect(depois) end end; olha(); workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(olha); guiJan:GetPropertyChangedSignal("AbsoluteSize"):Connect(depois); UIS:GetPropertyChangedSignal("PreferredInput"):Connect(depois)
local ac = 0; Run.RenderStepped:Connect(function(dt) menu.quadro(dt); ac += dt; if ac < 1 / 30 then return end; ac = 0; if guiHud.Enabled then hab.quadro(); ata.quadro(); mini.quadro(ctx.onde()) end; if aberta == "Mapa" then janelas.Mapa.quadro() end end)
task.spawn(function() local ids = {}; for f in Imagens.ids do if Imagens.tem(f) then table.insert(ids, Base.novo("ImageLabel", { Image = Imagens.id(f) })) end end; if #ids > 0 then pcall(function() S("ContentProvider"):PreloadAsync(ids) end) end; for _, o in ids do o:Destroy() end end)
_G.GladiatorInterface = { ctx = ctx, abre = ctx.abre, fecha = ctx.fecha, hud = hud, hab = hab, ata = ata, notif = notif, menu = menu, janelas = janelas, janela = janela }
