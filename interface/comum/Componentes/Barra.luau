--!nonstrict
-- Barra de bronze com rastro (vida, estamina, fama) e barra de arrastar (volumes, sensibilidade).
local UIS, GuiService = game:GetService("UserInputService"), game:GetService("GuiService"); local Tema, Base, Imagens = require(script.Parent.Parent.Tema), require(script.Parent.Base), require(script.Parent.Parent.Imagens); local cor = Tema.cor
local Ba = {}
function Ba.nova(p: any, tom: any, tam: number?)
	local o = Base.caixa(p); local b = { raiz = o, valor = 1, tom = tom }; local k = o.Size.Y.Offset / 56; local calha = Base.novo("Frame", { Name = "Calha", BackgroundColor3 = cor.noite, BackgroundTransparency = .12, ClipsDescendants = true, Parent = o })
	local function enche(n, c, z) local f = Base.novo("Frame", { Name = n, BackgroundColor3 = c, Size = Base.tudo, ZIndex = z, Parent = calha }); if Imagens.tem("molduras") then f.BackgroundTransparency = 1; local i = Base.desenho("molduras", "enche", { Name = "Arte", ImageColor3 = c, Size = Base.tudo, Parent = f }, .5); return f, i end; return f, nil end
	local rastro = enche("Rastro", cor.rastro, 1); local cheia, arte = enche("Cheia", tom, 2); local mold = Base.desenho("molduras", "barra", { Name = "Moldura", Size = Base.tudo, ZIndex = 3, Parent = o }, k); if not Imagens.tem("molduras") then Base.risca(cor.bronze, 2).Parent = calha end
	local rot = Base.texto("", tam or math.floor(38 * k), cor.claro, { Name = "Rotulo", Size = UDim2.new(1, -46 * k, 1, -8 * k), Position = UDim2.fromOffset(23 * k, 0), ZIndex = 4, sombra = 2, Parent = o }, "c")
	function b.altura(h) k = h / 56; mold.SliceScale = k; calha.Position = UDim2.fromOffset(13 * k, 11 * k); calha.Size = UDim2.new(1, -27 * k, 1, -26 * k); rot.Size = UDim2.new(1, -46 * k, 1, -6 * k); rot.Position = UDim2.fromOffset(23 * k, 0) end; b.altura(o.Size.Y.Offset)
	function b.poe(v: number, max: number, txt: string?) local f = math.clamp(if max > 0 then v / max else 0, 0, 1); rot.Text = txt or ""; if f == b.valor then return end; local caiu = f < b.valor; b.valor = f; Base.anima(cheia, { Size = UDim2.fromScale(f, 1) }, if caiu then .1 else .22); if caiu then task.delay(.35, function() if o.Parent then Base.anima(rastro, { Size = UDim2.fromScale(b.valor, 1) }, .35) end end) else Base.anima(rastro, { Size = UDim2.fromScale(f, 1) }, .22) end end
	function b.cor(c) if b.tom ~= c then b.tom = c; if arte then Base.anima(arte, { ImageColor3 = c }, .2) else cheia.BackgroundColor3 = c end end end
	return b
end
-- Barra de arrastar. muda(valor, soltou); de, ate, passo; formato(v) -> texto
function Ba.arrasta(valor: number, de: number, ate: number, passo: number, p: any, muda: any, formato: any?)
	local o = Base.novo("TextButton", { Name = "Arrasta", Text = "", Selectable = true, Active = true }); for k, v in p do if k ~= "Parent" then o[k] = v end end; local s = { raiz = o, valor = valor }; local K = 36 / 56
	local trilho = Base.caixa({ Name = "Trilho", Size = UDim2.new(1, -92, 0, 36), Position = UDim2.new(0, 0, .5, 2), AnchorPoint = Vector2.new(0, .5), Parent = o }); local calha = Base.novo("Frame", { Name = "Calha", BackgroundColor3 = cor.noite, ClipsDescendants = true, Position = UDim2.fromOffset(13 * K, 11 * K), Size = UDim2.new(1, -27 * K, 1, -26 * K), Parent = trilho }); local cheia = Base.novo("Frame", { Name = "Cheia", BackgroundColor3 = Color3.fromHex("#2fa3a8"), Parent = calha })
	if Imagens.tem("molduras") then Base.desenho("molduras", "barra", { Name = "Moldura", Size = Base.tudo, ZIndex = 2, Parent = trilho }, K) else Base.risca(cor.bronze, 2).Parent = calha end
	local pega = Base.novo("Frame", { Name = "Pega", BackgroundColor3 = cor.ouro, BackgroundTransparency = if Imagens.tem("molduras") then 1 else 0, Size = UDim2.fromOffset(44, 44), AnchorPoint = Vector2.new(.5, .5), ZIndex = 3, Parent = trilho }, { Base.canto(0, true) }); Base.desenho("molduras", "puxador", { Size = Base.tudo, Parent = pega })
	local rot = Base.texto("", Tema.letra.pequeno + 2, cor.claro, { Name = "Valor", Size = UDim2.new(0, 80, 1, 0), Position = UDim2.new(1, -80, 0, 0), Parent = o }, "d"); o.SelectionImageObject = Base.foco(); local arrastando = false
	function s.poe(v, avisa) v = math.clamp(math.round(v / passo) * passo, de, ate); local f = (v - de) / (ate - de); cheia.Size = UDim2.fromScale(f, 1); pega.Position = UDim2.new(f, (1 - 2 * f) * 16, .5, -1); rot.Text = if formato then formato(v) else `{math.round(v)}%`; if s.valor ~= v then s.valor = v; if avisa then muda(v, avisa == 2) end end end
	local function doDedo(x) local w = trilho.AbsoluteSize.X; if w > 0 then s.poe(de + math.clamp((x - trilho.AbsolutePosition.X) / w, 0, 1) * (ate - de), true) end end
	o.InputBegan:Connect(function(i) if i.UserInputType == Enum.UserInputType.MouseButton1 or i.UserInputType == Enum.UserInputType.Touch then arrastando = true; doDedo(i.Position.X) end end)
	local c1 = UIS.InputChanged:Connect(function(i) if arrastando and (i.UserInputType == Enum.UserInputType.MouseMovement or i.UserInputType == Enum.UserInputType.Touch) then doDedo(i.Position.X) end end)
	local c2 = UIS.InputEnded:Connect(function(i) if arrastando and (i.UserInputType == Enum.UserInputType.MouseButton1 or i.UserInputType == Enum.UserInputType.Touch) then arrastando = false; Tema.toca("clique"); muda(s.valor, true) end end)
	local c3 = UIS.InputBegan:Connect(function(i) if GuiService.SelectedObject ~= o then return end; if i.KeyCode == Enum.KeyCode.DPadLeft then s.poe(s.valor - passo, 2) elseif i.KeyCode == Enum.KeyCode.DPadRight then s.poe(s.valor + passo, 2) end end)
	o.Destroying:Connect(function() c1:Disconnect(); c2:Disconnect(); c3:Disconnect() end); s.valor = nil; s.poe(valor); o.Parent = p.Parent; return s
end
return Ba
