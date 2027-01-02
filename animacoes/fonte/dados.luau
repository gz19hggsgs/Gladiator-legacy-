-- Passa o studio/Dados.luau dos equipamentos para JSON, para o Python ler
local fs, serde, process = require("@lune/fs"), require("@lune/serde"), require("@lune/process")
local luau = require("@lune/luau"); local d = luau.load(fs.readFile(process.args[1] .. ".luau"))(); fs.writeFile(process.args[2], serde.encode("json", d))
