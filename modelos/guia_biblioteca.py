"""Escreve docs/biblioteca-natureza.md a partir do catalogo. uso: python modelos/guia_biblioteca.py"""
import json, os
A = os.path.dirname(os.path.abspath(__file__)); cat = json.load(open(f"{A}/biblioteca/catalogo.json"))
T = {"01-arvores": "Árvores", "02-arbustos-e-flores": "Arbustos, gramíneas, flores e samambaias", "03-cogumelos-e-fantasia": "Cogumelos e plantas de fantasia", "04-luminosas": "Plantas luminosas", "05-rochas": "Rochas e formações", "06-troncos-e-raizes": "Troncos, galhos e raízes", "07-agua-e-margem": "Água e margem", "08-cavernas": "Cavernas", "09-cachoeiras": "Cachoeiras"}
K = {"tronco": "só o tronco", "solida": "sim", "nenhuma": "não"}; fam = sorted({(d["categoria"], d["familia"]) for d in cat.values()}); tri = [d["triangulos"] for d in cat.values()]
L = [f"""# Biblioteca de natureza

{len(cat)} peças em {len(fam)} famílias, feitas no Blender com a skill roblox-modelagem-detalhada do luisgroblox. Os efeitos seguem a skill roblox-vfx-personalizado. Nada aqui foi colocado no mapa.

![Canto da floresta](capturas/biblioteca/cena-floresta.jpg)
![Cachoeira e lago](capturas/biblioteca/cena-cachoeira.jpg)
![Gruta luminosa](capturas/biblioteca/cena-caverna.jpg)

As imagens são renders do Blender com os mesmos arquivos `.glb` que vão para o Studio. Não são capturas do jogo: a luz e a água lá serão as do Roblox. O chão, a água e as paredes destas cenas são só cenário da foto e não fazem parte da biblioteca.

## O que tem em cada pasta

`modelos/biblioteca/<categoria>/<Família>/`

| Arquivo | Para que serve |
|---|---|
| `<Família>.glb` | importar no Studio (formato recomendado) |
| `<Família>.fbx` | alternativa, se o `.glb` der problema |
| `<Família>.blend` | editar no Blender |
| `texturas/` | as imagens da família, separadas |
| `variacoes.jpg` | foto de cada peça, com tamanho e triângulos |
| `montar.luau` | monta só esta família, no tamanho original |

Cada família usa um único conjunto de texturas para todas as suas peças, o que poupa memória no celular.

## Como levar para o Roblox Studio

1. Abra o lugar no Studio. Em **Início > Importar**, escolha os `.glb` que quiser, um por família. Confirme a importação sem mudar as opções.
2. Abra [`modelos/biblioteca/preparar.luau`](../modelos/biblioteca/preparar.luau), copie tudo, cole na **barra de comandos** e rode.
3. As peças prontas aparecem em `ServerStorage.Natureza`, separadas por categoria: no tamanho do jogo, ancoradas, com o ponto de apoio no chão (ou no teto, nas que pendem), com a parte luminosa em neon e com colisão.
4. Confira e apague do `Workspace` o que foi importado. O script não apaga nada sozinho e pode ser rodado de novo.

Peças de teto (estalactites, cortina de pedra, raiz pendente, cordão luminoso) têm uma base de pedra: encaixe essa base no teto da caverna, para parecer que nascem dele. O mesmo vale para a parte de baixo das rochas, que pode entrar um pouco no chão.

Importar cria arquivos privados (malha e texturas) na sua conta Roblox.

## Efeitos

[`efeitos/EfeitosNatureza.rbxm`](../efeitos/EfeitosNatureza.rbxm) traz 12 efeitos prontos: vaga-lumes, folhas caindo, névoa, pingos, respingo e outros. No Studio, clique com o botão direito em `ServerStorage` > **Inserir do arquivo**. O atributo `UsarEm` de cada efeito diz onde ele combina.

Três efeitos vêm desligados: `FolhasDeCobre`, `FolhasDeSalvia` e `SementesAoVento`. Eles usam desenhos próprios que ainda não foram enviados à sua conta. Envie `folha.png` e `semente.png` (em `efeitos/texturas/`), cole o ID no campo `Texture` e ligue `Enabled`.

## O que foi conferido e o que falta

Conferido: todos os `.glb` foram relidos fora do Blender (malhas, textura, mapeamento, triângulos sem área, limite de cada tipo). Nenhuma peça tem parte solta no ar, fora os cogumelos de parede, que são separados de propósito. O `preparar.luau` passou num teste que imita o Studio (`modelos/testar-preparar.luau`).

Falta conferir no Studio de verdade: a importação, a aparência com a luz do Roblox, os efeitos em movimento e o desempenho no celular.

## Catálogo

{sum(tri):,} triângulos somando as {len(cat)} peças; de {min(tri)} a {max(tri):,} por peça. Medidas em studs, já no tamanho do jogo: largura x altura x profundidade.
""".replace("13,", "13,")]
n = lambda v: f"{v:,}".replace(",", "."); L[0] = L[0].replace(f"{sum(tri):,}", n(sum(tri))).replace(f"{max(tri):,}", n(max(tri)))
for c, t in T.items():
    L.append(f"### {t}\n\n![{t}](capturas/biblioteca/{c}.jpg)\n\n| Peça | Família | No jogo (studs) | Triângulos | Colisão | Brilha |\n|---|---|---|---|---|---|")
    for p, d in sorted(cat.items(), key=lambda i: (i[1]["familia"], i[0])):
        if d["categoria"] == c: L.append(f"| {p} | [{d['familia']}](../modelos/biblioteca/{c}/{d['familia']}) | {' x '.join(f'{v:g}'.replace('.', ',') for v in d['studs_no_jogo'])} | {n(d['triangulos'])} | {K[d['colisao']]} | {'sim' if d['brilho'] else ''} |")
    L.append("")
L.append("""## Refazer ou criar variações

`modelos/<familia>.py` desenha a família, `modelos/kit.py` tem as peças comuns. Com o Blender e a skill instalados:

```
modelos/gerar.sh --final carvalho rocha
python modelos/organizar.py --mover
python modelos/pranchas.py
python modelos/guia_biblioteca.py
```
""")
open(f"{A}/../docs/biblioteca-natureza.md", "w").write("\n".join(L)); print(len(cat), "pecas no guia")
