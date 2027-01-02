"""Troca trechos exatos em um arquivo; para se o trecho nao existir ou se repetir."""
def t(a, *p):
    s = open(a).read()
    for x, y in p:
        assert s.count(x) == 1, (a, x[:60], s.count(x)); s = s.replace(x, y)
    open(a, "w").write(s)
