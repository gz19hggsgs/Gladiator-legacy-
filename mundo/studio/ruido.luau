-- Calcula o math.noise (o mesmo do Roblox) usado nas paredes das cavernas. uso: lune run ruido.luau <mundo.json> <pasta de saida>
local fs, serde, process = require("@lune/fs"), require("@lune/serde"), require("@lune/process")
local cav = serde.decode("json", fs.readFile(process.args[1])).cavernas
for n, c in cav do
	local lo, hi = { math.huge, math.huge, math.huge }, { -math.huge, -math.huge, -math.huge }
	for _, e in c.esferas do for k = 1, 3 do lo[k] = math.min(lo[k], e[k] - e[4] - 8); hi[k] = math.max(hi[k], e[k] + e[4] + 8) end end
	local a, t = {}, {}; for k = 1, 3 do a[k] = math.floor(lo[k] / 4); t[k] = math.ceil(hi[k] / 4) - a[k] end
	local b = buffer.create(24 + t[1] * t[2] * t[3] * 8); for k = 1, 3 do buffer.writei32(b, (k - 1) * 4, a[k]); buffer.writei32(b, (k + 2) * 4, t[k]) end
	local o = 24
	for y = 0, t[2] - 1 do for z = 0, t[3] - 1 do for x = 0, t[1] - 1 do
		local px, py, pz = (a[1] + x) * 4 + 2, (a[2] + y) * 4 + 2, (a[3] + z) * 4 + 2
		buffer.writef32(b, o, math.noise(px * .07, py * .09, pz * .07)); buffer.writef32(b, o + 4, math.noise(px * .05, 7, pz * .05)); o += 8
	end end end
	fs.writeFile(`{process.args[2]}/cav{n}.bin`, buffer.tostring(b))
end
print(#cav, "cavernas")
