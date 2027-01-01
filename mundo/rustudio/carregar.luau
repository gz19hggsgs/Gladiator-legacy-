--!nocheck
-- Monta o terreno no editor a partir dos 16 blocos de relevo. Retomavel: cada bloco pronto fica em _G.mundo.feitos.
-- Formato do bloco: altura u16 (258 x 258, com borda), agua u16 (256 x 256), material u8 (256 x 256).
local BASE, CAVERNAS = ...
local Http, T, M = game:GetService("HttpService"), workspace.Terrain, Enum.Material
local LADO, CEL, B, Y0, SUB = 4096, 4, 256, -64, 32
local MATS = { [0] = M.Grass, M.LeafyGrass, M.Ground, M.Mud, M.Rock, M.Basalt, M.Sand, M.Snow, M.Limestone, M.Sandstone }
local G = _G.mundo or { feitos = {}, erros = {} }; _G.mundo = G
local u16, u8, clamp, floor, max, min, sqrt = buffer.readu16, buffer.readu8, math.clamp, math.floor, math.max, math.min, math.sqrt

local function bloco(tx, tz)
	local b = buffer.fromstring(Http:GetAsync(`{BASE}/relevo/b_{tx}_{tz}.bin`))
	assert(buffer.len(b) == 258 * 258 * 2 + B * B * 3, `tamanho errado: {buffer.len(b)}`)
	local oA, oM = 258 * 258 * 2, 258 * 258 * 2 + B * B * 2
	local function H(i, j) return u16(b, ((j + 1) * 258 + i + 1) * 2) / 64 end -- altura acima de Y0
	for sz = 0, B / SUB - 1 do
		for sx = 0, B / SUB - 1 do
			local lo, hi = math.huge, 0
			local h, a, m, c = {}, {}, {}, {}
			for x = 1, SUB do
				h[x], a[x], m[x], c[x] = {}, {}, {}, {}
				for z = 1, SUB do
					local i, j = sx * SUB + x - 1, sz * SUB + z - 1
					local v, k = H(i, j), j * B + i
					local w = u16(b, oA + k * 2) / 64
					local gx, gz = (H(i + 1, j) - H(i - 1, j)) / 8, (H(i, j + 1) - H(i, j - 1)) / 8
					h[x][z], a[x][z], m[x][z] = v, w, MATS[u8(b, oM + k)]
					c[x][z] = max(1 / sqrt(1 + gx * gx + gz * gz), .3)
					lo = min(lo, v, H(i + 1, j), H(i - 1, j), H(i, j + 1), H(i, j - 1)); hi = max(hi, v, w)
				end
			end
			local y1, y2 = max(floor(lo / CEL) - 3, 0), floor(hi / CEL) + 4
			local ny = y2 - y1
			local MA, OC, LI = table.create(SUB), table.create(SUB), table.create(SUB)
			for x = 1, SUB do
				local mx, ox, lx = table.create(ny), table.create(ny), table.create(ny)
				for y = 1, ny do
					local my, oy, ly = table.create(SUB), table.create(SUB), table.create(SUB)
					local yb = (y1 + y - 1) * CEL
					for z = 1, SUB do
						local o = clamp(.5 + (h[x][z] - yb - 2) / CEL * c[x][z], 0, 1)
						if o < .02 then o = 0 end
						my[z], oy[z] = if o > 0 then m[x][z] else M.Air, o
						ly[z] = if a[x][z] > 0 then clamp((a[x][z] - yb) / CEL, 0, 1) else 0
					end
					mx[y], ox[y], lx[y] = my, oy, ly
				end
				MA[x], OC[x], LI[x] = mx, ox, lx
			end
			local wx, wz = -LADO / 2 + (tx * B + sx * SUB) * CEL, -LADO / 2 + (tz * B + sz * SUB) * CEL
			local L = SUB * CEL
			T:WriteVoxelChannels(Region3.new(Vector3.new(wx, Y0 + y1 * CEL, wz), Vector3.new(wx + L, Y0 + y2 * CEL, wz + L)), 4,
				{ SolidMaterial = MA, SolidOccupancy = OC, LiquidOccupancy = LI })
			if y1 > 0 then T:FillRegion(Region3.new(Vector3.new(wx, Y0, wz), Vector3.new(wx + L, Y0 + y1 * CEL, wz + L)), 4, M.Rock) end
		end
		task.wait()
	end
end

-- cavernas: une esferas com ruido, chao plano e paredes de rocha escura; guarda a agua que ja existe
local function caverna(cv)
	local lo, hi = Vector3.one * math.huge, -Vector3.one * math.huge
	for _, e in cv do
		local p, r = Vector3.new(e[1], e[2], e[3]), Vector3.one * (e[4] + 8); lo = lo:Min(p - r); hi = hi:Max(p + r)
	end
	local reg = Region3.new(lo, hi):ExpandToGrid(4); local d = T:ReadVoxelChannels(reg, 4, { "SolidMaterial", "SolidOccupancy", "LiquidOccupancy" })
	local o0 = reg.CFrame.Position - reg.Size / 2
	local MA, OC, LI = d.SolidMaterial, d.SolidOccupancy, d.LiquidOccupancy
	for x = 1, #OC do for y = 1, #OC[1] do for z = 1, #OC[1][1] do
		local px, py, pz = o0.X + x * 4 - 2, o0.Y + y * 4 - 2, o0.Z + z * 4 - 2
		local s = math.huge
		for _, e in cv do
			local dx, dy, dz = px - e[1], (py - e[2]) * 1.15, pz - e[3]
			s = min(s, max(sqrt(dx * dx + dy * dy + dz * dz) - e[4], (e[2] - e[4] * .42) - py))
		end
		s += 2.6 * math.noise(px * .07, py * .09, pz * .07)
		if s < 7 and OC[x][y][z] > 0 then
			local o = min(OC[x][y][z], clamp(.5 + s / 4, 0, 1))
			OC[x][y][z] = if o < .02 then 0 else o
			MA[x][y][z] = if o < .02 then M.Air elseif math.noise(px * .05, 7, pz * .05) > .1 then M.Basalt else M.Rock
		end
	end end task.wait() end
	T:WriteVoxelChannels(reg, 4, { SolidMaterial = MA, SolidOccupancy = OC, LiquidOccupancy = LI })
end

G.rodando = true; G.t0 = os.clock()
local ordem = {} -- do centro para fora
for tx = 0, 3 do for tz = 0, 3 do table.insert(ordem, { tx, tz, (tx - 1.5) ^ 2 + (tz - 1.5) ^ 2 }) end end
table.sort(ordem, function(a, b) return a[3] < b[3] end)
for _, o in ordem do
	local k = `{o[1]}_{o[2]}`
	if not G.feitos[k] then
		local ok, e = pcall(bloco, o[1], o[2])
		if ok then G.feitos[k] = true else G.erros[k] = tostring(e) end
	end
end
G.cavernas = 0
for i, cv in CAVERNAS do local ok, e = pcall(caverna, cv); if ok then G.cavernas += 1 else G.erros["cav" .. i] = tostring(e) end end
G.rodando = false; G.tempo = os.clock() - G.t0
