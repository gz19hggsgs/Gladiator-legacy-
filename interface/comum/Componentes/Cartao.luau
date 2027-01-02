--!nonstrict
-- Cartao de item, pet ou espaco vazio. A raridade muda a cor, o recorte da moldura e o nome escrito nos detalhes.
local Tema, Base, Imagens, Catalogo = require(script.Parent.Parent.Tema), require(script.Parent.Base), require(script.Parent.Parent.Imagens), require(script.Parent.Parent.Catalogo); local cor = Tema.cor
local Ca = {}
function Ca.novo(p: any, clique: any?)
	local o = Base.novo("TextButton", { Name = "Cartao", Text = "", Selectable = true }); for k, v in p do if k ~= "Parent" then o[k] = v end end; local corpo = Base.caixa({ Name = "Corpo", Size = Base.tudo, Position = UDim2.fromScale(.5, .5), AnchorPoint = Vector2.new(.5, .5), Parent = o }); local c = { raiz = o, corpo = corpo }
	local base = Base.novo("Frame", { Name = "Base", BackgroundColor3 = cor.pedraFunda, Size = UDim2.fromScale(.84, .84), Position = UDim2.fromScale(.49, .48), AnchorPoint = Vector2.new(.5, .5), Parent = corpo }, { Base.canto(8) }); local risca = Base.risca(cor.pedraClara, 4); risca.Enabled = not Imagens.tem("molduras"); risca.Parent = base
	local arte = Base.desenho("molduras", "slot", { Name = "Arte", Size = Base.tudo, Parent = corpo }); local luz = Base.risca(cor.ciano, 5); local aro = Base.novo("Frame", { Name = "Escolhido", BackgroundTransparency = 1, Size = UDim2.fromScale(.92, .92), Position = UDim2.fromScale(.49, .48), AnchorPoint = Vector2.new(.5, .5), Visible = false, ZIndex = 5, Parent = corpo }, { Base.canto(10), luz })
	local fig = Base.novo("ImageLabel", { Name = "Figura", Size = UDim2.fromScale(.76, .76), Position = UDim2.fromScale(.49, .47), AnchorPoint = Vector2.new(.5, .5), ZIndex = 2, Visible = false, Parent = corpo }); local nome = Base.texto("", Tema.letra.mini, cor.tinta, { Name = "Nome", Size = UDim2.fromScale(.74, .6), Position = UDim2.fromScale(.49, .47), AnchorPoint = Vector2.new(.5, .5), TextWrapped = true, ZIndex = 2, Visible = false, min = 9, Parent = corpo }, "c")
	local qtd = Base.texto("", Tema.letra.pequeno + 1, cor.claro, { Name = "Quantidade", Size = UDim2.new(.8, 0, 0, 24), Position = UDim2.fromScale(.88, .87), AnchorPoint = Vector2.new(1, 1), ZIndex = 4, sombra = 2.5, Parent = corpo }, "d"); local faixa, etiqueta
	local function marca(t, c_) if t and not faixa then faixa = Base.novo("Frame", { Name = "Marca", Size = UDim2.new(.84, 0, 0, 22), Position = UDim2.fromScale(.49, .06), AnchorPoint = Vector2.new(.5, 0), ZIndex = 3, Parent = corpo }, { Base.canto(5), Base.risca(cor.noite, 2) }); etiqueta = Base.texto("", 17, cor.claro, { Name = "Texto", Size = UDim2.new(1, -6, 1, 0), Position = UDim2.fromOffset(3, 0), min = 10, Parent = faixa }, "c") end; if faixa then faixa.Visible = t ~= nil; if t then etiqueta.Text = t; faixa.BackgroundColor3 = c_ end end end
	-- def = item ou pet do catalogo; op = { n, marca, corMarca, oculto, vazio }
	function c.mostra(def, op)
		op = op or {}; c.def = def; Imagens.poe(arte, "molduras", if def and not op.oculto then "cartao" .. def.rar else "slot"); local r = def and Catalogo.raridade[def.rar]; base.BackgroundColor3 = if def and not op.oculto then cor.pergaminho else cor.pedraFunda; risca.Color = if r then r.cor else cor.pedraClara
		local tem = def ~= nil and Imagens.tem(def.folha); fig.Visible = tem; if tem then Imagens.poe(fig, def.folha, def.id); fig.ImageColor3 = if op.oculto then cor.noite else cor.branco; fig.ImageTransparency = if op.oculto then .35 else 0 end
		nome.Visible = not tem and (def ~= nil or op.vazio ~= nil); nome.Text = if def then (if op.oculto then "Não encontrado" else def.nome) else op.vazio or ""; nome.TextColor3 = if def and not op.oculto then cor.tinta else cor.claroFraco; qtd.Text = if op.n and op.n > 1 then tostring(op.n) else ""; marca(op.marca, op.corMarca or Color3.fromHex("#7a2b30")); fig.Size = if op.marca then UDim2.fromScale(.64, .64) else UDim2.fromScale(.76, .76); fig.Position = UDim2.fromScale(.49, if op.marca then .54 else .47)
	end
	function c.escolhe(v) aro.Visible = v end
	Base.sente(o, corpo); if clique then o.Activated:Connect(function() Tema.toca("clique"); clique(c) end) end; c.mostra(nil); o.Parent = p.Parent; return c
end
return Ca
