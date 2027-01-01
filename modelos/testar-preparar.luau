-- Teste fora do Studio:  lune run modelos/testar-preparar.luau
-- Finge o Workspace depois de uma importacao ruim (tamanho em metros, nomes com sufixo) e confere o que o preparar.luau monta.
local fs, luau, roblox, serde = require("@lune/fs"), require("@lune/luau"), require("@lune/roblox"), require("@lune/serde")
local cat = serde.decode("json", fs.readFile("modelos/biblioteca/catalogo.json")); local src = fs.readFile("modelos/biblioteca/preparar.luau")
local ws, ss = roblox.Instance.new("Folder"), roblox.Instance.new("Folder"); local n = 0
for nome, d in cat do
	for _, s in if d.brilho then { nome, nome .. "Luz" } else { nome } do
		local p = roblox.Instance.new("MeshPart"); p.Name = if n % 3 == 0 then s .. "_Node" elseif n % 3 == 1 then s .. ".001" else s; p.Size = roblox.Vector3.new(.3, .3, .3); p.CFrame = roblox.CFrame.new(n * 7, 50, 3); p.Parent = ws; n += 1
		if d.brilho then roblox.Instance.new("SurfaceAppearance").Parent = p end
	end
end
local amb = { game = { GetService = function(_, x) assert(x == "ServerStorage", x) return ss end }, workspace = ws }
for _, k in { "Instance", "Vector3", "CFrame", "Color3", "Enum" } do amb[k] = roblox[k] end
local antes = #ws:GetDescendants(); local f = luau.load(src, { debugName = "preparar", environment = amb, injectGlobals = true }); local feitas = f(); local de_novo = f()
local erros, cols, luzes, total = {}, 0, 0, 0
for nome, d in cat do
	total += 1; local c = ss.Natureza:FindFirstChild(d.categoria); local m = c and c:FindFirstChild(nome); if not m then table.insert(erros, nome .. ": sem modelo") continue end
	local p = m:FindFirstChild(nome); local function perto(a, b, t) return math.abs(a - b) <= t end
	if not (perto(p.Size.X, d.studs_no_jogo[1], .06) and perto(p.Size.Y, d.studs_no_jogo[2], .06) and perto(p.Size.Z, d.studs_no_jogo[3], .06)) then table.insert(erros, nome .. ": tamanho") end
	local pv = p.CFrame * p.PivotOffset; if pv.Position.Magnitude > .01 then table.insert(erros, nome .. ": pivo") end
	local base = p.CFrame.Position.Y - p.Size.Y / 2; if base > .05 and not (d.colisao == "nenhuma") then table.insert(erros, `{nome}: base {base}`) end
	if not p.Anchored then table.insert(erros, nome .. ": solto") end
	if d.brilho then luzes += 1; local l = m:FindFirstChild(nome .. "Luz"); if not l or l.Material ~= roblox.Enum.Material.Neon or l:FindFirstChildOfClass("SurfaceAppearance") then table.insert(erros, nome .. ": luz") end end
	if d.colisao == "tronco" then cols += 1; local k = m:FindFirstChild("Colisao"); if not k then table.insert(erros, nome .. ": sem colisao") elseif k.Size.Y > d.studs_no_jogo[1] * .6 or k.Size.Y < .4 then table.insert(erros, `{nome}: raio {k.Size}`) end end
end
print(`{total} pecas, {feitas} prontas, segunda vez {de_novo}, {luzes} com luz, {cols} com colisao de tronco, importados preservados: {antes == #ws:GetDescendants()}`); print(#erros == 0 and "PASSOU" or "FALHOU\n" .. table.concat(erros, "\n"))
