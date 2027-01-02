--!nonstrict
-- Aviso simples entre modulos do cliente.
local Sinal = {}; Sinal.__index = Sinal
function Sinal.novo() return setmetatable({ l = {} }, Sinal) end
function Sinal:liga(f) table.insert(self.l, f); return function() local i = table.find(self.l, f); if i then table.remove(self.l, i) end end end
function Sinal:dispara(...) for _, f in table.clone(self.l) do f(...) end end
return Sinal
