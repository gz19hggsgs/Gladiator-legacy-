--!nonstrict
-- Botoes com nome escrito: botao comum, aba, chave liga/desliga e seletor de opcoes.
local Tema, Base, Imagens = require(script.Parent.Parent.Tema), require(script.Parent.Base), require(script.Parent.Parent.Imagens); local cor = Tema.cor
local Bt = {}; local LISO = { Cobre = Color3.fromHex("#8f4a28"), Pedra = Color3.fromHex("#4f496b"), Vinho = Color3.fromHex("#7a2b30"), Verde = Color3.fromHex("#3d6a31") }
-- Bt.novo("Equipar", "Cobre", { Size = ..., Parent = ... }, funcao, { tam = 25, escala = .5 })
function Bt.novo(txt: string, estilo: string, p: any, clique: any, op: any?)
	op = op or {}; local o = Base.novo("TextButton", { Name = txt:gsub("%W", ""), Text = "", Selectable = true }); for k, v in p do if k ~= "Parent" then o[k] = v end end
	local corpo = Base.caixa({ Name = "Corpo", Size = Base.tudo, Position = UDim2.fromScale(.5, .5), AnchorPoint = Vector2.new(.5, .5), Parent = o }); local base = Base.novo("Frame", { Name = "Base", BackgroundColor3 = LISO[estilo], Size = UDim2.new(1, -8, 1, -9), Position = UDim2.fromOffset(4, 3), Parent = corpo }, { Base.canto(7) })
	local esc = op.escala or .52; local arte = Base.desenho("molduras", "botao" .. estilo, { Name = "Arte", Size = Base.tudo, Parent = corpo }, esc); if not Imagens.tem("molduras") then Base.risca(cor.noite, 2).Parent = base end
	local rot = Base.texto(txt, op.tam or Tema.letra.corpo, cor.claro, { Name = "Rotulo", Size = UDim2.new(1, -24, 1, -12), Position = UDim2.fromOffset(12, 2), sombra = 1.6, Parent = corpo }, "c"); local b = { raiz = o, rotulo = rot, ligado = true, estilo = estilo }
	local function baixo(v) Imagens.poe(arte, "molduras", "botao" .. b.estilo .. (if v then "Baixo" else ""), esc); rot.Position = UDim2.fromOffset(12, if v then 5 else 2) end
	Base.sente(o, corpo, function() baixo(true) end, function() baixo(false) end); o.Activated:Connect(function() if not b.ligado then return end; baixo(false); Tema.toca(op.som or "clique"); if clique then clique() end end)
	function b.texto(t) if rot.Text ~= t then rot.Text = t end end
	function b.liga(v) b.ligado = v; o.Interactable = v; o.Selectable = v; arte.ImageTransparency = if v then 0 else .55; base.BackgroundTransparency = if v then 0 else .55; rot.TextTransparency = if v then 0 else .35 end
	function b.pinta(e) if b.estilo ~= e then b.estilo = e; base.BackgroundColor3 = LISO[e]; baixo(false) end end
	o.Parent = p.Parent; return b
end
-- Aba: nome escrito e, quando existir, a ilustracao da categoria
function Bt.aba(txt: string, p: any, clique: any, figura: string?, tam: number?)
	local o = Base.novo("TextButton", { Name = txt, Text = "", Selectable = true }); for k, v in p do if k ~= "Parent" then o[k] = v end end
	local base = Base.novo("Frame", { Name = "Base", BackgroundColor3 = cor.pedraClara, Size = UDim2.new(1, -8, 1, -4), Position = UDim2.fromOffset(4, 3), Parent = o }, { Base.canto(6) }); local arte = Base.desenho("molduras", "aba", { Name = "Arte", Size = Base.tudo, Parent = o }, .5); local x = 14
	if figura and Imagens.tem("categorias") then Base.desenho("categorias", figura, { Name = "Figura", Size = UDim2.new(1, 0, 1, -8), SizeConstraint = Enum.SizeConstraint.RelativeYY, Position = UDim2.new(0, 8, .5, 0), AnchorPoint = Vector2.new(0, .5), Parent = o }); x = -1 end
	local rot = Base.texto(txt, tam or Tema.letra.pequeno + 2, cor.claro, { Name = "Rotulo", Size = UDim2.new(1, -24, 1, -6), Position = UDim2.fromOffset(12, 3), Parent = o }, if x == -1 then "e" else "c"); local a = { raiz = o, rotulo = rot, ligada = false }
	if x == -1 then function a.mede(h) rot.Position = UDim2.fromOffset(h + 6, 3); rot.Size = UDim2.new(1, -h - 16, 1, -6) end; a.mede(58) end      -- h = altura da aba: o nome comeca depois do desenho
	Base.sente(o); function a.liga(v) a.ligada = v; Imagens.poe(arte, "molduras", if v then "abaLiga" else "aba", .5); base.BackgroundColor3 = if v then cor.pergaminho else cor.pedraClara; rot.TextColor3 = if v then cor.tinta else cor.claro end
	o.Activated:Connect(function() Tema.toca("clique"); clique() end); o.Parent = p.Parent; return a
end
-- Chave: desenho que muda de lado, mais a palavra ao lado
function Bt.chave(valor: boolean, p: any, muda: any, desligado: string?, ligado: string?)
	local o = Base.novo("TextButton", { Name = "Chave", Text = "", Selectable = true }); for k, v in p do if k ~= "Parent" then o[k] = v end end
	local base = Base.novo("Frame", { Name = "Base", Size = UDim2.fromOffset(76, 30), Position = UDim2.new(0, 6, .5, 0), AnchorPoint = Vector2.new(0, .5), Parent = o }, { Base.canto(0, true) }); local arte = Base.desenho("molduras", "chave", { Name = "Arte", Size = UDim2.fromOffset(92, 46), Position = UDim2.new(0, -2, .5, 1), AnchorPoint = Vector2.new(0, .5), Parent = o })
	local rot = Base.texto("", Tema.letra.pequeno + 2, cor.claro, { Name = "Rotulo", Size = UDim2.new(1, -100, 1, 0), Position = UDim2.fromOffset(98, 0), Parent = o }); local c = { raiz = o, valor = valor }; Base.sente(o)
	function c.poe(v) c.valor = v; Imagens.poe(arte, "molduras", if v then "chaveLiga" else "chave"); base.BackgroundColor3 = if v then Color3.fromHex("#2b8f93") else cor.pedraFunda; rot.Text = if v then ligado or "Ligado" else desligado or "Desligado" end
	o.Activated:Connect(function() Tema.toca("clique"); c.poe(not c.valor); muda(c.valor) end); c.poe(valor); o.Parent = p.Parent; return c
end
-- Seletor: uma linha de opcoes, so uma ligada
function Bt.seletor(opcoes: any, valor: any, p: any, muda: any)
	local q = Base.caixa({ Name = "Seletor" }); for k, v in p do if k ~= "Parent" then q[k] = v end end; q.Parent = p.Parent; local s = { raiz = q, valor = valor }; local A = {}; local n = #opcoes
	for i, op in opcoes do A[i] = Bt.aba(op[2], { Size = UDim2.new(1 / n, -6, 1, 0), Position = UDim2.new((i - 1) / n, 3, 0, 0), Parent = q }, function() s.poe(op[1]); muda(op[1]) end) end
	function s.poe(v) s.valor = v; for i, op in opcoes do A[i].liga(op[1] == v) end end; s.poe(valor); return s
end
return Bt
