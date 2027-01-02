--!nonstrict
-- Blocos de montar: criar elemento, texto que sempre cabe, imagem com recorte, animacao curta e foco do controle.
local TweenService = game:GetService("TweenService"); local Tema, Imagens = require(script.Parent.Parent.Tema), require(script.Parent.Parent.Imagens)
local B = {}; B.tudo = UDim2.fromScale(1, 1)
function B.novo(classe: string, p: any, filhos: any?)
	local o: any = Instance.new(classe); if o:IsA("GuiObject") then o.BorderSizePixel = 0; if classe ~= "Frame" and classe ~= "CanvasGroup" then o.BackgroundTransparency = 1 end end
	if classe == "ImageButton" or classe == "TextButton" then o.AutoButtonColor = false end
	for k, v in p do if k ~= "Parent" then o[k] = v end end; if filhos then for _, f in filhos do f.Parent = o end end; if p.Parent then o.Parent = p.Parent end; return o
end
function B.canto(r: number, redondo: boolean?) return B.novo("UICorner", { CornerRadius = if redondo then UDim.new(.5, 0) else UDim.new(0, r) }) end
function B.risca(cor, esp: number, transp: number?, contorno: boolean?) return B.novo("UIStroke", { Color = cor, Thickness = esp, Transparency = transp or 0, ApplyStrokeMode = if contorno then Enum.ApplyStrokeMode.Contextual else Enum.ApplyStrokeMode.Border }) end
function B.margem(l, t, r, b) return B.novo("UIPadding", { PaddingLeft = UDim.new(0, l), PaddingTop = UDim.new(0, t or l), PaddingRight = UDim.new(0, r or l), PaddingBottom = UDim.new(0, b or t or l) }) end
function B.fila(vao: number, deitada: boolean?, h: any?, v: any?) return B.novo("UIListLayout", { Padding = UDim.new(0, vao), SortOrder = Enum.SortOrder.LayoutOrder, FillDirection = if deitada then Enum.FillDirection.Horizontal else Enum.FillDirection.Vertical, HorizontalAlignment = h or Enum.HorizontalAlignment.Left, VerticalAlignment = v or Enum.VerticalAlignment.Top }) end
function B.caixa(p, filhos) p.BackgroundTransparency = p.BackgroundTransparency or 1; return B.novo("Frame", p, filhos) end
-- Desenho de uma folha. nome = recorte; escala = tamanho dos cantos
function B.desenho(folha: string, nome: string?, p: any, escala: number?) local o = B.novo("ImageLabel", { Active = false }); Imagens.poe(o, folha, nome, escala); local pai = p.Parent; for k, v in p do if k ~= "Parent" then o[k] = v end end; o.Parent = pai; return o end

-- Texto. Se nao couber na caixa (nome comprido, letra maior do aparelho), diminui sozinho ate o minimo.
function B.cabe(o: any, max: number, min: number)
	local pendente = false
	local function mede() pendente = false; if not o.Parent then return end; local t = max; o.TextSize = t; while t > min and not o.TextFits do t -= 1; o.TextSize = t end end
	local function pede() if not pendente then pendente = true; task.defer(mede) end end
	o:GetPropertyChangedSignal("Text"):Connect(pede); o:GetPropertyChangedSignal("AbsoluteSize"):Connect(pede); pede()
end
function B.letraGrande() return game:GetService("GuiService").PreferredTextSize.Value > 1 end      -- jogador pediu letra maior no menu do Roblox
local LADO = { e = Enum.TextXAlignment.Left, c = Enum.TextXAlignment.Center, d = Enum.TextXAlignment.Right }; local ALTO = { t = Enum.TextYAlignment.Top, c = Enum.TextYAlignment.Center, b = Enum.TextYAlignment.Bottom }
function B.texto(txt: string, tam: number, cor: any, p: any, lado: string?, alto: string?, classe: string?)
	local o = B.novo(classe or "TextLabel", { Text = txt, FontFace = Tema.fonte, TextSize = tam, TextColor3 = cor, TextXAlignment = LADO[lado or "e"], TextYAlignment = ALTO[alto or "c"], TextTruncate = Enum.TextTruncate.AtEnd })
	local sombra, min = p.sombra, p.min or math.max(13, math.floor(tam * .6)); for k, v in p do if k ~= "Parent" and k ~= "sombra" and k ~= "min" then o[k] = v end end
	if sombra then B.risca(Tema.cor.noite, if type(sombra) == "number" then sombra else 2, .1, true).Parent = o end; o.Parent = p.Parent; B.cabe(o, tam, min); return o
end

-- Animacao curta. Com "reduzir movimento" ligado, vai direto ao fim.
function B.anima(o: any, alvo: any, t: number?, estilo: any?, volta: any?)
	if not Tema.movimento or t == 0 then for k, v in alvo do o[k] = v end; if volta then volta() end; return nil end
	local tw = TweenService:Create(o, TweenInfo.new(t or Tema.tempo, estilo or Enum.EasingStyle.Quad, Enum.EasingDirection.Out), alvo); if volta then tw.Completed:Once(function(e) if e == Enum.PlaybackState.Completed then volta() end end) end; tw:Play(); return tw
end
-- Moldura ciano que aparece em volta do que o controle esta escolhendo
local foco: any
function B.foco() if not foco or not pcall(function() return foco.Size end) then foco = B.novo("Frame", { Name = "Foco", BackgroundTransparency = 1, Size = UDim2.new(1, 8, 1, 8), Position = UDim2.fromOffset(-4, -4) }, { B.risca(Tema.cor.ciano, 4), B.canto(10) }) end; return foco end
-- Ladrilho de pedra ou pergaminho, com cor lisa por baixo para quando a imagem ainda nao chegou
function B.material(pai: any, qual: string, recuo: number?, transp: number?)
	local r = recuo or 0; local f = B.novo("Frame", { Name = "Material", BackgroundColor3 = if qual == "pedra" then Tema.cor.pedra else Tema.cor.pergaminho, BackgroundTransparency = transp or 0, Size = UDim2.new(1, -2 * r, 1, -2 * r), Position = UDim2.fromOffset(r, r), ZIndex = 0, Parent = pai }, { B.canto(8) })
	if Imagens.tem(qual) then B.novo("ImageLabel", { Name = "Textura", Image = Imagens.id(qual), ScaleType = Enum.ScaleType.Tile, TileSize = UDim2.fromOffset(300, 300), ImageTransparency = transp or 0, Size = B.tudo, Parent = f }, { B.canto(8) }) end; return f
end
-- Enfeite de botao: cresce um pouco sob o mouse ou o foco, afunda ao apertar
function B.sente(o: any, alvo: any?, aperta: any?, solta: any?)
	local esc = B.novo("UIScale", { Parent = alvo or o }); local dentro = false; local function vai(s) B.anima(esc, { Scale = s }, .1) end
	o.MouseEnter:Connect(function() if o.Interactable then dentro = true; vai(1.03) end end); o.MouseLeave:Connect(function() dentro = false; vai(1); if solta then solta() end end)
	o.SelectionGained:Connect(function() vai(1.03) end); o.SelectionLost:Connect(function() vai(1) end); o.MouseButton1Down:Connect(function() if not o.Interactable then return end; vai(.97); if aperta then aperta() end end); o.MouseButton1Up:Connect(function() vai(if dentro then 1.03 else 1); if solta then solta() end end)
	o.SelectionImageObject = B.foco(); return esc
end
return B
