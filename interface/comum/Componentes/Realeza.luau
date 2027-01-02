--!nonstrict
-- Pecas da tela de equipamentos: couro roxo, ouro e letra com serifa. Mesmos movimentos e foco do resto da interface.
local Tema, Base, Imagens = require(script.Parent.Parent.Tema), require(script.Parent.Base), require(script.Parent.Parent.Imagens); local hex = Color3.fromHex; local V2, U2, off = Vector2.new, UDim2.new, UDim2.fromOffset; local F = "realeza"
local R = { fonte = Font.fromEnum(Enum.Font.Fantasy), numero = Font.fromEnum(Enum.Font.Merriweather) }
R.cor = { creme = hex("#f6e9cf"), ouro = hex("#edbd63"), ouroVelho = hex("#a8752f"), lilas = hex("#c9b6dc"), fundo = hex("#150d1e"), painel = hex("#1b1126"), celula = hex("#2a183a"), roxo = hex("#5a2c80"), noite = hex("#0d0713"), certo = hex("#a8e58a"), erro = hex("#ff9f93") }; local cor = R.cor
function R.tem() return Imagens.tem(F) end
function R.texto(txt, tam, c, p, lado, alto) p.FontFace = p.FontFace or R.fonte; return Base.texto(txt, tam, c, p, lado, alto) end
local function desenho(nome, p, escala) return Base.desenho(F, nome, p, escala) end; R.desenho = desenho
local foco: any; function R.foco() if not foco or not pcall(function() return foco.Size end) then foco = Base.novo("Frame", { Name = "FocoOuro", BackgroundTransparency = 1, Size = U2(1, 8, 1, 8), Position = off(-4, -4) }, { Base.risca(hex("#fff3c4"), 4), Base.canto(10) }) end; return foco end
local function botao(nome, p) local o = Base.novo("TextButton", { Name = nome, Text = "", Selectable = true }); for k, v in p do if k ~= "Parent" then o[k] = v end end; local c = Base.caixa({ Name = "Corpo", Size = Base.tudo, Position = UDim2.fromScale(.5, .5), AnchorPoint = V2(.5, .5), Parent = o }); return o, c end
-- Botao: "Ouro" para a acao principal, "Roxo" para o resto
local LISO = { Ouro = hex("#a8701f"), Roxo = hex("#26153a") }
function R.botao(txt: string, estilo: string, p: any, clique: any, op: any?)
	op = op or {}; local o, corpo = botao(txt:gsub("[^%w]", ""), p); local base = Base.novo("Frame", { Name = "Base", BackgroundColor3 = LISO[estilo], Size = U2(1, -12, 1, -12), Position = off(6, 5), Parent = corpo }, { Base.canto(8) }); local esc = op.escala or .5; local arte = desenho("botao" .. estilo, { Name = "Arte", Size = Base.tudo, Parent = corpo }, esc); if not R.tem() then Base.risca(cor.ouroVelho, 2).Parent = base end
	local rot = R.texto(txt, op.tam or 27, cor.creme, { Name = "Rotulo", Size = U2(1, -20, 1, -12), Position = off(10, 5), sombra = 1.4, min = 14, TextWrapped = op.quebra == true, Parent = corpo }, "c"); local b = { raiz = o, rotulo = rot, ligado = true, estilo = estilo }
	local function baixo(v) Imagens.poe(arte, F, "botao" .. b.estilo .. (if v then "Baixo" else ""), esc); rot.Position = off(10, if v then 7 else 5) end
	Base.sente(o, corpo, function() baixo(true) end, function() baixo(false) end); o.SelectionImageObject = R.foco(); o.Activated:Connect(function() if not b.ligado then return end; baixo(false); Tema.toca(op.som or "clique"); if clique then clique() end end)
	function b.texto(t) if rot.Text ~= t then rot.Text = t end end
	function b.liga(v) b.ligado = v; o.Interactable = v; o.Selectable = v; arte.ImageTransparency = if v then 0 else .5; base.BackgroundTransparency = if v then 0 else .5; rot.TextTransparency = if v then 0 else .25 end
	function b.pinta(e) if b.estilo ~= e then b.estilo = e; base.BackgroundColor3 = LISO[e]; baixo(false) end end
	o.Parent = p.Parent; return b
end
-- Aba e opcao de filtro: acesa quando escolhida
function R.aba(txt: string, p: any, clique: any, tam: number?)
	local o, corpo = botao(txt, p); local base = Base.novo("Frame", { Name = "Base", BackgroundColor3 = cor.celula, Size = U2(1, -6, 1, -6), Position = off(3, 3), Parent = corpo }, { Base.canto(7) }); local arte = desenho("aba", { Name = "Arte", Size = Base.tudo, Parent = corpo }, .6); local risca = Base.risca(cor.ouroVelho, 2); risca.Enabled = not R.tem(); risca.Parent = base
	local rot = R.texto(txt, tam or 23, cor.lilas, { Name = "Rotulo", Size = U2(1, -14, 1, -8), Position = off(7, 4), min = 13, Parent = corpo }, "c"); local a = { raiz = o, rotulo = rot, ligada = false }; Base.sente(o, corpo); o.SelectionImageObject = R.foco()
	function a.liga(v) a.ligada = v; Imagens.poe(arte, F, if v then "abaLiga" else "aba", .6); base.BackgroundColor3 = if v then cor.roxo else cor.celula; rot.TextColor3 = if v then cor.creme else cor.lilas end
	function a.texto(t) if rot.Text ~= t then rot.Text = t end end
	a.liga(false); o.Activated:Connect(function() Tema.toca("clique"); clique() end); o.Parent = p.Parent; return a
end
-- Painel grande com moldura de ouro. escala muda a grossura da moldura
function R.quadro(p: any, escala: number?)
	local o = Base.caixa(p); local m = Base.novo("Frame", { Name = "Fundo", BackgroundColor3 = cor.painel, Size = U2(1, -12, 1, -12), Position = off(6, 6), ZIndex = 0, Parent = o }, { Base.canto(14), Base.novo("UIGradient", { Rotation = 90, Color = ColorSequence.new(hex("#ffffff"), hex("#b9a6c9")) }) }); if not R.tem() then Base.risca(cor.ouroVelho, 4).Parent = m end
	if Imagens.tem("couro") then Base.novo("ImageLabel", { Name = "Couro", Image = Imagens.id("couro"), ScaleType = Enum.ScaleType.Tile, TileSize = off(340, 340), ImageColor3 = hex("#e9d6ff"), Size = Base.tudo, Parent = m }, { Base.canto(14) }) end; local arte = desenho("quadro", { Name = "Moldura", Size = Base.tudo, Parent = o }, escala or .5); return o, arte
end
-- Casa de um equipamento na lista
function R.celula(p: any, clique: any?)
	local o, corpo = botao("Celula", p); local c = { raiz = o, corpo = corpo }; local base = Base.novo("Frame", { Name = "Base", BackgroundColor3 = cor.celula, Size = UDim2.fromScale(.88, .88), Position = UDim2.fromScale(.5, .5), AnchorPoint = V2(.5, .5), Parent = corpo }, { Base.canto(8) }); local risca = Base.risca(cor.ouroVelho, 2); risca.Enabled = not R.tem(); risca.Parent = base
	local arte = desenho("celula", { Name = "Arte", Size = Base.tudo, Parent = corpo }); local luz = desenho("aura", { Name = "Raridade", Size = UDim2.fromScale(.86, .86), Position = UDim2.fromScale(.5, .5), AnchorPoint = V2(.5, .5), ImageTransparency = .45, ZIndex = 2, Visible = false, Parent = corpo })
	local fig = Base.novo("ImageLabel", { Name = "Figura", Size = UDim2.fromScale(.80, .80), Position = UDim2.fromScale(.5, .5), AnchorPoint = V2(.5, .5), ZIndex = 3, Visible = false, Parent = corpo }); local nome = R.texto("", 18, cor.creme, { Name = "Nome", Size = UDim2.fromScale(.74, .7), Position = UDim2.fromScale(.5, .5), AnchorPoint = V2(.5, .5), TextWrapped = true, ZIndex = 3, Visible = false, min = 9, Parent = corpo }, "c")
	local faixa, etiqueta; local trava = desenho("cadeado", { Name = "Cadeado", Size = UDim2.fromScale(.30, .30), Position = UDim2.fromScale(.90, .90), AnchorPoint = V2(1, 1), ZIndex = 5, Visible = false, Parent = corpo }); local semTrava
	local function marca(t) if t and not faixa then faixa = Base.novo("Frame", { Name = "Marca", BackgroundColor3 = hex("#9a641c"), Size = U2(.80, 0, 0, 24), Position = UDim2.fromScale(.5, .91), AnchorPoint = V2(.5, 1), ZIndex = 5, Parent = corpo }, { Base.canto(5), Base.risca(hex("#2a1606"), 2) }); etiqueta = R.texto("", 20, cor.creme, { Name = "Texto", Size = U2(1, -6, 1, 0), Position = off(3, 0), min = 10, sombra = 1, Parent = faixa }, "c") end; if faixa then faixa.Visible = t ~= nil; if t then etiqueta.Text = t end end end
	function c.mostra(d, op, rar)      -- op = { marca, preso }
		op = op or {}; c.def = d; local tem = d ~= nil and Imagens.tem(d.folha); fig.Visible = tem; if tem then Imagens.poe(fig, d.folha, d.id); fig.ImageColor3 = if op.preso then hex("#6b5d7c") else Tema.cor.branco end; nome.Visible = not tem; nome.Text = if d then d.nome else op.vazio or ""; luz.Visible = d ~= nil and R.tem(); if rar then luz.ImageColor3 = rar.cor; if not R.tem() then risca.Color = rar.cor end end
		marca(op.marca); local preso = op.preso == true; trava.Visible = preso and R.tem(); if preso and not R.tem() then marca("Falta ter") end
	end
	function c.escolhe(v) Imagens.poe(arte, F, if v then "celulaLuz" else "celula"); arte.Size = if v then UDim2.fromScale(1.05, 1.05) else Base.tudo; arte.Position = if v then UDim2.fromScale(-.025, -.025) else UDim2.fromOffset(0, 0); if not R.tem() then risca.Thickness = if v then 5 else 2 end end
	Base.sente(o, corpo); o.SelectionImageObject = R.foco(); if clique then o.Activated:Connect(function() Tema.toca("clique"); clique(c) end) end; o.Parent = p.Parent; return c
end
-- Placa com o nome da raridade
function R.etiqueta(p: any, tam: number?)
	local o = Base.caixa(p); local miolo = desenho("etiquetaMiolo", { Name = "Miolo", Size = Base.tudo, Parent = o }, .8); local liso = Base.novo("Frame", { Name = "Base", Size = U2(.7, 0, .8, 0), Position = UDim2.fromScale(.15, .1), Visible = not R.tem(), Parent = o }, { Base.canto(8) }); local arte = desenho("etiqueta", { Name = "Arte", Size = Base.tudo, Parent = o }, .8)
	local t = R.texto("", tam or 25, cor.creme, { Name = "Texto", Size = U2(1, -72, 1, -6), Position = off(36, 3), min = 13, sombra = 1.4, Parent = o }, "c"); return { raiz = o, texto = t, poe = function(nome, c) t.Text = nome; local e = c:Lerp(cor.noite, .46); miolo.ImageColor3 = e; liso.BackgroundColor3 = e end, mede = function(h) miolo.SliceScale = h / 56; arte.SliceScale = h / 56 end }
end
function R.divisor(p: any) local o = desenho("divisor", p); o.ScaleType = Enum.ScaleType.Stretch; if not R.tem() then local l = Base.novo("Frame", { Name = "Linha", BackgroundColor3 = cor.ouroVelho, Size = U2(1, 0, 0, 2), Position = UDim2.fromScale(0, .5), Parent = o }); l.Visible = true end; return o end
-- Linha de atributo: caixa de ouro com o desenho, nome e numero
function R.atributo(pai: any, id: string, rotulo: string)
	local o = Base.caixa({ Name = id, Parent = pai }); local cx = desenho("caixa", { Name = "Caixa", AnchorPoint = V2(0, .5), Position = UDim2.fromScale(0, .5), Visible = R.tem(), Parent = o }); desenho(id, { Name = "Desenho", Size = UDim2.fromScale(.62, .62), Position = UDim2.fromScale(.5, .5), AnchorPoint = V2(.5, .5), ZIndex = 2, Parent = cx }); local nome = R.texto(rotulo, 27, cor.creme, { Name = "Nome", min = 13, Parent = o }); local num = R.texto("", 25, cor.creme, { Name = "Valor", FontFace = R.numero, AnchorPoint = V2(1, 0), Position = UDim2.fromScale(1, 0), min = 13, Parent = o }, "d")
	local linha = Base.novo("Frame", { Name = "Linha", BackgroundColor3 = cor.ouroVelho, BackgroundTransparency = .45, Size = U2(1, 0, 0, 1), Position = U2(0, 0, 1, -1), Parent = o }); local a = { raiz = o, nome = nome, num = num, linha = linha }
	function a.mede(h, letra, larg) local q = if R.tem() then math.min(h - 6, 50) else 0; cx.Size = off(q, q); nome.Position = off(q + 12, 0); nome.Size = U2(1, -q - 16 - (larg or 86), 1, 0); num.Size = U2(0, larg or 86, 1, 0); nome.TextSize = letra; a.letra = letra end
	return a
end
return R
