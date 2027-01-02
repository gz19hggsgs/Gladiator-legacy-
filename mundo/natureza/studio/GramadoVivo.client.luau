--!nocheck
-- Planta tapetes de gramado em volta da camera, so no aparelho de cada jogador. Mesmo lugar = mesmo tapete, entao o campo nao muda ao voltar.
local RS, Run, UIS = game:GetService("ReplicatedStorage"), game:GetService("RunService"), game:GetService("UserInputService")
local LEVE = UIS.TouchEnabled and not UIS.KeyboardEnabled
local CELULA, PADRAO, POR_QUADRO = 8, if LEVE then 52 else 96, if LEVE then 8 else 20      -- celular: menos alcance e menos trabalho por quadro
local eu = game:GetService("Players").LocalPlayer; local RAIO = eu:GetAttribute("RaioGramado") or PADRAO      -- a tela de Ajustes muda o alcance (docs/interface.md)
local moldes = RS:WaitForChild("Gramados", 20); if not moldes or #moldes:GetChildren() == 0 then return end
local terreno, pasta = workspace.Terrain, Instance.new("Folder"); pasta.Name = "GramadoLocal"; pasta.Parent = workspace
local raio = RaycastParams.new(); raio.FilterType = Enum.RaycastFilterType.Include; raio.FilterDescendantsInstances = { terreno }; raio.IgnoreWater = false
local vivos, reserva, fila, centro = {}, {}, {}, nil
eu:GetAttributeChangedSignal("RaioGramado"):Connect(function() RAIO = eu:GetAttribute("RaioGramado") or PADRAO; centro = nil end)
local M = Enum.Material
local function escolhe(mat, x, y, z, r)
	local u = r:NextNumber()
	if mat == M.Grass then
		if y > 240 then return "GramadoE" end
		local m = math.sin(x / 41) * math.cos(z / 53) + .5 * math.sin(x / 17 + z / 23)
		return if m > .25 and u < .6 then "GramadoC" elseif m < -.45 and u < .6 then "GramadoB" else "GramadoA"
	elseif mat == M.LeafyGrass then return if u < .75 then "GramadoD" else "GramadoA"
	elseif mat == M.Snow then return "GramadoD" elseif mat == M.Ground or mat == M.Sandstone then return "GramadoF" end
	return nil
end
local function nivel(d) return if d > RAIO * .86 then .45 elseif d > RAIO * .7 then .75 else 1 end
local function pega(nome) local L = reserva[nome]; if L and #L > 0 then return table.remove(L) end; local m = moldes:FindFirstChild(nome); return m and m:Clone() end
local function solta(k) local v = vivos[k]; vivos[k] = nil; if v and v.p then v.p.Parent = nil; reserva[v.n] = reserva[v.n] or {}; table.insert(reserva[v.n], v.p) end end
local function aplica(v, d) local e = nivel(d) * v.e; if v.atual ~= e then v.atual = e; local m = moldes[v.n]; v.p.Size = m.Size * e; v.p.PivotOffset = CFrame.new(m.PivotOffset.Position * e); v.p:PivotTo(v.cf) end end
local function planta(k, cx, cz, alto, d)
	local r = Random.new(bit32.bxor((cx * 73856093) % 2147483647, (cz * 19349663) % 2147483647)); local x, z = (cx + .5 + r:NextNumber(-.22, .22)) * CELULA, (cz + .5 + r:NextNumber(-.22, .22)) * CELULA
	local h = workspace:Raycast(Vector3.new(x, alto + 70, z), Vector3.new(0, -260, 0), raio); vivos[k] = {}
	if not h or h.Material == M.Water or h.Normal.Y < .76 then return end
	local n = escolhe(h.Material, x, h.Position.Y, z, r); local p = n and pega(n); if not p then return end
	local eixo = Vector3.yAxis:Cross(h.Normal); local cf = CFrame.new(h.Position + Vector3.new(0, .02, 0)); if eixo.Magnitude > .01 then cf *= CFrame.fromAxisAngle(eixo.Unit, math.acos(math.clamp(h.Normal.Y, -1, 1))) end
	local v = { p = p, n = n, e = r:NextNumber(.9, 1.15), cf = cf * CFrame.Angles(0, r:NextNumber(0, 2 * math.pi), 0) }; vivos[k] = v; aplica(v, d); p.Parent = pasta
end
Run.Heartbeat:Connect(function()
	local cam = workspace.CurrentCamera; if not cam then return end
	local c = cam.Focus.Position; local cx, cz = math.floor(c.X / CELULA), math.floor(c.Z / CELULA); local id = cx .. "," .. cz
	if id ~= centro then
		centro = id; local quero, k = {}, math.ceil(RAIO / CELULA); table.clear(fila)
		for i = -k, k do for j = -k, k do
			local d = math.sqrt(i * i + j * j) * CELULA; if d > RAIO then continue end
			local a, b = cx + i, cz + j; local q = a .. "," .. b; quero[q] = true; local v = vivos[q]; if not v then table.insert(fila, { q, a, b, d }) elseif v.p then aplica(v, d) end
		end end
		for q in vivos do if not quero[q] then solta(q) end end
		table.sort(fila, function(a, b) return a[4] > b[4] end)
	end
	for _ = 1, math.min(POR_QUADRO, #fila) do local f = table.remove(fila); planta(f[1], f[2], f[3], c.Y, f[4]) end
end)
