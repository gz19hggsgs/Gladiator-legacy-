"""Escreve docs/biblioteca-cidades.md a partir do catalogo. uso: python modelos/guia_cidades.py"""
import json, os, re
A = os.path.dirname(os.path.abspath(__file__)); J = json.load(open(f"{A}/cidades/catalogo.json")); cat, mon = J["pecas"], J["montagens"]; n = lambda v: f"{v:,}".replace(",", "."); tri = [d["triangulos"] for d in cat.values()]; tm = [d["triangulos"] for d in mon.values()]
C = {"Valdora": ("cidade dos aventureiros", "casas de enxaimel e pedra com telha de barro, hera e flores; torre de guilda"), "Ironhold": ("cidade dos ferreiros", "basalto e ferro rebitado, telhado de chapa, chaminés altas, forja aberta e alto-forno"), "Silverbrook": ("cidade dos comerciantes", "tijolo e cantaria com frontões de degrau e de sino, arcada de mercado, canal com barco e Casa de Leilões com relógio"), "Stonehaven": ("cidade dos guerreiros", "casas de tronco com telha de madeira, cumeeira curva e cabeças de dragão, paliçada, escudos e área de treino"), "Eldoria": ("cidade dos encantamentos", "torres claras com telhado de escama verde-água, janelas em ogiva, runas e cristais"), "Ravenwood": ("cidade dos espíritos", "madeira escura, telhado curvo cor de ameixa, janela-lua, lanternas lilás, pagode e santuário do ovo espiritual")}
K = {"caixa": "caixa", "casco": "casco", "precisa": "precisa (dá para passar)", "poste": "coluna fina", "nenhuma": "não"}
fala = lambda s: re.sub(r"(?<=[a-z])(?=[A-Z])", " ", s).replace("Forja", "Forja").replace("Fundicao", "Fundição").replace("Casa De Leiloes", "Casa de Leilões").replace("Salao Dos", "Salão dos").replace("Casa De", "Casa de").replace("Torre De", "Torre de").replace("Casa Dos", "Casa dos").replace("Santuario Dos Espiritos", "Santuário dos Espíritos")
L = [f"""# Biblioteca das seis cidades

{len(cat)} peças modulares em 15 famílias e {len(mon)} construções já combinadas, feitas no Blender com a skill roblox-modelagem-detalhada do luisgroblox. Os efeitos seguem a skill roblox-vfx-personalizado. Nada aqui foi colocado no mapa e a Etapa 02 não começou.

As imagens são renders do Blender com os mesmos arquivos `.glb` que vão para o Studio. Não são capturas do jogo: luz, céu e água lá serão os do Roblox. O chão de grama e a água do canal são só cenário da foto.

## As cidades

| Cidade | Identidade |
|---|---|
""" + "\n".join(f"| **{c}**, {a} | {b} |" for c, (a, b) in C.items()) + """

O que une as seis: mesma escala, mesmas quinas chanfradas, mesma pintura à mão, pedra lavanda, musgo e madeira aquecida. O que separa: forma do telhado, material da parede, cor de destaque e cor da luz.

## Como as peças se encaixam

- Duas plantas em todas as cidades: **A** (16 x 16 studs) e **B** (24 x 16 studs).
- Térreo com 12 studs de altura, andar com 10. O telhado apoia em cima do último andar. Para montar: térreo em 0, andar em 12, outro andar em 22, telhado no topo.
- Peças com a mesma planta se trocam entre si, até de uma cidade para outra.
- Muralha em trechos de 24 studs; caminho reto em trechos de 12 x 16; curva de 90 graus e largo redondo com o símbolo da cidade.
- A frente de cada peça olha para `-Z` no Roblox, com o ponto de apoio no chão. Telhados e andares têm o ponto de apoio na base. Placas, sacadas e varandas têm o ponto de apoio na parede.

As casas são fechadas: têm porta e janelas modeladas por fora, mas **não têm interior**. A forja de Ironhold, a arcada de Silverbrook, os pórticos e os portões são abertos.

## Como levar para o Roblox Studio

1. Em **Início > Importar**, escolha os `.glb` de `modelos/cidades/`, um por família. Importe o arquivo inteiro, sem mudar as opções.
2. Opcional, para já sair com fumaça e fagulhas: clique com o botão direito em `ServerStorage` > **Inserir do arquivo** e escolha [`efeitos/EfeitosCidades.rbxm`](../efeitos/EfeitosCidades.rbxm).
3. Abra [`modelos/cidades/montar-cidades.luau`](../modelos/cidades/montar-cidades.luau), copie tudo, cole na **barra de comandos** e rode.
4. Tudo aparece em `ServerStorage.Cidades`, por cidade: `Pecas` (cada peça separada) e `Casas` (construções montadas). O script ancora, acerta a frente, cria colisão e acende o que brilha.
5. Confira e apague do `Workspace` o que foi importado. O script não apaga nada sozinho e pode ser rodado de novo.

Importar cria arquivos privados (malha e texturas) na sua conta Roblox.

| Arquivo de cada família | Para que serve |
|---|---|
| `<Família>.glb` | importar no Studio (formato recomendado) |
| `<Família>.fbx` | alternativa, se o `.glb` der problema |
| `<Família>.blend` | editar no Blender |
| `texturas/` | as imagens da família: um conjunto só para todas as peças dela |
| `variacoes.jpg` | foto de cada peça, com tamanho e triângulos |

## Efeitos

`EfeitosCidades.rbxm` tem 8 efeitos: fumaça de chaminé, fumaça de forja com brasa, incenso lilás, fagulhas, fogo, pó arcano, luz de espírito e respingo de fonte. O mais pesado mantém no máximo 26 partículas. Dois desenhos próprios, `runa.png` e `espirito.png` (em `efeitos/texturas/`), ainda não foram enviados à sua conta: envie, cole o ID no campo `Texture` e ligue `Enabled` nos emissores `Runa` e `Espirito`.

## O que foi conferido e o que falta

Conferido: todos os `.glb` foram relidos fora do Blender (malhas, texturas, mapeamento, triângulos sem área) e passaram por um detector de faces sobrepostas, que são as que piscam no jogo. O `montar-cidades.luau` passou num teste que imita o Studio, com a malha chegando de frente e de costas (`modelos/testar-montar-cidades.luau`).

Falta conferir no Studio de verdade: a importação, a aparência com a luz do Roblox, os efeitos em movimento, a colisão andando com o personagem e o desempenho no celular.
"""]
L.append(f"""## Peso

{n(sum(tri))} triângulos somando as {len(cat)} peças. Uma construção montada tem de {n(min(tm))} a {n(max(tm))}. Cada família usa um conjunto de texturas de 1024 px. Para o celular: ligue `StreamingEnabled`, repita as mesmas construções em vez de criar cópias diferentes e deixe a sombra só nas peças grandes (o script já faz isso).
""")
for c, (a, b) in C.items():
    L.append(f"## {c}\n\n![Rua de {c}](capturas/cidades/rua-{c.lower()}.jpg)\n![Construções de {c}](capturas/cidades/casas-{c.lower()}.jpg)\n![Peças de {c}](capturas/cidades/pecas-{c.lower()}.jpg)\n\n| Construção montada | Peças | Triângulos |\n|---|---|---|")
    L += [f"| {fala(k[len(c):])} (`{k}`) | {len(d['pecas'])} | {n(d['triangulos'])} |" for k, d in mon.items() if k.startswith(c)]; L.append("")
L.append("## Objetos comuns e caminhos\n\n![Objetos comuns](capturas/cidades/pecas-comuns.jpg)\n![Caminhos](capturas/cidades/pecas-caminhos.jpg)\n\n## Catálogo de peças\n\nMedidas em studs: largura x altura x profundidade.\n\n| Peça | Pasta | Studs | Triângulos | Colisão | Brilha | Efeito |\n|---|---|---|---|---|---|---|")
for p, d in sorted(cat.items(), key=lambda i: (i[1]["familia"], i[0])): D = "Comum" if d["familia"].startswith("Comum") else d["cidade"]; L.append(f"| {p} | [{d['familia']}](../modelos/cidades/{D}/{d['familia']}) | {' x '.join(f'{v:g}'.replace('.', ',') for v in d['studs'])} | {n(d['triangulos'])} | {K[d['colisao']]} | {'sim' if d['brilho'] else ''} | {d.get('efeito', '')} |")
L.append("""
## Refazer ou criar variações

`modelos/urbe.py` é o kit de arquitetura, `modelos/<cidade>_casas.py` e `<cidade>_urbano.py` desenham as peças, `modelos/montagens.py` diz quais peças formam cada construção. Com o Blender e a skill instalados:

```
modelos/gerar.sh --final valdora_casas valdora_urbano
python modelos/organizar_cidades.py --mover
python modelos/pranchas_cidades.py
python modelos/guia_cidades.py
lune run modelos/testar-montar-cidades.luau
```
""")
open(f"{A}/../docs/biblioteca-cidades.md", "w").write("\n".join(L)); print(len(cat), "pecas e", len(mon), "construcoes no guia")
