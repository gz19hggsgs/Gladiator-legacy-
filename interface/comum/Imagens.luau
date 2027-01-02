--!nonstrict
-- Onde cada folha de imagem mora na Roblox. Enquanto um ID esta vazio, a interface funciona com cor lisa e o nome escrito.
-- Jeito facil: importar InterfaceImagens.glb e rodar instalar.luau (veja docs/interface.md). Jeito manual: colar os IDs aqui, no formato "rbxassetid://123".
local Recortes = require(script.Parent.Recortes)
local IDS = { molduras = "", pedra = "", pergaminho = "", arsenal = "", reliquias = "", espiritos = "", categorias = "", mapa = "", logo = "", couro = "", realeza = "", arsenal2 = "", arsenal3 = "", arsenal4 = "" }
local Imagens = { ids = IDS, recortes = Recortes }
function Imagens.id(folha: string): string return script:GetAttribute(folha) or IDS[folha] or "" end
function Imagens.tem(folha: string): boolean return Imagens.id(folha) ~= "" end
-- Poe um desenho da folha em um ImageLabel ou ImageButton. escala = tamanho dos cantos das molduras.
function Imagens.poe(o: any, folha: string, nome: string?, escala: number?)
	o.Image = Imagens.id(folha); local r = nome and Recortes[folha] and Recortes[folha][nome]
	if r then
		o.ImageRectOffset = Vector2.new(r[1], r[2]); o.ImageRectSize = Vector2.new(r[3], r[4])
		if r.corte then o.ScaleType = Enum.ScaleType.Slice; o.SliceCenter = Rect.new(r.corte[1], r.corte[2], r.corte[3], r.corte[4]); o.SliceScale = escala or .5 else o.ScaleType = Enum.ScaleType.Fit end
	end
	return o
end
return Imagens
