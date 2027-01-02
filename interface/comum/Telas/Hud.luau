--!nonstrict
-- Vida, estamina, moedas, patente, pet ativo e a coluna de botoes das telas.
local Raiz = script.Parent.Parent; local Tema, Estado, Catalogo, Imagens = require(Raiz.Tema), require(Raiz.Estado), require(Raiz.Catalogo), require(Raiz.Imagens); local Base, Painel, Barra, Botao, Cartao = require(Raiz.Componentes.Base), require(Raiz.Componentes.Painel), require(Raiz.Componentes.Barra), require(Raiz.Componentes.Botao), require(Raiz.Componentes.Cartao); local cor = Tema.cor
local V2, U2, off = Vector2.new, UDim2.new, UDim2.fromOffset; local H = {}
local function milhar(n) local s = tostring(math.floor(n)); while true do local t, k = s:gsub("^(%d+)(%d%d%d)", "%1.%2"); s = t; if k == 0 then return s end end end; H.milhar = milhar
function H.criar(ctx)
	local hud = { nomes = {} }; local pai = ctx.hud
	-- bloco do jogador
	local bl = Base.caixa({ Name = "Jogador", Parent = pai }); local fundo = Painel.hud({ Name = "Painel", Parent = bl }); local medal = Base.caixa({ Name = "Patente", ZIndex = 2, Parent = bl }); Base.novo("Frame", { Name = "Base", BackgroundColor3 = cor.pedraFunda, Size = UDim2.fromScale(.8, .8), Position = UDim2.fromScale(.49, .49), AnchorPoint = V2(.5, .5), Parent = medal }, { Base.canto(0, true) })
	Base.desenho("molduras", "medalhao", { Name = "Aro", Size = Base.tudo, ZIndex = 2, Parent = medal }); local emblema = Base.desenho("espiritos", "Recruta", { Name = "Emblema", Size = UDim2.fromScale(.68, .68), Position = UDim2.fromScale(.49, .48), AnchorPoint = V2(.5, .5), ZIndex = 3, Parent = medal }); local semImg = Base.texto("Recruta", Tema.letra.mini, cor.claro, { Name = "Nome", Size = UDim2.fromScale(.66, .4), Position = UDim2.fromScale(.49, .48), AnchorPoint = V2(.5, .5), TextWrapped = true, Visible = not Imagens.tem("espiritos"), min = 9, ZIndex = 3, Parent = medal }, "c")
	local nome = Base.texto(ctx.eu.DisplayName, Tema.letra.pequeno + 2, cor.claro, { Name = "NomeJogador", sombra = 2, Parent = bl }); local pat = Base.texto("Recruta", Tema.letra.mini + 1, cor.ouro, { Name = "NomePatente", sombra = 2, Parent = bl }, "d"); local vida = Barra.nova({ Name = "Vida", Size = off(300, 42), Parent = bl }, cor.vida); local folego = Barra.nova({ Name = "Estamina", Size = off(270, 32), Parent = bl }, cor.estamina)
	local moeda = Painel.hud({ Name = "Moedas", Parent = pai }, .42); Base.desenho("categorias", "Moeda", { Name = "Figura", Size = off(34, 34), Position = U2(0, 9, .5, -1), AnchorPoint = V2(0, .5), Parent = moeda }); local qtd = Base.texto("0", Tema.letra.pequeno + 2, cor.ouro, { Name = "Valor", Size = U2(1, -58, 1, 0), Position = off(48, -1), sombra = 2, Parent = moeda })
	local pet = Painel.hud({ Name = "Pet", Parent = pai }, .42); local pc = Cartao.novo({ Name = "Figura", Size = off(52, 52), Position = U2(0, 6, .5, 0), AnchorPoint = V2(0, .5), Parent = pet }, function() ctx.abre("Pets") end); local pn = Base.texto("", Tema.letra.mini + 1, cor.claro, { Name = "Nome", Size = U2(1, -72, 1, -8), Position = off(64, 3), TextWrapped = true, sombra = 2, Parent = pet })
	-- botoes das telas: coluna no PC, um so botao no celular
	local col = Base.caixa({ Name = "Telas", Parent = pai }, { Base.fila(6, false, Enum.HorizontalAlignment.Right) }); local dicas = {}
	for i, n in { { "Inventario", "Inventário" }, { "Equipamento", "Equipamento" }, { "Pets", "Pets" }, { "Arena", "Arena" }, { "Ajustes", "Ajustes" } } do
		local q = Base.caixa({ Name = n[1], Size = off(214, 48), LayoutOrder = i, Parent = col }); local b = Botao.novo(n[2], "Pedra", { Size = U2(1, -48, 1, 0), Parent = q }, function() ctx.abre(n[1]) end, { tam = Tema.letra.pequeno + 2, escala = .46 }); hud.nomes[n[1]] = b
		local t = Base.desenho("molduras", "tecla", { Name = "Tecla", Size = off(42, 42), Position = U2(1, -42, .5, -1), AnchorPoint = V2(0, .5), Parent = q }, .5); if not Imagens.tem("molduras") then t.BackgroundTransparency = 0; t.BackgroundColor3 = cor.pergaminho end; dicas[n[1]] = Base.texto("", Tema.letra.pequeno, cor.tinta, { Name = "Letra", Size = U2(1, -8, 1, -12), Position = off(4, 3), min = 9, Parent = t }, "c")
	end
	local menu = Botao.novo("Menu", "Cobre", { Size = off(112, 58), AnchorPoint = V2(1, 0), Parent = pai }, function() ctx.abre("Menu") end)
	local corre = Botao.novo("Correr", "Pedra", { Size = off(112, 58), Parent = pai }, function() ctx.correr() end, { tam = Tema.letra.pequeno + 2 }); function hud.correndo(v) corre.pinta(if v then "Verde" else "Pedra") end
	local ms = Base.desenho("molduras", "tecla", { Name = "Tecla", Size = off(76, 44), Position = U2(0, -82, .5, 0), AnchorPoint = V2(0, .5), Parent = menu.raiz }, .5); if not Imagens.tem("molduras") then ms.BackgroundTransparency = 0; ms.BackgroundColor3 = cor.pergaminho end; Base.texto("Select", Tema.letra.pequeno, cor.tinta, { Name = "Letra", Size = U2(1, -8, 1, -12), Position = off(4, 3), min = 9, Parent = ms }, "c")
	function hud.arranja(L)
		corre.raiz.Visible = L.toque; if L.toque then local k = Estado.ajuste("tamanhoBotoes") / 100; if L.retrato then corre.raiz.AnchorPoint = V2(1, 1); corre.raiz.Position = U2(1, -76 * k, 1, -(if math.min(L.telaW, L.telaH) <= 500 then 234 else 330) * (.5 + k / 2)) else corre.raiz.AnchorPoint = V2(1, 1); corre.raiz.Position = U2(1, -(if math.min(L.telaW, L.telaH) <= 500 then 238 else 330) * (.45 + k * .55), 1, -2) end end
		local t = L.toque; for a, r in dicas do r.Text = ctx.dica(a); r.Parent.Visible = r.Text ~= "" end; col.Visible = not t and not L.controle; menu.raiz.Visible = t or L.controle; ms.Visible = L.controle and not t; if not t then menu.raiz.Position = U2(1, -66, 0, L.mini + 62) end; nome.Visible = not t; pat.Visible = not t
		if t then
			local r = L.retrato; local larg = if r then 250 else 286; bl.AnchorPoint = V2(0, 0); bl.Position = off(4, 2); bl.Size = off(larg, 84); fundo.Position = off(34, 4); fundo.Size = U2(1, -34, 1, -10); medal.Size = off(84, 84); medal.Position = off(0, 0); vida.raiz.Size = off(larg - 98, 38); vida.raiz.Position = off(84, 9); vida.altura(38); folego.raiz.Size = off(larg - 112, 28); folego.raiz.Position = off(84, 44); folego.altura(28)
			moeda.AnchorPoint = V2(0, 0); moeda.Position = off(6, 88); moeda.Size = off(122, 42); pet.AnchorPoint = V2(0, 0); pet.Position = off(132, 88); pet.Size = off(64, 64); pn.Visible = false; menu.raiz.Position = U2(1, if r then -4 else -L.mini - 12, 0, if r then L.mini + 44 else 4)
		else
			local base = if L.estreito then 150 else 14; bl.AnchorPoint = V2(0, 1); bl.Position = U2(0, 14, 1, -base); bl.Size = off(430, 128); fundo.Position = off(54, 0); fundo.Size = U2(1, -54, 1, 0); medal.Size = off(128, 128); medal.Position = off(0, 0); nome.Position = off(134, 9); nome.Size = off(140, 28); pat.Position = off(272, 9); pat.Size = off(142, 28); vida.raiz.Size = off(292, 46); vida.raiz.Position = off(128, 38); vida.altura(46); folego.raiz.Size = off(262, 34); folego.raiz.Position = off(128, 84); folego.altura(34)
			moeda.AnchorPoint = V2(0, 1); moeda.Position = U2(0, 20, 1, -base - 138); moeda.Size = off(150, 46); pet.AnchorPoint = V2(0, 1); pet.Position = U2(0, 178, 1, -base - 138); pet.Size = off(212, 64); pn.Visible = true; col.AnchorPoint = V2(1, 0); col.Position = U2(1, -14, 0, L.mini + 58); col.Size = off(214, 270)
		end
	end
	local baixo = false
	function hud.vida(v, m) vida.poe(v, m, `{math.ceil(v)} / {math.ceil(m)}`); local b = v > 0 and v / math.max(1, m) < .3; if b ~= baixo then baixo = b; vida.cor(if b then Color3.fromHex("#ff5a3c") else cor.vida); ctx.perigo(b) end end
	function hud.estamina(v, m, cansado) folego.poe(v, m, `{math.floor(v)}`); folego.cor(if cansado then cor.cansado else cor.estamina) end
	function hud.atualiza(k)
		if k == "moedas" or not k then qtd.Text = milhar(Estado.dados.moedas) end
		if k == "fama" or not k then local p = Catalogo.patenteDe(Estado.dados.fama); Imagens.poe(emblema, "espiritos", p.id); semImg.Text = p.nome; pat.Text = p.nome end
		if k == "petAtivo" or not k then local p = Estado.dados.petAtivo and Catalogo.pet[Estado.dados.petAtivo]; pet.Visible = p ~= nil; if p then pc.mostra(p); pn.Text = p.nome end end
	end
	hud.atualiza(); return hud
end
return H
