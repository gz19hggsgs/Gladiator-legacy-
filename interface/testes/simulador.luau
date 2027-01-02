--!nocheck
-- Um Roblox de mentira para testar a interface fora do Studio. Classes, propriedades, eventos e metodos vem da API oficial (api.json):
-- nome errado, tipo errado, propriedade so de leitura ou metodo inexistente derrubam o teste. O relogio e virtual.
local fs, serde, rbx, luau = require("@lune/fs"), require("@lune/serde"), require("@lune/roblox"), require("@lune/luau")
local API = serde.decode("json", fs.readFile("api.json")); local DB = rbx.getReflectionDatabase(); local Enum = rbx.Enum
local M = { usados = {}, erros = {}, avisos = {} }; local typeofR = typeof; local function typeof(v) if type(v) == "table" then local m = getmetatable(v); return m and m.__type or "table" end; return typeofR(v) end
local function membro(classe, nome) local c = API[classe]; while c do local m = c.m[nome]; if m then return m end; c = API[c.s] end; return nil end
local function ehUm(classe, alvo) local c = classe; while c and API[c] do if c == alvo then return true end; c = API[c].s end; return false end
M.membro = membro; M.API = API
local PADRAO = {}
local function padrao(classe, nome)
	local k = classe .. "." .. nome; if PADRAO[k] ~= nil then return PADRAO[k] end
	local c = DB:GetClass(classe); while c do local v = c.DefaultProperties[nome]; if v ~= nil then PADRAO[k] = v; return v end; c = c.Superclass and DB:GetClass(c.Superclass) end
	return nil
end
local PRIM = { bool = false, float = 0, double = 0, int = 0, int64 = 0, string = "" }
local EXTRA = { ["Text"] = "", ["Visible"] = true, ["Active"] = false, ["Enabled"] = true, ["Interactable"] = true, ["ZIndex"] = 1, ["SortOrder"] = Enum.SortOrder.Name, ["Selectable"] = false, ["AutoLocalize"] = true, ["SizeConstraint"] = Enum.SizeConstraint.RelativeXY, ["AutomaticSize"] = Enum.AutomaticSize.None, ["FillDirection"] = Enum.FillDirection.Vertical, ["HorizontalAlignment"] = Enum.HorizontalAlignment.Left, ["VerticalAlignment"] = Enum.VerticalAlignment.Top }

-- ---------------------------------------------------------------- relogio, tarefas e sinais
local agora, fila, ordem = 0, {}, 0
local function falha(e, co) table.insert(M.erros, tostring(e) .. "\n" .. (co and debug.traceback(co) or "")) end
local function retoma(co, ...) if coroutine.status(co) ~= "suspended" then return end; local ok, e = coroutine.resume(co, ...); if not ok then falha(e, co) end end
local function agenda(t, co, ...) ordem += 1; table.insert(fila, { t = t, o = ordem, co = co, a = table.pack(...) }); return co end
local task = {}
function task.spawn(f, ...) local co = if type(f) == "thread" then f else coroutine.create(f); retoma(co, ...); return co end
function task.defer(f, ...) return agenda(agora, if type(f) == "thread" then f else coroutine.create(f), ...) end
function task.delay(t, f, ...) return agenda(agora + math.max(t or 0, 1 / 60), if type(f) == "thread" then f else coroutine.create(f), ...) end
function task.wait(t) local i = agora; agenda(agora + math.max(t or 0, 1 / 60), coroutine.running()); coroutine.yield(); return agora - i end
function task.cancel(co) for i = #fila, 1, -1 do if fila[i].co == co then table.remove(fila, i) end end; if coroutine.status(co) == "suspended" then pcall(coroutine.close, co) end end
local Sinal = {}; Sinal.__index = Sinal; Sinal.__type = "RBXScriptSignal"
local function novoSinal(nome) return setmetatable({ nome = nome, l = {} }, Sinal) end
function Sinal:Connect(f) assert(type(f) == "function", "Connect precisa de funcao em " .. self.nome); local c = { Connected = true, f = f }; function c.Disconnect(s) s.Connected = false; local i = table.find(self.l, s); if i then table.remove(self.l, i) end end; table.insert(self.l, c); return c end
function Sinal:Once(f) local c; c = self:Connect(function(...) c:Disconnect(); f(...) end); return c end
function Sinal:Wait() local co = coroutine.running(); self:Once(function(...) agenda(agora, co, ...) end); return coroutine.yield() end
function Sinal:_dispara(...) for _, c in table.clone(self.l) do if c.Connected then task.spawn(c.f, ...) end end end

-- ---------------------------------------------------------------- instancias
local I = {}; local D = setmetatable({}, { __mode = "k" }); M.D = D; M.sujo = true; M.vigia = setmetatable({}, { __mode = "k" }); local METODO = {}; local contador = 0
local function cria(classe) contador += 1; local o = setmetatable({}, I); D[o] = { c = classe, p = { Name = classe }, f = {}, s = {}, a = {}, n = contador }; return o end
M.cria = cria
local function sinal(o, nome) local d = D[o]; local s = d.s[nome]; if not s then s = novoSinal(d.c .. "." .. nome); d.s[nome] = s end; return s end
M.sinal = function(o, nome) local m = membro(D[o].c, nome); assert(m and m.k == "E", "evento inexistente: " .. D[o].c .. "." .. nome); return sinal(o, nome) end
local function confere(classe, nome, m, v)
	local t, c = typeof(v), m.c; local ok
	if c == "Primitive" then ok = (m.t == "bool" and t == "boolean") or (m.t == "string" and t == "string") or (t == "number" and m.t ~= "bool" and m.t ~= "string") elseif c == "Enum" then ok = t == "EnumItem" and tostring(v.EnumType) == "Enum." .. m.t elseif c == "Class" then ok = v == nil or t == "Instance" else ok = t == m.t or (m.t:find("Content") and (t == "string" or t == "Content")) or (m.t == "BinaryString" and t == "string") end
	if not ok then error(`{classe}.{nome} recebeu {t} ({tostring(v)}), esperava {m.t}`, 4) end
	if t == "number" and v ~= v then error(`{classe}.{nome} recebeu NaN`, 4) end
end
local LIDO = {}; M.lido = LIDO      -- propriedades calculadas: LIDO[nome](objeto)
local function muda(o, nome) M.sujo = true; local d = D[o]; local s = d.s["@" .. nome]; if s then s:_dispara() end; local q = d.s.Changed; if q then q:_dispara(nome) end end
I.__index = function(o, k)
	local d = D[o]; if METODO[k] then local m = membro(d.c, k); if m and m.k == "F" then M.usados[d.c .. ":" .. k] = true; return METODO[k] end end
	local m = membro(d.c, k)
	if m then
		M.usados[d.c .. "." .. k] = true
		if m.k == "E" then return sinal(o, k) end
		if m.k == "F" then error(`metodo nao simulado: {d.c}:{k}`, 2) end
		if m.k == "P" then
			if m.no == 1 then error(`{d.c}.{k} nao pode ser lida por scripts`, 2) end
			if k == "Parent" then return d.pai elseif k == "ClassName" then return d.c end
			if LIDO[k] then return LIDO[k](o, d) end
			local v = d.p[k]; if v ~= nil then return v end; if EXTRA[k] ~= nil and not (k == "Enabled" and m.c ~= "Primitive") then if k == "Active" or k == "Selectable" then return ehUm(d.c, "GuiButton") or ehUm(d.c, "TextBox") end; return EXTRA[k] end
			v = padrao(d.c, k); if v ~= nil then return v end; if m.c == "Primitive" then return PRIM[m.t] end
			if m.c == "Enum" then local L = Enum[m.t]:GetEnumItems(); table.sort(L, function(a, b) return a.Value < b.Value end); M.avisos[`padrao suposto: {d.c}.{k} = {L[1].Name}`] = true; return L[1] end; if m.t == "UDim2" then return rbx.UDim2.new() elseif m.t == "Vector2" then return rbx.Vector2.new() elseif m.t == "Color3" then return rbx.Color3.new(1, 1, 1) elseif m.t == "CFrame" then return rbx.CFrame.new() elseif m.t == "Vector3" then return rbx.Vector3.zero end
			return nil
		end
	end
	for _, f in d.f do if D[f].p.Name == k then return f end end
	error(`{k} nao existe em {d.c} "{d.p.Name}"`, 2)
end
I.__newindex = function(o, k, v)
	local d = D[o]; local m = membro(d.c, k); if d.morto and k ~= "Parent" then error(`{d.c} "{d.p.Name}" ja foi destruido ({k})`, 2) end
	if not m then error(`{k} nao existe em {d.c}`, 2) end; M.usados[d.c .. "." .. k] = true
	if m.k == "C" then d.cb = d.cb or {}; d.cb[k] = v; return end
	if m.k ~= "P" then error(`{d.c}.{k} nao e propriedade`, 2) end; if m.ro == 1 then error(`{d.c}.{k} e so de leitura`, 2) end; if m.v == 1 then M.avisos["propriedade antiga: " .. d.c .. "." .. k] = true end
	if k == "Parent" then
		if d.morto and v ~= nil then error(`{d.c} "{d.p.Name}" foi destruido e nao pode voltar`, 2) end; if v ~= nil and typeof(v) ~= "Instance" then error("Parent recebeu " .. typeof(v), 2) end; if d.pai == v then return end; local a = d.pai
		if a then local L = D[a].f; local i = table.find(L, o); if i then table.remove(L, i) end; local s = D[a].s.ChildRemoved; if s then s:_dispara(o) end end
		d.pai = v; if v then table.insert(D[v].f, o); local s = D[v].s.ChildAdded; if s then s:_dispara(o) end; local p = v; while p do local q = D[p].s.DescendantAdded; if q then q:_dispara(o) end; p = D[p].pai end end; muda(o, k); return
	end
	confere(d.c, k, m, v); if k == "Text" and ehUm(d.c, "GuiObject") and not utf8.len(v) then error("texto com acento quebrado: " .. v, 2) end
	if d.c == "Humanoid" and k == "Health" then v = math.clamp(v, 0, d.p.MaxHealth or 100) end; if d.p[k] == v then return end; d.p[k] = v; muda(o, k); if d.c == "Humanoid" and k == "Health" then sinal(o, "HealthChanged"):_dispara(v); if v <= 0 then sinal(o, "Died"):_dispara() end end
end
I.__type = "Instance"; I.__tostring = function(o) return D[o].p.Name end; I.__eq = function(a, b) return rawequal(a, b) end
function METODO.IsA(o, c) return ehUm(D[o].c, c) end
function METODO.GetChildren(o) return table.clone(D[o].f) end
function METODO.GetDescendants(o) local r = {}; local function d(x) for _, f in D[x].f do table.insert(r, f); d(f) end end; d(o); return r end
function METODO.FindFirstChild(o, n, fundo) for _, f in D[o].f do if D[f].p.Name == n then return f end end; if fundo then for _, f in D[o].f do local r = METODO.FindFirstChild(f, n, true); if r then return r end end end; return nil end
function METODO.FindFirstChildOfClass(o, c) for _, f in D[o].f do if D[f].c == c then return f end end; return nil end
function METODO.FindFirstChildWhichIsA(o, c) for _, f in D[o].f do if ehUm(D[f].c, c) then return f end end; return nil end
function METODO.FindFirstAncestor(o, n) local p = D[o].pai; while p do if p.Name == n then return p end; p = D[p].pai end; return nil end
function METODO.FindFirstAncestorOfClass(o, c) local p = D[o].pai; while p do if D[p].c == c then return p end; p = D[p].pai end; return nil end
function METODO.WaitForChild(o, n, t) local r = METODO.FindFirstChild(o, n); local i = agora; while not r and agora - i < (t or 5) do task.wait(.1); r = METODO.FindFirstChild(o, n) end; if not r and not t then error(`WaitForChild nunca achou {n} em {D[o].p.Name}`, 2) end; return r end
function METODO.IsDescendantOf(o, a) local p = D[o].pai; while p do if p == a then return true end; p = D[p].pai end; return false end
function METODO.GetFullName(o) local n, p = D[o].p.Name, D[o].pai; while p and D[p].c ~= "DataModel" do n = D[p].p.Name .. "." .. n; p = D[p].pai end; return n end
function METODO.ClearAllChildren(o) for _, f in table.clone(D[o].f) do METODO.Destroy(f) end end
function METODO.Destroy(o) local d = D[o]; if d.morto then return end; local s = d.s.Destroying; if s then s:_dispara() end; for _, f in table.clone(d.f) do METODO.Destroy(f) end; o.Parent = nil; d.morto = true; for _, q in d.s do table.clear(q.l) end end
function METODO.Clone(o) local function c(x) local d = D[x]; local n = cria(d.c); local e = D[n]; for k, v in d.p do e.p[k] = v end; for k, v in d.a do e.a[k] = v end; for _, f in d.f do c(f).Parent = n end; return n end; return c(o) end
function METODO.GetPropertyChangedSignal(o, n) local m = membro(D[o].c, n); if not m or m.k ~= "P" then error(`{n} nao existe em {D[o].c}`, 2) end; if n:sub(1, 8) == "Absolute" then M.vigia[o] = M.vigia[o] or {} end; return sinal(o, "@" .. n) end
function METODO.GetAttribute(o, n) return D[o].a[n] end
function METODO.SetAttribute(o, n, v) assert(type(n) == "string" and n:match("^[%w_]+$"), "atributo invalido: " .. tostring(n)); local t = typeof(v); assert(({ string = 1, number = 1, boolean = 1, Color3 = 1, Vector3 = 1, Vector2 = 1, UDim2 = 1, ["nil"] = 1, EnumItem = 1, CFrame = 1 })[t], "tipo de atributo nao aceito: " .. t); local d = D[o]; if d.a[n] == v then return end; d.a[n] = v; local s = d.s["#" .. n]; if s then s:_dispara() end; s = d.s.AttributeChanged; if s then s:_dispara(n) end end
function METODO.GetAttributes(o) return table.clone(D[o].a) end
function METODO.GetAttributeChangedSignal(o, n) return sinal(o, "#" .. n) end
M.METODO = METODO

-- ---------------------------------------------------------------- animacoes
local TW = {}; local function mistura(a, b, t)
	local y = typeof(a); if y == "number" then return a + (b - a) * t elseif y == "UDim2" or y == "Color3" or y == "Vector2" or y == "Vector3" or y == "CFrame" then return a:Lerp(b, t) elseif y == "UDim" then return rbx.UDim.new(a.Scale + (b.Scale - a.Scale) * t, a.Offset + (b.Offset - a.Offset) * t) elseif y == "Rect" or y == "boolean" then return if t >= 1 then b else a end; error("tipo que nao se anima: " .. y)
end
local TweenInfo = { new = function(t, est, dir, rep, volta, atraso) assert(t == nil or type(t) == "number"); return setmetatable({ Time = t or 1, EasingStyle = est or Enum.EasingStyle.Quad, EasingDirection = dir or Enum.EasingDirection.Out, RepeatCount = rep or 0, Reverses = volta or false, DelayTime = atraso or 0 }, { __type = "TweenInfo" }) end }
function METODO.Create(o, alvo, info, meta) assert(D[o].c == "TweenService" and typeof(alvo) == "Instance" and typeof(info) == "TweenInfo"); for k, v in meta do local m = membro(D[alvo].c, k); if not m or m.k ~= "P" or m.ro == 1 then error(`nao da para animar {D[alvo].c}.{k}`, 2) end; confere(D[alvo].c, k, m, v) end; local t = cria("Tween"); D[t].t = { o = alvo, i = info, m = meta }; return t end
function METODO.Play(o) local d = D[o]; if d.c ~= "Tween" then d.toques = (d.toques or 0) + 1; if d.c == "Sound" then d.p.Playing_ = nil end; return end; local t = d.t; if D[t.o].morto then return end; for q, e in TW do for k in t.m do if q ~= o and e.o == t.o and e.de[k] ~= nil then e.de[k] = nil; e.m2[k] = nil end end end; local de = {}; for k in t.m do de[k] = t.o[k] end; TW[o] = { o = t.o, i = t.i, de = de, m2 = table.clone(t.m), t0 = agora + t.i.DelayTime } end
function METODO.Cancel(o) TW[o] = nil end
function METODO.Stop() end
local function curva(i, x) return if i.EasingStyle == Enum.EasingStyle.Linear then x elseif i.EasingDirection == Enum.EasingDirection.In then x * x else 1 - (1 - x) * (1 - x) end
local function anda()
	for o, e in table.clone(TW) do
		if D[e.o].morto then TW[o] = nil; continue end; if agora < e.t0 then continue end; local T = math.max(e.i.Time, 1e-4); local x = (agora - e.t0) / T; local voltas = math.floor(x); local ciclos = if e.i.Reverses then 2 else 1
		if e.i.RepeatCount >= 0 and x >= ciclos * (1 + e.i.RepeatCount) then for k, v in e.m2 do e.o[k] = if e.i.Reverses then e.de[k] else v end; TW[o] = nil; sinal(o, "Completed"):_dispara(Enum.PlaybackState.Completed); continue end
		local f = x - voltas; if e.i.Reverses and voltas % 2 == 1 then f = 1 - f end; f = curva(e.i, f); for k, v in e.m2 do e.o[k] = mistura(e.de[k], v, f) end
	end
end

-- ---------------------------------------------------------------- jogo
function M.jogo(op)
	op = op or {}; local game = cria("DataModel"); local serv = {}; M.game = game; table.clear(M.erros); table.clear(M.avisos); M.pedidosMapa = {}; table.clear(fila); table.clear(TW); agora = 0
	local function servico(n) if not serv[n] then assert(API[n], "servico desconhecido " .. n); local s = cria(n); D[s].p.Name = n; D[s].pai = game; table.insert(D[game].f, s); serv[n] = s end; return serv[n] end; M.servico = servico
	METODO.GetService = function(_, n) return servico(n) end
	local function novaInst(c, pai) if not API[c] then error("classe fora da lista: " .. tostring(c), 2) end; if API[c].ab == 1 then error("nao da para criar " .. c, 2) end; M.usados[c] = true; local o = cria(c); if pai then o.Parent = pai end; return o end
	M.nova = novaInst
	local UIS, GS, RUN, W = servico("UserInputService"), servico("GuiService"), servico("RunService"), servico("Workspace"); D[UIS].p.TouchEnabled = op.toque == true; D[UIS].p.KeyboardEnabled = op.toque ~= true; D[UIS].p.MouseEnabled = op.toque ~= true; D[UIS].p.GamepadEnabled = op.controle == true
	LIDO.PreferredInput = function() return if op.controle then Enum.PreferredInput.Gamepad elseif op.toque then Enum.PreferredInput.Touch else Enum.PreferredInput.KeyboardAndMouse end
	D[UIS].p.MouseDeltaSensitivity = 1; D[GS].p.ReducedMotionEnabled = op.reduz == true; D[GS].p.PreferredTransparency = 1
	local cam = cria("Camera"); D[cam].p.Name = "Camera"; cam.Parent = W; W.CurrentCamera = cam; M.cam = cam; M.tela = op.tela or { 1920, 1080 }; M.borda = op.borda or { 0, 58, 0, 0 }      -- esquerda, alto, direita, baixo
	LIDO.ViewportSize = function() return rbx.Vector2.new(M.tela[1], M.tela[2]) end; LIDO.TopbarInset = function() return rbx.Rect.new(150, 0, M.tela[1], 58) end
	local P = servico("Players"); D[P].p.LocalPlayer = nil
	METODO.GetServerTimeNow = function() return 1000 + agora end; METODO.IsStudio = function() return true end; METODO.IsServer = function() return false end; METODO.IsClient = function() return true end
	METODO.SetCoreGuiEnabled = function(_, t, v) assert(typeof(t) == "EnumItem" and type(v) == "boolean"); M.core = M.core or {}; M.core[t.Name] = v end; METODO.SetCore = function() end
	METODO.PreloadAsync = function(_, L) assert(type(L) == "table") end; METODO.GetFocusedTextBox = function() return M.caixa end; METODO.CaptureFocus = function(o) M.caixa = o; sinal(o, "Focused"):_dispara() end; METODO.ReleaseFocus = function(o, e) if M.caixa == o then M.caixa = nil; sinal(o, "FocusLost"):_dispara(e or false) end end
	METODO.IsKeyDown = function(_, k) return M.teclas[k.Name] == true end; METODO.GetMouseLocation = function() return M.mouse end; M.teclas = {}; M.mouse = rbx.Vector2.new(); METODO.GetInsetArea = nil
	METODO.BindToRenderStep = function(_, n, p, f) M.passos[n] = f end; METODO.UnbindFromRenderStep = function(_, n) M.passos[n] = nil end; M.passos = {}
	METODO.GetStringForKeyCode = function(_, k) return if #k.Name == 1 then k.Name else "" end; METODO.AddItem = function(_, o, t) task.delay(t, function() METODO.Destroy(o) end) end
	METODO.PlayLocalSound = function(_, s) D[s].toques = (D[s].toques or 0) + 1 end; METODO.JSONEncode = function(_, v) return serde.encode("json", v) end; METODO.JSONDecode = function(_, v) return serde.decode("json", v) end
	METODO.GetPlayers = function() local r = {}; for _, f in D[P].f do if D[f].c == "Player" then table.insert(r, f) end end; return r end; METODO.GetPlayerByUserId = function(_, u) for _, f in D[P].f do if D[f].p.UserId == u then return f end end; return nil end
	METODO.RequestStreamAroundAsync = function(_, p) table.insert(M.pedidosMapa, p) end; METODO.GetNameFromUserIdAsync = function(_, u) return "Jogador" .. u end; METODO.GetUserInfosByUserIdsAsync = function(_, L) local r = {}; for _, u in L do table.insert(r, { Id = u, DisplayName = "Jogador" .. u, Username = "jogador" .. u, HasVerifiedBadge = false }) end; return r end
	METODO.InputHoldBegin = function(o) sinal(o, "PromptButtonHoldBegan"):_dispara(M.eu); if o.HoldDuration <= 0 then sinal(o, "Triggered"):_dispara(M.eu) else D[o].seg = task.delay(o.HoldDuration, function() D[o].seg = nil; sinal(o, "PromptButtonHoldEnded"):_dispara(M.eu); sinal(o, "Triggered"):_dispara(M.eu) end) end end
	METODO.InputHoldEnd = function(o) if D[o].seg then task.cancel(D[o].seg); D[o].seg = nil; sinal(o, "PromptButtonHoldEnded"):_dispara(M.eu) end end
	METODO.PivotTo = function(o, cf) D[o].piv = cf end; METODO.GetPivot = function(o) return D[o].piv or (D[o].p.CFrame or rbx.CFrame.new()) end; METODO.GetExtentsSize = function() return rbx.Vector3.new(4, 5.4, 1.4) end; METODO.GetBoundingBox = function(o) return D[o].piv or rbx.CFrame.new(), rbx.Vector3.new(4, 5.4, 1.4) end
	METODO.Raycast = function() return nil end; METODO.LoadAnimation = function() local t = cria("AnimationTrack"); return t end
	-- remotos: cliente e servidor no mesmo processo, com copia dos dados como na rede
	local function copia(v, vis) if type(v) ~= "table" then return v end; if getmetatable(v) then return v end; local r = {}; local num, tex = false, false; for k, x in v do if type(k) == "number" then num = true else tex = true end; r[k] = copia(x) end; if num and tex then error("tabela mista nao atravessa um RemoteEvent") end; return r end
	METODO.FireServer = function(o, ...) local a = table.pack(...); for i = 1, a.n do a[i] = copia(a[i]) end; agenda(agora + .03, coroutine.create(function() sinal(o, "OnServerEvent"):_dispara(M.eu, table.unpack(a, 1, a.n)) end)) end
	METODO.FireClient = function(o, p, ...) assert(typeof(p) == "Instance" and D[p].c == "Player"); local a = table.pack(...); for i = 1, a.n do a[i] = copia(a[i]) end; agenda(agora + .03, coroutine.create(function() if p == M.eu then sinal(o, "OnClientEvent"):_dispara(table.unpack(a, 1, a.n)) end end)) end
	METODO.InvokeServer = function(o, ...) local a = table.pack(...); for i = 1, a.n do a[i] = copia(a[i]) end; task.wait(M.atraso or .05); if M.semServidor then error("sem conexao") end; local f = D[o].cb and D[o].cb.OnServerInvoke; assert(f, "OnServerInvoke vazio"); local r = table.pack(pcall(f, M.eu, table.unpack(a, 1, a.n))); if not r[1] then falha(r[2]); error("erro no servidor") end; for i = 2, r.n do r[i] = copia(r[i]) end; return table.unpack(r, 2, r.n) end
	-- dados salvos
	local lojas = M.lojas or {}; if not op.mantem then lojas = {} end; M.lojas = lojas
	local function loja(tipo) return function(_, n) if M.semDados then error("DataStore desligado no Studio") end; lojas[n] = lojas[n] or {}; local o = cria(tipo); D[o].loja = lojas[n]; return o end end; METODO.GetDataStore = loja("DataStore"); METODO.GetOrderedDataStore = loja("OrderedDataStore")
	METODO.GetAsync = function(o, k) task.wait(.05); if M.semDados then error("503") end; local v = D[o].loja[k]; return if v ~= nil then serde.decode("json", v) else nil end; METODO.SetAsync = function(o, k, v) task.wait(.05); if M.semDados then error("503") end; if D[o].c == "OrderedDataStore" then assert(type(v) == "number" and v % 1 == 0 and v >= 0, "ranking aceita so inteiro positivo") end; D[o].loja[k] = serde.encode("json", v) end
	METODO.UpdateAsync = function(o, k, f) task.wait(.05); if M.semDados then error("503") end; local v = D[o].loja[k]; local n = f(if v ~= nil then serde.decode("json", v) else nil); if n ~= nil then D[o].loja[k] = serde.encode("json", n) end; return n end
	METODO.GetSortedAsync = function(o, asc, n) task.wait(.2); if M.semDados then error("503") end; local r = {}; for k, v in D[o].loja do table.insert(r, { key = k, value = serde.decode("json", v) }) end; table.sort(r, function(a, b) if asc then return a.value < b.value end; return a.value > b.value end); local pg = {}; for i = 1, math.min(n, #r) do pg[i] = r[i] end; local p = cria("DataStorePages"); D[p].pg = pg; return p end; METODO.GetCurrentPage = function(o) return D[o].pg end
	METODO.BindToClose = function(_, f) M.fim = f end; METODO.Kick = function() end; METODO.LoadCharacter = function(o) M.nasce(o) end; METODO.LoadCharacterAsync = METODO.LoadCharacter
	METODO.TakeDamage = function(o, n) o.Health = math.max(0, o.Health - n) end; METODO.Move = function() end; METODO.SetStateEnabled = function() end; METODO.ChangeState = function() end
	-- texto
	local env = { game = game, workspace = W, Instance = { new = novaInst }, Enum = Enum, task = task, TweenInfo = TweenInfo, typeof = typeof, tick = function() return agora end, time = function() return agora end, os = setmetatable({ clock = function() return agora end, time = os.time, date = os.date }, { __index = os }), warn = function(...) local t = {}; for _, v in { ... } do table.insert(t, tostring(v)) end; table.insert(M.ditos, table.concat(t, " ")) end, shared = {} }; M.ditos = {}
	for _, n in { "UDim2", "UDim", "Vector2", "Vector3", "CFrame", "Color3", "ColorSequence", "ColorSequenceKeypoint", "NumberSequence", "NumberSequenceKeypoint", "NumberRange", "Rect", "Font", "Region3", "BrickColor", "PhysicalProperties" } do env[n] = rbx[n] end
	env.RaycastParams = { new = function() return setmetatable({}, { __type = "RaycastParams" }) end }; env.Random = { new = function() return { NextNumber = function(_, a, b) return (a or 0) + math.random() * ((b or 1) - (a or 0)) end, NextInteger = function(_, a, b) return math.random(a, b) end } end }
	local feito = {}; function env.require(m) assert(typeof(m) == "Instance" and D[m].c == "ModuleScript", "require precisa de ModuleScript, veio " .. tostring(m)); if feito[m] then assert(feito[m] ~= "x", "require em circulo: " .. m.Name); return feito[m][1] end; feito[m] = "x"; local v = M.roda(m); feito[m] = { v }; return v end
	function M.roda(s) local e = table.clone(env); e.script = s; return luau.load(luau.compile(D[s].p.Source, { debugLevel = 2 }), { debugName = METODO.GetFullName(s), environment = e })() end
	M.env, M.feito = env, feito
	function M.jogador(nome, id) local p = cria("Player"); D[p].p.Name = nome; D[p].p.DisplayName = nome; D[p].p.UserId = id; local g = cria("PlayerGui"); D[g].p.Name = "PlayerGui"; g.Parent = p; local s = cria("PlayerScripts"); D[s].p.Name = "PlayerScripts"; s.Parent = p; return p end
	function M.nasce(p) local c = cria("Model"); D[c].p.Name = p.Name; for _, n in { "HumanoidRootPart", "Head", "UpperTorso", "LowerTorso" } do local q = cria("Part"); D[q].p.Name = n; q.Parent = c end; local h = cria("Humanoid"); D[h].p.Health = 100; D[h].p.MaxHealth = 100; D[h].p.WalkSpeed = 16; h.Parent = c; local a = cria("Animator"); a.Parent = h; c.PrimaryPart = c.HumanoidRootPart; c.Parent = W; D[p].p.Character = c; sinal(p, "CharacterAdded"):_dispara(c); return c end
	LIDO.Position = function(o, d) if ehUm(d.c, "BasePart") then return (d.p.CFrame or rbx.CFrame.new()).Position end; if ehUm(d.c, "InputObject") then return d.p.Position end; return if d.p.Position ~= nil then d.p.Position else padrao(d.c, "Position") end
	function M.passa(t, quadro) quadro = quadro or 1 / 30; local fim = agora + t; while agora < fim - 1e-6 do local dt = math.min(quadro, fim - agora); agora += dt; table.sort(fila, function(a, b) return a.t < b.t or (a.t == b.t and a.o < b.o) end); local n = 0; while fila[1] and fila[1].t <= agora do n += 1; if n > 20000 then error("tarefa sem fim") end; local f = table.remove(fila, 1); retoma(f.co, table.unpack(f.a, 1, f.a.n)) end; anda(); for _, f in M.passos do f(dt) end; for _, e in { "RenderStepped", "PreSimulation", "Heartbeat" } do local s = D[RUN].s[e]; if s then s:_dispara(dt) end; if e == "PreSimulation" and M.fisica then M.fisica(dt) end end; if M.medidas then M.medidas() end end end
	function M.agora() return agora end
	return game
end
return M
