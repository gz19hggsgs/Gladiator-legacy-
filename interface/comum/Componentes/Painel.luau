--!nonstrict
-- Painel de pedra com moldura de bronze, cartao de pergaminho e janela com placa de titulo e botao Fechar.
local Tema, Base, Imagens, Botao = require(script.Parent.Parent.Tema), require(script.Parent.Base), require(script.Parent.Parent.Imagens), require(script.Parent.Botao); local cor = Tema.cor
local P = { doHud = {} }
-- Painel pequeno do HUD: deixa o jogo aparecer por tras, na transparencia escolhida nos ajustes
function P.hud(p: any, escala: number?)
	local o = Base.caixa(p); local m = Base.material(o, "pedra", 5, Tema.fundo); m.Name = "Fundo"; table.insert(P.doHud, m); if Imagens.tem("molduras") then Base.desenho("molduras", "painel", { Name = "Moldura", Size = Base.tudo, Parent = o }, escala or .55) else Base.risca(cor.bronze, 3).Parent = m end; return o
end
function P.transparencia(v: number) Tema.fundo = v; for i = #P.doHud, 1, -1 do local m = P.doHud[i]; if not m.Parent then table.remove(P.doHud, i) else m.BackgroundTransparency = v; local t = m:FindFirstChild("Textura"); if t then t.ImageTransparency = v end end end end
function P.pergaminho(p: any) local o = Base.caixa(p); local m = Base.material(o, "pergaminho"); Base.risca(Color3.fromHex("#6b4a33"), 3).Parent = m; return o end
function P.fundo(p: any) local o = Base.caixa(p); Base.novo("Frame", { Name = "Fundo", BackgroundColor3 = cor.noite, BackgroundTransparency = .55, Size = Base.tudo, ZIndex = 0, Parent = o }, { Base.canto(8), Base.risca(cor.noite, 2, .3) }); return o end
-- Janela inteira. P.janela(pai, "Inventario", aoFechar) -> { raiz, corpo, arranja(L, largura, altura) }
function P.janela(pai: any, titulo: string, aoFechar: any)
	local o = Base.novo("Frame", { Name = titulo:gsub("%W", ""), BackgroundTransparency = 1, AnchorPoint = Vector2.new(.5, .5), Position = UDim2.fromScale(.5, .5), Visible = false, Active = true, Parent = pai }); local esc = Base.novo("UIScale", { Parent = o })
	local m = Base.material(o, "pedra", 6); local mold; if Imagens.tem("molduras") then mold = Base.desenho("molduras", "janela", { Name = "Moldura", Size = Base.tudo, ZIndex = 2, Parent = o }, .8) else Base.risca(cor.bronze, 6).Parent = m end
	local placa = Base.caixa({ Name = "Titulo", AnchorPoint = Vector2.new(.5, 0), ZIndex = 3, Parent = o }); Base.novo("Frame", { Name = "Base", BackgroundColor3 = cor.vinho, Size = UDim2.new(1, -40, 1, -30), Position = UDim2.fromOffset(20, 13), Parent = placa }); local pl = Base.desenho("molduras", "faixa", { Name = "Arte", Size = Base.tudo, Parent = placa }, .8)
	local t = Base.texto(titulo, Tema.letra.titulo, cor.claro, { Name = "Texto", Size = UDim2.new(1, -84, 1, -32), Position = UDim2.fromOffset(42, 14), sombra = 2, Parent = placa }, "c"); local corpo = Base.caixa({ Name = "Corpo", ZIndex = 3, Parent = o }); local j = { raiz = o, corpo = corpo, titulo = t, aberta = false }
	local fecha = Botao.novo("Fechar", "Vinho", { AnchorPoint = Vector2.new(1, 0), ZIndex = 4, Parent = o }, function() aoFechar() end, { som = "fechar", tam = Tema.letra.pequeno + 2 }); j.fechar = fecha
	function j.arranja(L, w, h)
		local cheia = L.toque or L.w < w + 40; w, h = math.min(w, L.w - (if cheia then 8 else 60)), math.min(h, L.h - (if L.curto then 6 elseif cheia then 10 else 40)); if L.retrato or L.curto then w, h = L.w - 8, L.h - 6 end; o.Size = UDim2.fromOffset(w, h); j.w, j.h = w, h; local c = L.curto
		if mold then mold.SliceScale = if c then .55 elseif cheia then .62 else .8 end; local hp = if c then 62 else 84; local b = if c then 16 elseif cheia then 18 else 28; placa.Size = UDim2.fromOffset(math.clamp(w * .42, 210, 430), hp); pl.SliceScale = hp / 96
		if L.retrato or c then placa.AnchorPoint = Vector2.new(0, 0); placa.Position = UDim2.fromOffset(4, if c then 2 else 4); if L.retrato then placa.Size = UDim2.fromOffset(w - 150, hp - 10); pl.SliceScale = (hp - 10) / 96 end else placa.AnchorPoint = Vector2.new(.5, 0); placa.Position = UDim2.new(.5, 0, 0, -18) end
		fecha.raiz.Size = UDim2.fromOffset(if L.toque then 128 else 124, if L.toque then 58 else 50); fecha.raiz.Position = UDim2.new(1, if c then -10 elseif L.retrato then -b + 4 else -b - 2, 0, if c then 5 elseif L.retrato then 12 else 22); local topo = if c then 66 elseif L.retrato then 82 else 78; corpo.Position = UDim2.fromOffset(b, topo); corpo.Size = UDim2.new(1, -2 * b, 1, -topo - b); j.cw, j.ch = w - 2 * b, h - topo - b
	end
	function j.abre() if j.aberta then return end; j.aberta = true; o.Visible = true; if Tema.movimento then esc.Scale = .93; o.Position = UDim2.new(.5, 0, .5, 26); Base.anima(esc, { Scale = 1 }, Tema.tempo, Enum.EasingStyle.Back); Base.anima(o, { Position = UDim2.fromScale(.5, .5) }, Tema.tempo) else esc.Scale = 1; o.Position = UDim2.fromScale(.5, .5) end end
	function j.fecha() if not j.aberta then return end; j.aberta = false; if Tema.movimento then Base.anima(o, { Position = UDim2.new(.5, 0, .5, 18) }, .12); Base.anima(esc, { Scale = .95 }, .12, nil, function() if not j.aberta then o.Visible = false end end) else o.Visible = false end end
	return j
end
-- Lista que rola, com barra de bronze. Devolve o ScrollingFrame
function P.rolagem(p: any, deitada: boolean?)
	local o = Base.novo("ScrollingFrame", { ScrollBarThickness = if deitada then 0 else 8, ScrollBarImageColor3 = cor.bronze, CanvasSize = UDim2.new(), AutomaticCanvasSize = if deitada then Enum.AutomaticSize.X else Enum.AutomaticSize.Y, ScrollingDirection = if deitada then Enum.ScrollingDirection.X else Enum.ScrollingDirection.Y, VerticalScrollBarInset = if deitada then Enum.ScrollBarInset.None else Enum.ScrollBarInset.ScrollBar, ElasticBehavior = Enum.ElasticBehavior.WhenScrollable, Selectable = false })
	for k, v in p do if k ~= "Parent" then o[k] = v end end; o.Parent = p.Parent; return o
end
-- Mensagem de lista vazia, carregando ou com erro
function P.recado(pai: any) local o = Base.texto("", Tema.letra.corpo, cor.claroFraco, { Name = "Recado", Size = UDim2.new(1, -40, 0, 120), Position = UDim2.fromScale(.5, .45), AnchorPoint = Vector2.new(.5, .5), TextWrapped = true, Visible = false, Parent = pai }, "c"); return function(t, c) o.Visible = t ~= nil; if t then o.Text = t; o.TextColor3 = c or cor.claroFraco end end, o end
return P
