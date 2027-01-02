--!nonstrict
-- Quatro medalhoes de habilidade: pronto, recarregando (relogio e segundos), sem estamina e vazio.
local Raiz = script.Parent.Parent; local Tema, Estado, Catalogo, Imagens = require(Raiz.Tema), require(Raiz.Estado), require(Raiz.Catalogo), require(Raiz.Imagens); local Base, Painel = require(Raiz.Componentes.Base), require(Raiz.Componentes.Painel); local cor = Tema.cor
local V2, U2, off = Vector2.new, UDim2.new, UDim2.fromOffset; local T = {}
-- Relogio escuro que some no sentido horario. f = quanto falta, de 1 a 0
function T.relogio(pai: any, redondo: boolean, z: number)
	local g = Base.caixa({ Name = "Relogio", Size = Base.tudo, ZIndex = z, Visible = false, Parent = pai }); local G = {}
	for i = 0, 1 do
		local m = Base.caixa({ Name = "Metade" .. i, ClipsDescendants = true, Size = UDim2.fromScale(.5, 1), Position = UDim2.fromScale(.5 * i, 0), Parent = g }); local d = Base.novo("Frame", { Name = "Disco", BackgroundColor3 = cor.noite, BackgroundTransparency = 0, Size = UDim2.fromScale(2, 1), Position = UDim2.fromScale(-i, 0), Parent = m }, { Base.canto(8, redondo) })
		G[i] = Base.novo("UIGradient", { Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, .28), NumberSequenceKeypoint.new(.5, .28), NumberSequenceKeypoint.new(.501, 1), NumberSequenceKeypoint.new(1, 1) }), Parent = d })
	end
	return function(f) g.Visible = f > 0; if f <= 0 then return end; local a = 360 * (1 - math.clamp(f, 0, 1)); G[1].Rotation = 180 + math.clamp(a, 0, 180); G[0].Rotation = math.clamp(a - 180, 0, 180) end
end
function T.segundos(s: number) return if s <= 0 then "" elseif s < 3 then (string.format("%.1f", math.ceil(s * 10) / 10):gsub("%.", ",")) else tostring(math.ceil(s)) end
function T.tecla(pai: any, z: number, lado: number) local t = Base.desenho("molduras", "tecla", { Name = "Tecla", Size = off(lado, lado), Position = U2(.5, 0, 1, 2), AnchorPoint = V2(.5, .5), ZIndex = z, Parent = pai }, .5); if not Imagens.tem("molduras") then t.BackgroundTransparency = 0; t.BackgroundColor3 = cor.pergaminho end; local r = Base.texto("", Tema.letra.mini + 1, cor.tinta, { Name = "Letra", Size = U2(1, -6, 1, -9), Position = off(3, 2), min = 9, Parent = t }, "c"); return t, r, function(s) r.Text = s; t.Size = off(if #s > 2 then lado + 22 else lado, lado) end end
function T.criar(ctx)
	local hab = { fim = {}, dura = {} }; local pai = ctx.hud; local painel = Painel.hud({ Name = "PainelHabilidades", Parent = pai }); local S = {}
	for i = 1, 4 do
		local o = Base.novo("TextButton", { Name = "Habilidade" .. i, Text = "", Selectable = false, Parent = pai }); local corpo = Base.caixa({ Name = "Corpo", Size = Base.tudo, Position = UDim2.fromScale(.5, .5), AnchorPoint = V2(.5, .5), Parent = o }); local miolo = Base.caixa({ Name = "Miolo", Size = UDim2.fromScale(.76, .76), Position = UDim2.fromScale(.49, .49), AnchorPoint = V2(.5, .5), Parent = corpo })
		Base.novo("Frame", { Name = "Base", BackgroundColor3 = cor.pedraFunda, Size = Base.tudo, Parent = miolo }, { Base.canto(0, true) }); local fundo = Base.novo("Frame", { Name = "Cor", Size = Base.tudo, BackgroundTransparency = .45, Visible = false, Parent = miolo }, { Base.canto(0, true), Base.novo("UIGradient", { Rotation = 90, Transparency = NumberSequence.new(.75, 0) }) })
		local fig = Base.novo("ImageLabel", { Name = "Figura", Size = UDim2.fromScale(.88, .88), Position = UDim2.fromScale(.5, .5), AnchorPoint = V2(.5, .5), ZIndex = 2, Parent = miolo }); local nome = Base.texto("", Tema.letra.mini, cor.claro, { Name = "Nome", Size = UDim2.fromScale(.84, .56), Position = UDim2.fromScale(.5, .5), AnchorPoint = V2(.5, .5), TextWrapped = true, min = 9, ZIndex = 2, Parent = miolo }, "c"); local relogio = T.relogio(miolo, true, 3)
		local seg = Base.texto("", Tema.letra.sub, cor.branco, { Name = "Segundos", Size = Base.tudo, ZIndex = 5, sombra = 3, Parent = miolo }, "c"); Base.desenho("molduras", "medalhao", { Name = "Aro", Size = Base.tudo, ZIndex = 4, Parent = corpo }); if not Imagens.tem("molduras") then Base.risca(cor.bronze, 5).Parent = miolo:FindFirstChild("Base") end
		local luz = Base.desenho("molduras", "brilhoAnel", { Name = "Luz", ImageColor3 = cor.ciano, ImageTransparency = 1, Size = Base.tudo, ZIndex = 5, Parent = corpo }); local tc, _, tl = T.tecla(o, 6, 38); Base.sente(o, corpo); S[i] = { o = o, fig = fig, nome = nome, relogio = relogio, seg = seg, luz = luz, tc = tc, tl = tl, fundo = fundo }; o.Activated:Connect(function() hab.usa(i) end)
	end
	function hab.usa(i)
		local id = Estado.dados.habilidades[i] or Estado.dados.habilidades[tostring(i)]; local d = id and id ~= "" and Catalogo.item[id]; if not d then ctx.avisa("Espaço vazio", "Escolha um poder no Inventário para colocar aqui.", "erro"); return end
		local agora = ctx.tempo(); if (hab.fim[i] or 0) > agora then Base.anima(S[i].seg, { TextColor3 = cor.erro }, .08, nil, function() Base.anima(S[i].seg, { TextColor3 = cor.branco }, .3) end); return end
		local ok, msg, fim = ctx.pedir("habilidade", i); if ok then hab.fim[i] = fim; hab.dura[i] = d.recarga elseif msg then ctx.avisa(d.nome, msg, "erro") end
	end
	function hab.arranja(L)
		painel.Visible = not L.toque
		if L.toque then      -- arco em volta do botao de pular
			local esc = Estado.ajuste("tamanhoBotoes") / 100; local lado = math.floor(68 * esc); local px = if math.min(L.telaW, L.telaH) <= 500 then 70 else 120; local cx, cy = (px * 1.5 - 10 - px / 2) / L.e, (20 + px / 2) / L.e; if px == 120 then cx, cy = (170 - 60) / L.e, (210 - 60) / L.e end; local R = px / 2 / L.e + lado * .62 + 12; R = math.max(R, lado * 1.72)
			for i, s in S do local a = math.rad(({ 184, 149, 114, 79 })[i]); s.o.Size = off(lado, lado); s.o.AnchorPoint = V2(.5, .5); s.o.Position = U2(1, -cx + math.cos(a) * R, 1, -cy - math.sin(a) * R); s.tc.Visible = false end
		else
			painel.AnchorPoint = V2(0, 1); painel.Position = U2(.5, 8, 1, -14); painel.Size = off(432, 124); for i, s in S do s.o.Size = off(98, 98); s.o.AnchorPoint = V2(0, 1); s.o.Position = U2(.5, 24 + (i - 1) * 100, 1, -30); s.tc.Visible = true; s.tl(ctx.dica("hab" .. i)) end
		end
	end
	local antes = {}
	function hab.quadro()
		local agora = ctx.tempo(); local folego = ctx.estamina()
		for i, s in S do
			local d = s.def; local falta = math.max(0, (hab.fim[i] or 0) - agora); s.relogio(if falta > 0 then falta / math.max(.1, hab.dura[i] or 1) else 0); local t = T.segundos(falta); if s.seg.Text ~= t then s.seg.Text = t end
			if d then local sem = falta <= 0 and folego < d.custo; if s.sem ~= sem then s.sem = sem; s.fig.ImageColor3 = if sem then Color3.fromHex("#6d6880") else cor.branco; s.fundo.BackgroundColor3 = if sem then cor.pedraClara else Catalogo.raridade[d.rar].cor end; if antes[i] and falta <= 0 then Tema.toca("pronto"); s.luz.ImageTransparency = 0; Base.anima(s.luz, { ImageTransparency = 1 }, .6) end end
			antes[i] = falta > 0
		end
	end
	function hab.atualiza() for i, s in S do local id = Estado.dados.habilidades[i] or Estado.dados.habilidades[tostring(i)]; local d = id and id ~= "" and Catalogo.item[id] or nil; s.def = d; s.sem = nil; s.fundo.Visible = d ~= nil; local tem = d and Imagens.tem(d.folha); s.fig.Visible = tem == true; if tem then Imagens.poe(s.fig, d.folha, d.id) end; s.nome.Visible = not tem; s.nome.Text = if d then d.nome else "Vazio"; s.nome.TextColor3 = if d then cor.claro else cor.claroFraco end end
	hab.atualiza(); return hab
end
return T
