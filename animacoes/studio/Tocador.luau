--!nocheck
--!native
-- Toca as animacoes em um personagem R15, sem publicar nada no Roblox. Le a pose dos Dados, mistura as camadas e escreve nas juntas.
--   local t = Tocador.novo(personagem)                        juntas de verdade (Motor6D ou AnimationConstraint)
--   local t = Tocador.novo(boneco, { direto = true })         boneco de vitrine ou de ViewportFrame: move as partes sem fisica
--   t:arma(Leitor.abrir(Dados.KatanaOni), modelo)             modelo que o Encaixe colocou no corpo
--   t:toca("leve1")   t:passo(dt)
-- Camadas, de baixo para cima: passos e repouso > postura (defender, mirar) > acao (golpe, sacar, inspecionar).
local Leitor = require(script.Parent.Leitor); local T = {}; T.__index = T; local ler, trilhas = Leitor.ler, Leitor.trilhas
local NOMES = { "LowerTorso", "UpperTorso", "Head", "LeftUpperArm", "LeftLowerArm", "LeftHand", "LeftUpperLeg", "LeftLowerLeg", "LeftFoot", "RightUpperArm", "RightLowerArm", "RightHand", "RightUpperLeg", "RightLowerLeg", "RightFoot" }; T.NOMES = NOMES
local PAI = { 0, 1, 2, 2, 4, 5, 1, 7, 8, 2, 10, 11, 1, 13, 14 }; local PERNA = { [7] = true, [8] = true, [9] = true, [13] = true, [14] = true, [15] = true }; local ID, ZERO = CFrame.identity or CFrame.new(), Vector3.new()
local GARRA = CFrame.new(0, -.15, 0) * CFrame.Angles(math.rad(-90), 0, 0); local PERNA_BASE, TRONCO = 1.363 + 1.301 + .312, { UpperTorso = Vector3.new(1.943, 1.698, 1.004), LowerTorso = Vector3.new(1.991, .401, 1.004) }
local MAO = { D = 12, E = 6 }; local macio = function(u) u = math.clamp(u, 0, 1); return u * u * (3 - 2 * u) end
-- ------------------------------------------------------------------ corpo
local function acha(c)
	local r, n = {}, 0; for i, nome in NOMES do local p = c:FindFirstChild(nome); if p and p:IsA("BasePart") then r[i] = { parte = p }; n += 1 end end; if n < 15 then return nil end
	for _, j in c:GetDescendants() do
		local filha, c0, c1; if j:IsA("Motor6D") then filha, c0, c1 = j.Part1, j.C0, j.C1 elseif j:IsA("AnimationConstraint") and j.Attachment0 and j.Attachment1 then filha, c0, c1 = j.Attachment1.Parent, j.Attachment0.CFrame, j.Attachment1.CFrame end
		if filha and filha.Parent == c then for i, nome in NOMES do if r[i].parte == filha and not r[i].junta then r[i].junta = j; r[i].c0, r[i].c1 = c0, c1:Inverse(); r[i].volta0 = c0:Inverse(); r[i].volta1 = c1 end end end
	end
	for i = 1, 15 do if not r[i].junta then return nil end end; return r
end
function T.serve(c) return acha(c) ~= nil end      -- R6 ou corpo incompleto: fica com as animacoes normais do Roblox
function T.novo(c, op)
	op = op or {}; local corpo = acha(c); if not corpo then return nil end
	local s = setmetatable({ c = c, corpo = corpo, direto = op.direto, origem = op.origem or ID, peso = if op.direto then 1 else 0, base = {}, postura = {}, acao = {}, cf = table.create(15, ID), fase = 0, mov = 0, mistura = 0, rumo = 0, pitch = 0, vestidas = {}, tempo = 0, porta = if op.direto then 1 else 0,
		estado = { velocidade = 0, rumo = 0, chao = true, sacada = op.direto or false, alerta = false, defesa = false, mira = false, pitch = 0 } }, T)
	local h = 0; for _, i in { 7, 8, 9 } do h += corpo[i].parte.Size.Y end; s.k = h / PERNA_BASE; s.kmao = math.clamp(corpo[12].parte.Size.X / .984, .6, 1.8); s.garra = {}; for lado, i in MAO do local a = corpo[i].parte:FindFirstChild(if lado == "D" then "RightGripAttachment" else "LeftGripAttachment"); s.garra[lado] = if a and a:IsA("Attachment") then a.CFrame else GARRA end
	s.palma = corpo[12].volta1.Position - s.garra.D.Position
	s.d, s.n, s.x = {}, {}, {}; if s.direto then s:_solta(c) end; return s
end
function T:_solta(m)      -- modo direto: guarda as juntas em uma lista e tira da cena, para mover parte por parte
	for _, p in m:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true; p.CanCollide = false end end
	for _, r in self.corpo do if r.junta then pcall(function() r.junta:Destroy() end); r.junta = nil end end
end
-- ------------------------------------------------------------------ equipamento
local function liga(s, item, modelo)
	local e = { item = item, modelo = modelo, peca = {}, mao = {}, ordem = {}, id = item.id }; local porParte = {}
	for _, p in modelo:GetDescendants() do if p:IsA("BasePart") then porParte[p] = {}; e.peca[p.Name] = e.peca[p.Name] or { parte = p } end end
	for _, j in modelo:GetDescendants() do if j:IsA("JointInstance") and j.Part1 and j.Part0 and porParte[j.Part1] then local q = e.peca[j.Part1.Name]; if q and q.parte == j.Part1 then q.junta = j; q.c0, q.c1, q.pai = j.C0, j.C1, j.Part0; q.motor = j:IsA("Motor6D"); q.volta = if j:GetAttribute("Gira") then math.rad(j:GetAttribute("Gira")) else nil; q.encaixe = j.Name == "Encaixe" end end end
	for lado, d in item.mao do local q = e.peca[d.peca]; if q and q.junta then local a = q.parte:FindFirstChild(d.pegada); q.c1 = if a then a.CFrame else q.c1; local cold; if d.coldre then local v = d.coldre[2]; local i = table.find(NOMES, d.coldre[1]); local z = s.corpo[i].parte.Size / TRONCO[d.coldre[1]]; cold = { i, CFrame.new(v[1] * z.X, v[2] * z.Y, v[3] * z.Z, v[4], v[5], v[6], v[7], v[8], v[9], v[10], v[11], v[12]) } end; e.mao[lado] = { q = q, coldre = cold, mao = MAO[lado], u = 1 } end end
	local feitas = {}; for _, r in s.corpo do feitas[r.parte] = true end      -- ordem: cada peca depois da peca que a segura
	for _ = 1, 10 do for _, q in e.peca do if q.pai and not feitas[q.parte] and feitas[q.pai] then feitas[q.parte] = true; table.insert(e.ordem, q) end end end
	if item.fio and e.peca[item.fio.peca] then local f = item.fio; local q = e.peca[item.fio.peca]; local base = e.peca[item.mao[next(item.mao)].peca]; local v3 = function(t) return Vector3.new(t[1], t[2], t[3]) end
		e.fio = { a = v3(f.a), b = v3(f.b), m0 = v3(f.m0), m1 = v3(f.m1), arco = f.arco, corda = q, base = base, k = s.kmao, partes = {} }; e.fio.pv = v3(f.pv); e.fio.modelo = base.parte.PivotOffset      -- do eixo da parte para o eixo do modelo
		for i = 1, 2 do local p = Instance.new("Part"); p.Name = "FioDaCorda"; p.Size = Vector3.new(.07, .07, 1); p.Color = Color3.fromRGB(239, 230, 210); p.Material = Enum.Material.SmoothPlastic; p.CanCollide = false; p.CanTouch = false; p.CanQuery = false; p.Massless = true; p.Transparency = 1; p.CastShadow = false; p.Anchored = s.direto or false; local w; if not s.direto then w = Instance.new("Weld"); w.Part0 = base.parte; w.Part1 = p; w.Parent = p end; p.Parent = modelo; e.fio.partes[i] = { p = p, w = w } end
	end
	if s.direto then for _, p in modelo:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true; p.CanCollide = false end end; for _, q in e.peca do if q.junta then q.junta:Destroy(); q.junta = nil end end end; return e
end
function T:arma(item, modelo)      -- arma principal. Sem modelo: tira
	self.a = if modelo then liga(self, item, modelo) else nil; self.postura = {}; self.acao = {}; self.base = {}; if not modelo then self.estado.sacada = false end
end
function T:segundo(item, modelo) self.b = if modelo then liga(self, item, modelo) else nil end      -- escudo na outra mao, junto com arma de uma mao
function T:veste(item, modelo) self.vestidas[item.id] = if modelo then liga(self, item, modelo) else nil end
function T:tira(id) self.vestidas[id] = nil; if self.a and self.a.id == id then self:arma() end; if self.b and self.b.id == id then self.b = nil end; for _, l in { self.acao, self.postura, self.base } do for i = #l, 1, -1 do if l[i].clipe and l[i].clipe.item.id == id then table.remove(l, i) end end end end
-- ------------------------------------------------------------------ vozes
local VOLTA = math.pi * 2; local function eixoDe(A, B) local e, g = (A:Inverse() * B):ToAxisAngle(); if g > math.pi then return -e, VOLTA - g end; return e, g end
local function amostra(s, c, t, p)
	local tr = trilhas(c); for i = 1, 15 do local x = tr[i - 1]; p[i] = if x then ler(x, t) else ID end; p.raiz = if tr[15] then ler(tr[15], t) else ZERO; p[2] = p[1] * p[2]      -- o tronco de cima fica guardado em relacao ao chao, para as pernas poderem andar sozinhas
	for k, i in { dp = 16, ep = 17, ad = 24, ae = 25 } do p[k] = if tr[i] then ler(tr[i], t) else (if i < 20 then ZERO else nil) end; p.dr = if tr[18] then ler(tr[18], t) else ID; p.er = if tr[19] then ler(tr[19], t) else ID
	p.pd = if tr[20] then ler(tr[20], t) else 1; p.pe = if tr[21] then ler(tr[21], t) else 1; p.wd = if tr[22] then ler(tr[22], t) else 0; p.we = if tr[23] then ler(tr[23], t) else 0; p.puxa = if tr[26] then ler(tr[26], t) else 0; p.item = c.item; return p
end
local function voz(lista, clipe, entra, op) local v = { clipe = clipe, t = 0, antes = -1, w = if entra <= 0 then 1 else 0, alvo = 1, vel = if entra <= 0 then 1e3 else 1 / entra, ritmo = 1, lado = {} }; for k, x in op or {} do v[k] = x end; table.insert(lista, v); return v end
function T:clipe(nome, id) for _, e in { self.a, self.b } do if e and (not id or e.id == id) and e.item.clipe[nome] then return e.item.clipe[nome] end end; for _, e in self.vestidas do if (not id or e.id == id) and e.item.clipe[nome] then return e.item.clipe[nome] end end; return nil end
function T:_longe(c, t)      -- quanto os bracos tem de girar daqui ate o comeco da animacao: quanto mais longe, mais macia a entrada
	if not self.n or not self.n[4] then return 0 end; self.z = amostra(self, c, t, self.z or {}); local m = 0; for _, i in { 2, 4, 5, 6, 10, 11, 12 } do local _, g = eixoDe(self.n[i], self.z[i]); m = math.max(m, g * (if i == 6 or i == 12 then .6 else 1)) end; for _, k in { "ad", "ae" } do local x, y = self.n[k], self.z[k]; if x and y then m = math.max(m, (x - y).Magnitude * 1.5) end end; return math.max(m, math.abs(self.n.we - self.z.we) * 2.2, math.abs(self.n.wd - self.z.wd) * 2.2)
end
function T:toca(nome, op)      -- acao de uma vez. op: entra (segundos de transicao), ritmo, id, laco
	op = op or {}; local c = self:clipe(nome, op.id); if not c then return nil end; local entra = op.entra or (if #self.acao > 0 then .07 else .1); if entra > 0 then entra = math.max(entra, math.min(if self:tocando() == "inspecionar" then .32 else .24, self:_longe(c, op.t or 0) / 12)) end; local v = voz(self.acao, c, entra, { ritmo = op.ritmo or 1, laco = op.laco or c.c, t = op.t or 0, sai = op.sai or .16, segura = op.segura }); self.nova = v; return v, c.d / v.ritmo
end
function T:para(sai) for _, v in self.acao do v.alvo = 0; v.vel = 1 / (sai or .18) end end
function T:tocando() local v = self.acao[#self.acao]; if v and v.alvo > 0 and not (v.segura and v.fim) then return v.clipe.n, v.t, v.clipe.d, v end; return nil end
local function anda_(s, lista, dt, guarda_)      -- avanca o tempo e os pesos. A voz que cobre tudo apaga as de baixo
	for i = #lista, 1, -1 do local v = lista[i]; v.w = if v.alvo > v.w then math.min(v.alvo, v.w + dt * v.vel) else math.max(v.alvo, v.w - dt * v.vel); if v.w <= 0 and v.alvo <= 0 then table.remove(lista, i) end end
	for i = #lista, 2, -1 do if lista[i].w >= 1 then for _ = 1, i - 1 do table.remove(lista, 1) end; break end end
	for _, v in lista do if v.clipe then v.antes = v.t; v.t += dt * v.ritmo; local d = v.clipe.d; if v.laco or v.clipe.c then if v.t >= d then v.t %= d; v.antes -= d end elseif v.t >= d then v.t = d; if v.segura then v.fim = true elseif not guarda_ and v.alvo > 0 then v.alvo = 0; v.vel = 1 / (v.sai or .16); v.fim = true end end end end
end
local function avisa(s, v) if s.aoEvento and v.clipe then for _, e in v.clipe.e do if e[2] > v.antes and e[2] <= v.t then s.aoEvento(e[1], v, e[2]) end end end end
-- ------------------------------------------------------------------ pose
-- gira de A para B pelo mesmo lado do quadro anterior: quando as duas poses ficam quase opostas, o braco nao pula para o outro lado
local function vira(lado, i, A, B, w)
	if w >= 1 then return B end; local eixo, g = eixoDe(A, B); local era = lado[i]; if era and g > 1.5 and (-eixo * (VOLTA - g) - era).Magnitude < (eixo * g - era).Magnitude then eixo = -eixo; g = VOLTA - g end; lado[i] = eixo * g; return A * CFrame.fromAxisAngle(eixo, g * w)
end
local function junta_(a, b, w, pw, lado, arma)      -- poe a pose b por cima da a. w = parte de cima, pw = pernas e quadril, lado = lembranca de para onde cada junta girava
	if pw > 0 then a[1] = a[1]:Lerp(b[1], pw); a.raiz = a.raiz:Lerp(b.raiz, pw); for i = 7, 9 do a[i] = a[i]:Lerp(b[i], pw); a[i + 6] = a[i + 6]:Lerp(b[i + 6], pw) end end
	if w > 0 then a[2] = a[2]:Lerp(b[2], w); a[3] = a[3]:Lerp(b[3], w); for i = 4, 6 do if lado then a[i] = vira(lado, i, a[i], b[i], w); a[i + 6] = vira(lado, i + 6, a[i + 6], b[i + 6], w) else a[i] = a[i]:Lerp(b[i], w); a[i + 6] = a[i + 6]:Lerp(b[i + 6], w) end end
		if arma then a.dp, a.ep, a.dr, a.er = a.dp:Lerp(b.dp, w), a.ep:Lerp(b.ep, w), if lado then vira(lado, 16, a.dr, b.dr, w) else a.dr:Lerp(b.dr, w), if lado then vira(lado, 17, a.er, b.er, w) else a.er:Lerp(b.er, w); for _, k in { "pd", "pe", "wd", "we", "puxa" } do a[k] += (b[k] - a[k]) * w end; for _, k in { "ad", "ae" } do a[k] = if a[k] and b[k] then a[k]:Lerp(b[k], w) else (if w > .5 then b[k] or a[k] else a[k] or b[k]) end end end
end
local function copia(a, b) for k, v in b do a[k] = v end end
local function pecas(s, e, P, v, w)      -- pecas soltas: cordas, aneis, capa do livro, armadura vindo ate o corpo
	local tr = trilhas(v.clipe); for i, n in e.item.pecas do local a, b = tr[28 + 2 * i], tr[29 + 2 * i]; if a or b or P[n] then local cf = (if b then ler(b, v.t) else ID) + (if a then ler(a, v.t) else ZERO); P[n] = (P[n] or ID):Lerp(cf, w) end end
	if w > .5 then local some = nil; if v.clipe.s then some = {}; for _, x in v.clipe.s do if v.t >= x[2] and v.t < x[3] then some[x[1]] = true end end end; P._some = some end
end
function T:_base(dt)      -- escolhe o que o corpo faz embaixo de tudo: repouso, guarda, passos, salto
	local e, a = self.estado, self.a; local it = a and a.item; if not it or it.uso ~= "segurar" and not it.clipe.guarda then return nil end; local v = math.abs(e.velocidade); local movendo = v > .6 and e.chao
	self.mov += ((if movendo then 1 else 0) - self.mov) * math.min(1, dt * 12); local quer
	if not e.chao then quer = if e.subindo then "saltar" else "cair" elseif movendo then quer = "passo" elseif e.alerta then quer = "guarda" else quer = "descanso" end
	local topo = self.base[#self.base]; local nome = topo and topo.nome
	if quer == "cair" and nome == "saltar" and topo.t < topo.clipe.d - .02 then quer = "saltar" end
	if (quer == "guarda" or quer == "descanso") and nome == "cair" then quer = "pousar" elseif (quer == "guarda" or quer == "descanso") and nome == "pousar" and topo.t < topo.clipe.d - .05 then quer = "pousar" end
	if nome ~= quer then if quer == "passo" then voz(self.base, nil, if nome then .16 else 0, { nome = "passo" }); if nome ~= "cair" then self.fase = .02 end elseif it.clipe[quer] then voz(self.base, it.clipe[quer], if not nome then 0 elseif quer == "saltar" then .1 elseif quer == "pousar" then .06 elseif quer == "descanso" then .35 else .2, { nome = quer }) end end
	local alvo = math.clamp((v - 11) / 7, 0, 1); self.mistura += (alvo - self.mistura) * math.min(1, dt * 7); local rumo, sinal = e.rumo or 0, 1; if math.abs(rumo) > 1.75 then sinal = -1; rumo -= math.sign(rumo) * math.pi end; self.rumo += (rumo - self.rumo) * math.min(1, dt * 10)
	local A, C = it.clipe.andar, it.clipe.correr; local passo = (A.a or 5.6) + ((C.a or 10.6) - (A.a or 5.6)) * self.mistura; local antes = self.fase; self.fase += sinal * math.min(v * dt / (passo * self.k), dt * 3.2)
	if movendo and self.aoPasso and math.floor(antes * 2 - .1) ~= math.floor(self.fase * 2 - .1) then self.aoPasso(math.floor(self.fase * 2 - .1) % 2, self.mistura) end; self.fase %= 1
end
function T:_lebase(v, p)
	if v.nome ~= "passo" then return amostra(self, v.clipe, v.t, p) end; local it = self.a.item; local A, C = it.clipe.andar, it.clipe.correr; local m = self.mistura
	if m > .98 then amostra(self, C, self.fase * C.d, p) else amostra(self, A, self.fase * A.d, p); if m > .02 then self.y = self.y or {}; amostra(self, C, self.fase * C.d, self.y); junta_(p, self.y, m, m, nil, true) end end
	if math.abs(self.rumo) > .01 then local R = CFrame.Angles(0, self.rumo, 0); p[1] = R * p[1]; p.raiz = R * p.raiz end; return p
end
-- ------------------------------------------------------------------ um quadro
function T:passo(dt)
	dt = math.min(dt, .1); self.tempo += dt; local s, e, corpo = self, self.estado, self.corpo; local a = self.a; self:_base(dt)
	-- postura: defender ou mirar enquanto o botao esta apertado
	local quer = if e.defesa then "defesa" elseif e.mira then "mirar" else nil; local topo = self.postura[#self.postura]; if topo and topo.alvo <= 0 then topo = nil end
	if (topo and topo.nome) ~= quer then for _, v in self.postura do if not quer then v.alvo = 0; v.vel = 1 / .18 end end; local c = quer and a and a.item.clipe[quer]; if c then voz(self.postura, c, .13, { nome = quer, laco = true }) end end
	anda_(s, self.base, dt, true); anda_(s, self.postura, dt, true); anda_(s, self.acao, dt); for _, l in { self.acao, self.postura, self.base } do local v = l[#l]; if v then avisa(s, v) end end
	-- junta as camadas
	local n = self.n; local tem = false; for _, v in self.base do if not tem then self:_lebase(v, n); tem = true else junta_(n, self:_lebase(v, self.x), v.w, v.w, v.lado, true) end end
	local P = {}; local pa = {}; if a then P[a.id] = pa end; for _, v in self.base do local c = v.clipe or (a and a.item.clipe[if self.mistura > .5 then "correr" else "andar"]); if c and a and #a.item.pecas > 0 then pecas(s, a, pa, if v.clipe then v else { clipe = c, t = self.fase * c.d }, v.w) end end
	local forca = 0
	for _, l in { self.postura, self.acao } do for _, v in l do
		local w = macio(v.w); local daArma = a and v.clipe.item.id == a.id; local p = amostra(s, v.clipe, v.t, if tem then self.x else n); if not tem then tem = true; else junta_(n, p, w, w * (1 - self.mov * (if e.chao then 1 else .6)), v.lado, daArma) end
		if not (v.segura and v.fim) then forca = math.max(forca, w) end; local dono = if daArma then a else self.vestidas[v.clipe.item.id]; if dono and (#dono.item.pecas > 0 or v.clipe.s) then P[dono.id] = P[dono.id] or {}; pecas(s, dono, P[dono.id], v, w) end
	end end
	-- escudo na outra mao: o braco esquerdo e dele
	if self.b and tem then local it = self.b.item; local nome = if e.defesa then "defesa" elseif self.mov > .5 then (if self.mistura > .5 then "correr" else "andar") elseif e.alerta then "guarda" else "descanso"; self.tb = (self.tb or 0) + dt; local c = it.clipe[nome]; if self.nb ~= nome then self.nb = nome; self.wb = 0 end; self.wb = math.min(1, (self.wb or 0) + dt * 6); local p = amostra(s, c, if nome == "andar" or nome == "correr" then self.fase * c.d else self.tb % c.d, self.x); self.eb = self.eb or { p[4], p[5], p[6], p.ep, p.er }; local b = self.eb; for i = 1, 3 do b[i] = b[i]:Lerp(p[i + 3], self.wb); n[i + 3] = b[i] end; b[4] = b[4]:Lerp(p.ep, self.wb); b[5] = b[5]:Lerp(p.er, self.wb) end
	local quero = if e.fora then 0 elseif e.sacada or self.direto then 1 else forca; if quero < self.peso then self.peso = math.max(quero, self.peso - dt / .22) else self.peso = math.min(quero, self.peso + dt / (if self.acao[1] then .12 else .2)) end; local W = if tem then macio(self.peso) else 0; if W <= 0 and not self.direto then for i = #self.acao, 1, -1 do if self.acao[i].segura and self.acao[i].fim then table.remove(self.acao, i) end end end
	-- mira para cima e para baixo: o tronco acompanha a camera
	self.pitch += ((if e.mira then e.pitch else 0) - self.pitch) * math.min(1, dt * 14); if tem and math.abs(self.pitch) > .01 then n[2] = CFrame.Angles(self.pitch * .85, 0, 0) * n[2] end
	-- pose final, com a animacao normal do Roblox por baixo quando a arma esta guardada
	local cf, r = self.cf, self.r or {}; self.r = r; local raiz = if tem then n.raiz * self.k else ZERO
	for i = 1, 15 do
		local nova = if tem then (if i == 2 then n[1]:Inverse() * n[2] else n[i]) else ID; if i == 1 and tem then nova += raiz end
		if W < 1 and not self.direto then local q = corpo[i]; local velha = q.junta.Transform; if q.minha and velha == q.minha then velha = q.fundo or ID else q.fundo = velha end; if W <= 0 then nova = velha elseif W < 1 then self.lw = self.lw or {}; nova = vira(self.lw, i, velha.Rotation, nova.Rotation, W) + velha.Position:Lerp(nova.Position, W) end elseif self.lw then self.lw[i] = nil end; r[i] = nova
		local pai = PAI[i]; cf[i] = (if pai == 0 then ID else cf[pai]) * corpo[i].c0 * nova * corpo[i].c1
	end
	-- armas: presas a mao, ou no corpo quando guardadas
	local lugar = {}; self.lugar = lugar
	local function poeArma(d, lado, dp, dr, posse) if not d then return end; local h = cf[MAO[lado]]; local naMao = h * self.garra[lado] * CFrame.new(dp * self.kmao) * dr; if d.coldre then local u = math.clamp(posse * 4, 0, 1) * self.porta; d.u = u; if u < 1 then local g = cf[d.coldre[1]] * d.coldre[2]; naMao = if u <= 0 then g else g:Lerp(naMao, u) end elseif W <= 0 then naMao = h * self.garra[lado] end; d.w = naMao; d.c0 = h:Inverse() * naMao; lugar[lado] = naMao end
	local dona = false; for _, v in self.acao do if a and v.clipe.item.id == a.id then dona = true end end; local pode = e.sacada or dona or self.direto; local abre = if tem and W > 0 and pode then 1 else 0; self.porta = if self.porta < abre then math.min(abre, self.porta + dt * 8) else math.max(abre, self.porta - dt * 8)
	if a then if tem then poeArma(a.mao.D, "D", n.dp, n.dr, n.pd); poeArma(a.mao.E, "E", n.ep, n.er, n.pe) else poeArma(a.mao.D, "D", ZERO, ID, 0); poeArma(a.mao.E, "E", ZERO, ID, 0) end end
	if self.b then poeArma(self.b.mao.E, "E", if self.eb then self.eb[4] else ZERO, if self.eb then self.eb[5] else ID, if e.sacada and tem then 1 else 0) end
	-- a segunda mao vai ate o cabo, mesmo em corpo de outro tamanho
	if a and tem and W > 0 and pode then for _, x in { { "E", n.we, n.ae, "D", 4 }, { "D", n.wd, n.ad, "E", 10 } } do if x[2] > .01 and x[3] and a.mao[x[4]] and a.mao[x[4]].w and not (self.b and x[1] == "E") then self:_alcanca(x[5], a.mao[x[4]].w * (x[3] * self.kmao), x[2] * W, x[1]) end end end
	if self.direto then self:_poe(P) else self:_escreve(P, W) end; self:_fio(n, tem and W > 0)
end
function T:_alcanca(i, alvo, w, lado)      -- dois ossos: ombro e cotovelo levam o punho ate o alvo sem mudar o giro da mao
	local cf, corpo = self.cf, self.corpo; local O, C, M = cf[i], cf[i + 1], cf[i + 2]; local S = (O * corpo[i].volta1).Position; local J = (C * corpo[i + 1].volta1).Position; local p0 = (M * corpo[i + 2].volta1).Position; local palma = (M * self.garra[lado]).Position
	local erro = (alvo - palma) * w; if erro.Magnitude < .004 then return end; local P = p0 + erro; local l1, l2 = (J - S).Magnitude, (p0 - J).Magnitude; local d = P - S; local D = math.clamp(d.Magnitude, math.abs(l1 - l2) + .05, l1 + l2 - .005); if d.Magnitude < .01 then return end; d = d.Unit; P = S + d * D
	local fora = (J - S) - d * (J - S):Dot(d); if fora.Magnitude < .01 then fora = O:VectorToWorldSpace(Vector3.new(0, 0, 1)); fora -= d * fora:Dot(d) end; fora = fora.Unit; local x = (l1 * l1 - l2 * l2 + D * D) / (2 * D); local J2 = S + d * x + fora * math.sqrt(math.max(0, l1 * l1 - x * x))
	local function gira(R, de, para) de, para = de.Unit, para.Unit; local eixo = de:Cross(para); local m = eixo.Magnitude; if m < 1e-5 then return R end; return CFrame.fromAxisAngle(eixo / m, math.atan2(m, de:Dot(para))) * R end
	local Ro = gira(O - O.Position, J - S, J2 - S); local Rc = gira(C - C.Position, p0 - J, P - J2); local Rm = M - M.Position
	cf[i] = Ro + (S - Ro * corpo[i].volta1.Position); cf[i + 1] = Rc + (J2 - Rc * corpo[i + 1].volta1.Position); cf[i + 2] = Rm + (P - Rm * corpo[i + 2].volta1.Position)
	for k = i, i + 2 do local pai = PAI[k]; self.r[k] = corpo[k].volta0 * cf[pai]:Inverse() * cf[k] * corpo[k].volta1; self.r[k] -= self.r[k].Position end
end
local function some(q, sim) if q.sumida ~= sim or sim then q.sumida = sim; q.parte.LocalTransparencyModifier = if sim then 1 else 0 end end
function T:_escreve(P, W)
	if W > 0 or self.escreveu then self.escreveu = W > 0; for i = 1, 15 do local q = self.corpo[i]; q.junta.Transform = self.r[i]; q.minha = if W > 0 then self.r[i] else nil end end      -- ultima vez: devolve a pose para quem anima por baixo
	for _, e in { self.a or false, self.b or false } do if e then for _, d in e.mao do local j = d.q.junta; if d.c0 and j and j.Parent then
		if d.coldre and d.u <= 0 then if d.presa ~= 0 then d.presa = 0; j.Part0 = self.corpo[d.coldre[1]].parte; j.C0 = d.coldre[2] end else if d.presa ~= 1 then d.presa = 1; j.Part0 = self.corpo[d.mao].parte end; j.C0 = d.c0 end end end end end
	local function solta(e) local p = P[e.id]; for _, q in e.peca do if not q.junta then continue end; local x = p and p[q.parte.Name]; if x or q.mexida then x = x or ID; q.mexida = p and p[q.parte.Name] ~= nil; if q.motor then q.junta.Transform = x elseif not (q.encaixe and e.item.uso == "segurar") then q.junta.C0 = q.c0 * x end end; some(q, e.guardada or p and p._some and p._some[q.parte.Name] or false) end end
	if self.a then self.a.guardada = self.a.item.uso == "vestir" and self.porta <= 0; solta(self.a) end; if self.b then solta(self.b) end; for _, e in self.vestidas do solta(e) end
end
function T:_poe(P)
	local O = self.origem; local cf = self.cf; local onde = {}; for i = 1, 15 do local w = O * cf[i]; self.corpo[i].parte.CFrame = w; onde[self.corpo[i].parte] = w end; self.onde = onde
	local function solta(e) local p = P[e.id]; for _, q in e.ordem do local x = p and p[q.parte.Name] or ID; local w; for _, d in e.mao do if d.q == q and d.w then w = O * d.w * q.c1:Inverse() end end; w = w or (onde[q.pai] or q.pai.CFrame) * q.c0 * (if q.volta then CFrame.Angles(0, self.tempo * q.volta, 0) else ID) * x * q.c1:Inverse(); onde[q.parte] = w; q.parte.CFrame = w; some(q, p and p._some and p._some[q.parte.Name] or false) end end
	if self.a then solta(self.a) end; if self.b then solta(self.b) end; for _, e in self.vestidas do solta(e) end
end
function T:_fio(n, ativo)      -- a corda esticada: dois fios em V no lugar da corda reta
	local a = self.a; local f = a and a.fio; if not f then return end; local puxa = if ativo then n.puxa else (if f.arco then 0 else 1); local mostra = if f.arco then puxa > .02 else puxa < .98; if f.vibra then f.vibra = math.max(0, f.vibra - .016); puxa += math.sin(self.tempo * 95) * f.vibra * .5; mostra = true; if f.vibra <= 0 then f.vibra = nil end end
	local M = f.modelo; local pv = f.pv; local q = f.corda; if mostra and not (q.sumida == "fio") then q.parte.LocalTransparencyModifier = 1; q.sumida = "fio" elseif not mostra and q.sumida == "fio" then q.parte.LocalTransparencyModifier = 0; q.sumida = false end
	local m = f.m0:Lerp(f.m1, puxa); for i, x in f.partes do local p = x.p; p.Transparency = if mostra then q.parte.Transparency else 1; if mostra then local de, ate = (if i == 1 then f.a else f.b) - pv, m - pv; local l = (ate - de).Magnitude * f.k; local c = M * CFrame.lookAt((de + ate) / 2 * f.k, ate * f.k); p.Size = Vector3.new(.07, .07, l); if x.w then x.w.C0 = c else p.CFrame = (self.onde[f.base.parte] or f.base.parte.CFrame) * c end end end
end
function T:puxa() local a = self.a; if a and a.fio then a.fio.vibra = .25 end end
function T:destroi() for _, e in { self.a or false, self.b or false } do if e then if e.fio then for _, x in e.fio.partes do x.p:Destroy() end end; for _, q in e.peca do pcall(some, q, false) end end end; self.a, self.b, self.vestidas = nil, nil, {} end
return T
