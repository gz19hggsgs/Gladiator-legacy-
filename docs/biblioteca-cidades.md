# Biblioteca das seis cidades

199 peças modulares em 15 famílias e 41 construções já combinadas, feitas no Blender com a skill roblox-modelagem-detalhada do luisgroblox. Os efeitos seguem a skill roblox-vfx-personalizado. Nada aqui foi colocado no mapa e a Etapa 02 não começou.

As imagens são renders do Blender com os mesmos arquivos `.glb` que vão para o Studio. Não são capturas do jogo: luz, céu e água lá serão os do Roblox. O chão de grama e a água do canal são só cenário da foto.

## As cidades

| Cidade | Identidade |
|---|---|
| **Valdora**, cidade dos aventureiros | casas de enxaimel e pedra com telha de barro, hera e flores; torre de guilda |
| **Ironhold**, cidade dos ferreiros | basalto e ferro rebitado, telhado de chapa, chaminés altas, forja aberta e alto-forno |
| **Silverbrook**, cidade dos comerciantes | tijolo e cantaria com frontões de degrau e de sino, arcada de mercado, canal com barco e Casa de Leilões com relógio |
| **Stonehaven**, cidade dos guerreiros | casas de tronco com telha de madeira, cumeeira curva e cabeças de dragão, paliçada, escudos e área de treino |
| **Eldoria**, cidade dos encantamentos | torres claras com telhado de escama verde-água, janelas em ogiva, runas e cristais |
| **Ravenwood**, cidade dos espíritos | madeira escura, telhado curvo cor de ameixa, janela-lua, lanternas lilás, pagode e santuário do ovo espiritual |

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

## Peso

294.158 triângulos somando as 199 peças. Uma construção montada tem de 4.408 a 19.439. Cada família usa um conjunto de texturas de 1024 px. Para o celular: ligue `StreamingEnabled`, repita as mesmas construções em vez de criar cópias diferentes e deixe a sombra só nas peças grandes (o script já faz isso).

## Valdora

![Rua de Valdora](capturas/cidades/rua-valdora.jpg)
![Construções de Valdora](capturas/cidades/casas-valdora.jpg)
![Peças de Valdora](capturas/cidades/pecas-valdora.jpg)

| Construção montada | Peças | Triângulos |
|---|---|---|
| Casa Pequena (`ValdoraCasaPequena`) | 3 | 5.578 |
| Casa Alta (`ValdoraCasaAlta`) | 4 | 7.096 |
| Casa Longa (`ValdoraCasaLonga`) | 4 | 8.129 |
| Sobrado (`ValdoraSobrado`) | 5 | 9.893 |
| Loja (`ValdoraLoja`) | 4 | 9.106 |
| Taverna (`ValdoraTaverna`) | 7 | 12.156 |
| Guilda (`ValdoraGuilda`) | 7 | 16.737 |

## Ironhold

![Rua de Ironhold](capturas/cidades/rua-ironhold.jpg)
![Construções de Ironhold](capturas/cidades/casas-ironhold.jpg)
![Peças de Ironhold](capturas/cidades/pecas-ironhold.jpg)

| Construção montada | Peças | Triângulos |
|---|---|---|
| Casa Pequena (`IronholdCasaPequena`) | 3 | 4.408 |
| Casa Alta (`IronholdCasaAlta`) | 5 | 6.454 |
| Casa Longa (`IronholdCasaLonga`) | 4 | 5.691 |
| Sobrado (`IronholdSobrado`) | 4 | 7.443 |
| Forja (`IronholdForja`) | 4 | 5.898 |
| Taverna (`IronholdTaverna`) | 7 | 8.792 |
| Fundição (`IronholdFundicao`) | 7 | 10.551 |

## Silverbrook

![Rua de Silverbrook](capturas/cidades/rua-silverbrook.jpg)
![Construções de Silverbrook](capturas/cidades/casas-silverbrook.jpg)
![Peças de Silverbrook](capturas/cidades/pecas-silverbrook.jpg)

| Construção montada | Peças | Triângulos |
|---|---|---|
| Casa Pequena (`SilverbrookCasaPequena`) | 3 | 5.867 |
| Casa Alta (`SilverbrookCasaAlta`) | 6 | 11.283 |
| Casa Longa (`SilverbrookCasaLonga`) | 3 | 6.784 |
| Sobrado (`SilverbrookSobrado`) | 5 | 10.008 |
| Loja (`SilverbrookLoja`) | 5 | 8.298 |
| Taverna (`SilverbrookTaverna`) | 6 | 9.936 |
| Casa de Leilões (`SilverbrookCasaDeLeiloes`) | 8 | 13.198 |

## Stonehaven

![Rua de Stonehaven](capturas/cidades/rua-stonehaven.jpg)
![Construções de Stonehaven](capturas/cidades/casas-stonehaven.jpg)
![Peças de Stonehaven](capturas/cidades/pecas-stonehaven.jpg)

| Construção montada | Peças | Triângulos |
|---|---|---|
| Casa Pequena (`StonehavenCasaPequena`) | 3 | 5.893 |
| Casa Alta (`StonehavenCasaAlta`) | 5 | 7.815 |
| Casa Longa (`StonehavenCasaLonga`) | 4 | 7.244 |
| Taverna (`StonehavenTaverna`) | 6 | 11.711 |
| Quartel (`StonehavenQuartel`) | 6 | 13.116 |
| Salão dos Guerreiros (`StonehavenSalaoDosGuerreiros`) | 9 | 19.439 |

## Eldoria

![Rua de Eldoria](capturas/cidades/rua-eldoria.jpg)
![Construções de Eldoria](capturas/cidades/casas-eldoria.jpg)
![Peças de Eldoria](capturas/cidades/pecas-eldoria.jpg)

| Construção montada | Peças | Triângulos |
|---|---|---|
| Casa Redonda (`EldoriaCasaRedonda`) | 2 | 5.164 |
| Torre de Estudo (`EldoriaTorreDeEstudo`) | 5 | 9.214 |
| Casa Longa (`EldoriaCasaLonga`) | 2 | 7.640 |
| Biblioteca (`EldoriaBiblioteca`) | 5 | 10.645 |
| Taverna (`EldoriaTaverna`) | 5 | 11.571 |
| Casa de Encantamentos (`EldoriaCasaDeEncantamentos`) | 8 | 18.469 |
| Torre Arcana (`EldoriaTorreArcana`) | 3 | 5.905 |

## Ravenwood

![Rua de Ravenwood](capturas/cidades/rua-ravenwood.jpg)
![Construções de Ravenwood](capturas/cidades/casas-ravenwood.jpg)
![Peças de Ravenwood](capturas/cidades/pecas-ravenwood.jpg)

| Construção montada | Peças | Triângulos |
|---|---|---|
| Casa Pequena (`RavenwoodCasaPequena`) | 2 | 4.720 |
| Casa Alta (`RavenwoodCasaAlta`) | 4 | 7.790 |
| Casa Longa (`RavenwoodCasaLonga`) | 3 | 7.498 |
| Sobrado (`RavenwoodSobrado`) | 3 | 9.320 |
| Taverna (`RavenwoodTaverna`) | 6 | 12.782 |
| Casa dos Companheiros (`RavenwoodCasaDosCompanheiros`) | 5 | 14.224 |
| Santuário dos Espíritos (`RavenwoodSantuarioDosEspiritos`) | 2 | 9.767 |

## Objetos comuns e caminhos

![Objetos comuns](capturas/cidades/pecas-comuns.jpg)
![Caminhos](capturas/cidades/pecas-caminhos.jpg)

## Catálogo de peças

Medidas em studs: largura x altura x profundidade.

| Peça | Pasta | Studs | Triângulos | Colisão | Brilha | Efeito |
|---|---|---|---|---|---|---|
| EldoriaCaminhoCurva | [ComumCaminho](../modelos/cidades/Comum/ComumCaminho) | 14,3 x 1,2 x 14,2 | 268 | precisa (dá para passar) |  |  |
| EldoriaCaminhoLargo | [ComumCaminho](../modelos/cidades/Comum/ComumCaminho) | 20,1 x 1,3 x 20,1 | 660 | casco | sim |  |
| EldoriaCaminhoReto | [ComumCaminho](../modelos/cidades/Comum/ComumCaminho) | 12 x 1,2 x 16 | 252 | caixa |  |  |
| IronholdCaminhoCurva | [ComumCaminho](../modelos/cidades/Comum/ComumCaminho) | 14,3 x 1,3 x 14,4 | 308 | precisa (dá para passar) |  |  |
| IronholdCaminhoLargo | [ComumCaminho](../modelos/cidades/Comum/ComumCaminho) | 20,2 x 1,4 x 20,2 | 737 | casco |  |  |
| IronholdCaminhoReto | [ComumCaminho](../modelos/cidades/Comum/ComumCaminho) | 12 x 1,3 x 16,1 | 322 | caixa |  |  |
| RavenwoodCaminhoCurva | [ComumCaminho](../modelos/cidades/Comum/ComumCaminho) | 14,6 x 1,3 x 14,5 | 168 | precisa (dá para passar) |  |  |
| RavenwoodCaminhoLargo | [ComumCaminho](../modelos/cidades/Comum/ComumCaminho) | 20,1 x 1,4 x 20,1 | 666 | casco |  |  |
| RavenwoodCaminhoReto | [ComumCaminho](../modelos/cidades/Comum/ComumCaminho) | 12 x 1,3 x 16 | 132 | caixa |  |  |
| SilverbrookCaminhoCurva | [ComumCaminho](../modelos/cidades/Comum/ComumCaminho) | 14,2 x 1,3 x 14,3 | 548 | precisa (dá para passar) |  |  |
| SilverbrookCaminhoLargo | [ComumCaminho](../modelos/cidades/Comum/ComumCaminho) | 20,1 x 1,4 x 20 | 754 | casco |  |  |
| SilverbrookCaminhoReto | [ComumCaminho](../modelos/cidades/Comum/ComumCaminho) | 12 x 1,3 x 16,7 | 792 | caixa |  |  |
| StonehavenCaminhoCurva | [ComumCaminho](../modelos/cidades/Comum/ComumCaminho) | 14,7 x 1,4 x 14,8 | 248 | precisa (dá para passar) |  |  |
| StonehavenCaminhoLargo | [ComumCaminho](../modelos/cidades/Comum/ComumCaminho) | 20 x 2,1 x 20,1 | 714 | casco |  |  |
| StonehavenCaminhoReto | [ComumCaminho](../modelos/cidades/Comum/ComumCaminho) | 12,6 x 1,4 x 16 | 252 | caixa |  |  |
| ValdoraCaminhoCurva | [ComumCaminho](../modelos/cidades/Comum/ComumCaminho) | 14,3 x 1,3 x 14,4 | 258 | precisa (dá para passar) |  |  |
| ValdoraCaminhoLargo | [ComumCaminho](../modelos/cidades/Comum/ComumCaminho) | 20,1 x 1,3 x 20,1 | 622 | casco |  |  |
| ValdoraCaminhoReto | [ComumCaminho](../modelos/cidades/Comum/ComumCaminho) | 12 x 1,3 x 16 | 292 | caixa |  |  |
| Barril | [ComumCarga](../modelos/cidades/Comum/ComumCarga) | 3,1 x 4,2 x 2,9 | 348 | casco |  |  |
| BarrilAberto | [ComumCarga](../modelos/cidades/Comum/ComumCarga) | 3,2 x 5,2 x 3 | 722 | casco |  |  |
| BarrilTorneira | [ComumCarga](../modelos/cidades/Comum/ComumCarga) | 3,6 x 3,8 x 5,5 | 568 | casco |  |  |
| BarrisPilha | [ComumCarga](../modelos/cidades/Comum/ComumCarga) | 6,3 x 7,1 x 6 | 1.392 | casco |  |  |
| Caixote | [ComumCarga](../modelos/cidades/Comum/ComumCarga) | 3,2 x 3 x 3,2 | 412 | caixa |  |  |
| CaixoteFruta | [ComumCarga](../modelos/cidades/Comum/ComumCarga) | 4,4 x 1,7 x 3 | 950 | caixa |  |  |
| CaixotesPilha | [ComumCarga](../modelos/cidades/Comum/ComumCarga) | 7,1 x 5,8 x 6,2 | 1.648 | casco |  |  |
| CarrinhoMao | [ComumCarga](../modelos/cidades/Comum/ComumCarga) | 8,6 x 4,9 x 3,8 | 570 | casco |  |  |
| CarrocaAberta | [ComumCarga](../modelos/cidades/Comum/ComumCarga) | 16,7 x 6,3 x 7,3 | 1.971 | casco |  |  |
| CarrocaCoberta | [ComumCarga](../modelos/cidades/Comum/ComumCarga) | 18 x 9,5 x 7,5 | 1.876 | casco | sim |  |
| Cestos | [ComumCarga](../modelos/cidades/Comum/ComumCarga) | 5,6 x 2,6 x 4,9 | 720 | casco |  |  |
| Escada | [ComumCarga](../modelos/cidades/Comum/ComumCarga) | 3 x 12,1 x 3,4 | 248 | casco |  |  |
| FenoFardo | [ComumCarga](../modelos/cidades/Comum/ComumCarga) | 5 x 2,9 x 3,3 | 422 | caixa |  |  |
| FenoMonte | [ComumCarga](../modelos/cidades/Comum/ComumCarga) | 8,9 x 7,5 x 9,2 | 406 | casco |  |  |
| Lenha | [ComumCarga](../modelos/cidades/Comum/ComumCarga) | 7,9 x 4,4 x 4,8 | 964 | caixa |  |  |
| Potes | [ComumCarga](../modelos/cidades/Comum/ComumCarga) | 7,9 x 4,4 x 4,5 | 712 | casco |  |  |
| Sacos | [ComumCarga](../modelos/cidades/Comum/ComumCarga) | 6,4 x 3,6 x 6,1 | 722 | casco |  |  |
| TocoLenha | [ComumCarga](../modelos/cidades/Comum/ComumCarga) | 8,2 x 3,5 x 4,8 | 272 | caixa |  |  |
| ArcoFlorido | [ComumPraca](../modelos/cidades/Comum/ComumPraca) | 10 x 13,5 x 4,4 | 1.340 | precisa (dá para passar) |  |  |
| Bigorna | [ComumPraca](../modelos/cidades/Comum/ComumPraca) | 4 x 4,9 x 3,3 | 314 | casco |  |  |
| Braseiro | [ComumPraca](../modelos/cidades/Comum/ComumPraca) | 3,7 x 4,8 x 3,6 | 365 | coluna fina | sim | FogoVivo |
| Canteiro | [ComumPraca](../modelos/cidades/Comum/ComumPraca) | 7,9 x 3,5 x 3,8 | 492 | caixa |  |  |
| Cocho | [ComumPraca](../modelos/cidades/Comum/ComumPraca) | 8,5 x 2,9 x 3,8 | 164 | caixa |  |  |
| EstatuaHeroi | [ComumPraca](../modelos/cidades/Comum/ComumPraca) | 6,2 x 14,5 x 6,4 | 1.642 | casco | sim |  |
| MesaRedonda | [ComumPraca](../modelos/cidades/Comum/ComumPraca) | 9,4 x 4,5 x 8,7 | 606 | casco |  |  |
| MesaTaverna | [ComumPraca](../modelos/cidades/Comum/ComumPraca) | 8,8 x 4,1 x 8,4 | 800 | caixa | sim |  |
| PlacaDirecao | [ComumPraca](../modelos/cidades/Comum/ComumPraca) | 7,6 x 11,4 x 3,2 | 279 | coluna fina |  |  |
| PocoAberto | [ComumPraca](../modelos/cidades/Comum/ComumPraca) | 11,1 x 10,6 x 11 | 1.284 | casco |  |  |
| PocoTelhado | [ComumPraca](../modelos/cidades/Comum/ComumPraca) | 9,9 x 14,3 x 10,4 | 1.781 | casco |  |  |
| QuadroAvisos | [ComumPraca](../modelos/cidades/Comum/ComumPraca) | 9,9 x 11 x 4,8 | 929 | caixa |  |  |
| Varal | [ComumPraca](../modelos/cidades/Comum/ComumPraca) | 12,1 x 8 x 2,4 | 360 | não |  |  |
| VasoArvore | [ComumPraca](../modelos/cidades/Comum/ComumPraca) | 6,4 x 11,5 x 6,4 | 778 | coluna fina |  |  |
| EldoriaAndarA | [EldoriaCasas](../modelos/cidades/Eldoria/EldoriaCasas) | 16 x 10 x 16 | 1.446 | caixa | sim |  |
| EldoriaAndarB | [EldoriaCasas](../modelos/cidades/Eldoria/EldoriaCasas) | 28,2 x 10 x 20,4 | 2.389 | caixa | sim |  |
| EldoriaArcobotante | [EldoriaCasas](../modelos/cidades/Eldoria/EldoriaCasas) | 12,6 x 21,3 x 2,6 | 308 | precisa (dá para passar) | sim |  |
| EldoriaPinaculo | [EldoriaCasas](../modelos/cidades/Eldoria/EldoriaCasas) | 4,2 x 16,3 x 4,2 | 421 | não | sim |  |
| EldoriaPlaca | [EldoriaCasas](../modelos/cidades/Eldoria/EldoriaCasas) | 0,4 x 6,4 x 5,2 | 384 | não | sim |  |
| EldoriaSacada | [EldoriaCasas](../modelos/cidades/Eldoria/EldoriaCasas) | 11,1 x 7,4 x 8,8 | 1.158 | precisa (dá para passar) | sim |  |
| EldoriaTelhadoA | [EldoriaCasas](../modelos/cidades/Eldoria/EldoriaCasas) | 19,7 x 27,1 x 19,5 | 2.722 | casco | sim |  |
| EldoriaTelhadoB | [EldoriaCasas](../modelos/cidades/Eldoria/EldoriaCasas) | 28,4 x 18,2 x 20,6 | 4.236 | casco | sim |  |
| EldoriaTerreoA | [EldoriaCasas](../modelos/cidades/Eldoria/EldoriaCasas) | 20,8 x 12 x 20,6 | 2.442 | caixa | sim |  |
| EldoriaTerreoB | [EldoriaCasas](../modelos/cidades/Eldoria/EldoriaCasas) | 28,2 x 12,1 x 21,2 | 3.404 | caixa | sim |  |
| EldoriaTorre | [EldoriaCasas](../modelos/cidades/Eldoria/EldoriaCasas) | 17 x 74 x 21,3 | 5.063 | casco | sim | PoArcano |
| EldoriaAltar | [EldoriaUrbano](../modelos/cidades/Eldoria/EldoriaUrbano) | 13,3 x 8,8 x 13,3 | 1.232 | casco | sim | PoArcano |
| EldoriaBanco | [EldoriaUrbano](../modelos/cidades/Eldoria/EldoriaUrbano) | 7,7 x 2 x 2,7 | 176 | casco |  |  |
| EldoriaBarraca | [EldoriaUrbano](../modelos/cidades/Eldoria/EldoriaUrbano) | 11,7 x 15,4 x 11,7 | 1.426 | precisa (dá para passar) | sim |  |
| EldoriaCerca | [EldoriaUrbano](../modelos/cidades/Eldoria/EldoriaUrbano) | 9,5 x 4,5 x 1,7 | 448 | caixa | sim |  |
| EldoriaEstandarte | [EldoriaUrbano](../modelos/cidades/Eldoria/EldoriaUrbano) | 6,6 x 18,7 x 3,6 | 456 | coluna fina | sim |  |
| EldoriaFonte | [EldoriaUrbano](../modelos/cidades/Eldoria/EldoriaUrbano) | 17 x 15,3 x 17 | 1.778 | casco | sim | PoArcano |
| EldoriaMuralha | [EldoriaUrbano](../modelos/cidades/Eldoria/EldoriaUrbano) | 24,6 x 22,1 x 6,3 | 1.490 | caixa | sim |  |
| EldoriaMuralhaTorre | [EldoriaUrbano](../modelos/cidades/Eldoria/EldoriaUrbano) | 14,5 x 37,4 x 14,5 | 1.914 | casco | sim |  |
| EldoriaObelisco | [EldoriaUrbano](../modelos/cidades/Eldoria/EldoriaUrbano) | 5,4 x 18,8 x 5,4 | 726 | casco | sim | PoArcano |
| EldoriaPonte | [EldoriaUrbano](../modelos/cidades/Eldoria/EldoriaUrbano) | 28 x 12,9 x 10,8 | 2.858 | precisa (dá para passar) | sim |  |
| EldoriaPortao | [EldoriaUrbano](../modelos/cidades/Eldoria/EldoriaUrbano) | 33,9 x 46,2 x 11,5 | 3.654 | precisa (dá para passar) | sim |  |
| EldoriaPortaoFolha | [EldoriaUrbano](../modelos/cidades/Eldoria/EldoriaUrbano) | 5,2 x 17,2 x 0,8 | 424 | caixa | sim |  |
| EldoriaPoste | [EldoriaUrbano](../modelos/cidades/Eldoria/EldoriaUrbano) | 3,6 x 17,1 x 2,9 | 558 | coluna fina | sim | PoArcano |
| IronholdAndarA | [IronholdCasas](../modelos/cidades/Ironhold/IronholdCasas) | 17,5 x 10 x 17,5 | 1.571 | caixa |  |  |
| IronholdAndarB | [IronholdCasas](../modelos/cidades/Ironhold/IronholdCasas) | 25,5 x 10,1 x 17,5 | 2.106 | caixa |  |  |
| IronholdChamine | [IronholdCasas](../modelos/cidades/Ironhold/IronholdCasas) | 5,5 x 23,4 x 5,5 | 520 | casco | sim | FumacaDeForja |
| IronholdFornalha | [IronholdCasas](../modelos/cidades/Ironhold/IronholdCasas) | 20,9 x 25,9 x 24,7 | 2.148 | precisa (dá para passar) | sim | FagulhasDeForja |
| IronholdOficina | [IronholdCasas](../modelos/cidades/Ironhold/IronholdCasas) | 25,8 x 12,9 x 18,1 | 3.051 | precisa (dá para passar) | sim | FagulhasDeForja |
| IronholdPlaca | [IronholdCasas](../modelos/cidades/Ironhold/IronholdCasas) | 1,7 x 4,4 x 4,7 | 475 | não |  |  |
| IronholdTelhadoA | [IronholdCasas](../modelos/cidades/Ironhold/IronholdCasas) | 18 x 14,9 x 18 | 1.528 | casco | sim |  |
| IronholdTelhadoB | [IronholdCasas](../modelos/cidades/Ironhold/IronholdCasas) | 26 x 12,8 x 18 | 1.852 | casco |  |  |
| IronholdTelheiro | [IronholdCasas](../modelos/cidades/Ironhold/IronholdCasas) | 17,2 x 11,5 x 8,5 | 354 | precisa (dá para passar) | sim |  |
| IronholdTerreoA | [IronholdCasas](../modelos/cidades/Ironhold/IronholdCasas) | 17,8 x 12 x 19,8 | 2.360 | caixa | sim |  |
| IronholdTerreoB | [IronholdCasas](../modelos/cidades/Ironhold/IronholdCasas) | 25,8 x 12,1 x 19,8 | 2.965 | caixa | sim |  |
| IronholdBanco | [IronholdUrbano](../modelos/cidades/Ironhold/IronholdUrbano) | 6,6 x 2,1 x 2,2 | 192 | casco |  |  |
| IronholdBarraca | [IronholdUrbano](../modelos/cidades/Ironhold/IronholdUrbano) | 10,8 x 11,3 x 8,6 | 1.166 | precisa (dá para passar) | sim |  |
| IronholdCadinho | [IronholdUrbano](../modelos/cidades/Ironhold/IronholdUrbano) | 15,9 x 16,7 x 15,9 | 1.300 | casco | sim | FagulhasDeForja |
| IronholdCerca | [IronholdUrbano](../modelos/cidades/Ironhold/IronholdUrbano) | 9,7 x 5,6 x 1,7 | 304 | caixa |  |  |
| IronholdEstandarte | [IronholdUrbano](../modelos/cidades/Ironhold/IronholdUrbano) | 8,2 x 22 x 3,2 | 472 | coluna fina |  |  |
| IronholdGuindaste | [IronholdUrbano](../modelos/cidades/Ironhold/IronholdUrbano) | 15,3 x 20 x 5,2 | 711 | precisa (dá para passar) |  |  |
| IronholdLingotes | [IronholdUrbano](../modelos/cidades/Ironhold/IronholdUrbano) | 6,8 x 3,1 x 4,4 | 608 | casco |  |  |
| IronholdMuralha | [IronholdUrbano](../modelos/cidades/Ironhold/IronholdUrbano) | 24,9 x 19,4 x 8 | 1.108 | caixa |  |  |
| IronholdMuralhaTorre | [IronholdUrbano](../modelos/cidades/Ironhold/IronholdUrbano) | 15,8 x 28 x 15,8 | 1.840 | casco | sim |  |
| IronholdPonte | [IronholdUrbano](../modelos/cidades/Ironhold/IronholdUrbano) | 28 x 13,9 x 12,1 | 1.820 | precisa (dá para passar) | sim |  |
| IronholdPortao | [IronholdUrbano](../modelos/cidades/Ironhold/IronholdUrbano) | 37,5 x 40,6 x 15 | 4.947 | precisa (dá para passar) | sim |  |
| IronholdPortaoGrade | [IronholdUrbano](../modelos/cidades/Ironhold/IronholdUrbano) | 10,2 x 13,6 x 1,2 | 464 | caixa |  |  |
| IronholdPoste | [IronholdUrbano](../modelos/cidades/Ironhold/IronholdUrbano) | 7,2 x 15 x 2,5 | 474 | coluna fina | sim |  |
| IronholdVagonete | [IronholdUrbano](../modelos/cidades/Ironhold/IronholdUrbano) | 12,8 x 6,5 x 5,2 | 757 | casco |  |  |
| RavenwoodAmuletos | [RavenwoodCasas](../modelos/cidades/Ravenwood/RavenwoodCasas) | 14,8 x 4,1 x 1,1 | 495 | não |  |  |
| RavenwoodAndarA | [RavenwoodCasas](../modelos/cidades/Ravenwood/RavenwoodCasas) | 21,4 x 12,1 x 21,4 | 2.690 | caixa |  |  |
| RavenwoodAndarB | [RavenwoodCasas](../modelos/cidades/Ravenwood/RavenwoodCasas) | 29,4 x 12,1 x 21,4 | 3.260 | caixa |  |  |
| RavenwoodPagode | [RavenwoodCasas](../modelos/cidades/Ravenwood/RavenwoodCasas) | 22,1 x 46,2 x 24,7 | 9.272 | casco | sim |  |
| RavenwoodPlaca | [RavenwoodCasas](../modelos/cidades/Ravenwood/RavenwoodCasas) | 0,9 x 6,6 x 5 | 380 | não |  |  |
| RavenwoodPortico | [RavenwoodCasas](../modelos/cidades/Ravenwood/RavenwoodCasas) | 16 x 16,2 x 12,9 | 1.644 | precisa (dá para passar) | sim |  |
| RavenwoodRespiro | [RavenwoodCasas](../modelos/cidades/Ravenwood/RavenwoodCasas) | 7,4 x 9,1 x 7,4 | 1.438 | casco |  | FumacaLilas |
| RavenwoodTelhadoA | [RavenwoodCasas](../modelos/cidades/Ravenwood/RavenwoodCasas) | 24,3 x 15,1 x 24,4 | 2.318 | casco |  |  |
| RavenwoodTelhadoB | [RavenwoodCasas](../modelos/cidades/Ravenwood/RavenwoodCasas) | 32,3 x 15,1 x 24,4 | 3.121 | casco |  |  |
| RavenwoodTerreoA | [RavenwoodCasas](../modelos/cidades/Ravenwood/RavenwoodCasas) | 16,6 x 12,1 x 19,9 | 2.402 | caixa | sim |  |
| RavenwoodTerreoB | [RavenwoodCasas](../modelos/cidades/Ravenwood/RavenwoodCasas) | 24,6 x 12,1 x 19,9 | 2.939 | caixa | sim |  |
| RavenwoodBanco | [RavenwoodUrbano](../modelos/cidades/Ravenwood/RavenwoodUrbano) | 7,6 x 2,4 x 2,5 | 127 | casco |  |  |
| RavenwoodBarraca | [RavenwoodUrbano](../modelos/cidades/Ravenwood/RavenwoodUrbano) | 14,1 x 14,6 x 11,3 | 2.371 | precisa (dá para passar) | sim |  |
| RavenwoodCerca | [RavenwoodUrbano](../modelos/cidades/Ravenwood/RavenwoodUrbano) | 8,9 x 5,7 x 1,1 | 462 | caixa |  |  |
| RavenwoodEstandarte | [RavenwoodUrbano](../modelos/cidades/Ravenwood/RavenwoodUrbano) | 5,6 x 21 x 2,9 | 358 | coluna fina |  |  |
| RavenwoodFonte | [RavenwoodUrbano](../modelos/cidades/Ravenwood/RavenwoodUrbano) | 17,4 x 11,8 x 17,3 | 1.848 | casco | sim | LuzDeEspirito |
| RavenwoodGuardiao | [RavenwoodUrbano](../modelos/cidades/Ravenwood/RavenwoodUrbano) | 5,1 x 10,9 x 6,7 | 1.496 | casco | sim |  |
| RavenwoodLanternaPedra | [RavenwoodUrbano](../modelos/cidades/Ravenwood/RavenwoodUrbano) | 4,2 x 10,3 x 4,8 | 273 | coluna fina | sim | LuzDeEspirito |
| RavenwoodMuralha | [RavenwoodUrbano](../modelos/cidades/Ravenwood/RavenwoodUrbano) | 24,1 x 16,1 x 7,9 | 1.762 | caixa |  |  |
| RavenwoodMuralhaTorre | [RavenwoodUrbano](../modelos/cidades/Ravenwood/RavenwoodUrbano) | 18,4 x 38 x 18,4 | 5.264 | casco | sim |  |
| RavenwoodPonte | [RavenwoodUrbano](../modelos/cidades/Ravenwood/RavenwoodUrbano) | 27,7 x 12,7 x 10,7 | 1.814 | precisa (dá para passar) | sim |  |
| RavenwoodPortao | [RavenwoodUrbano](../modelos/cidades/Ravenwood/RavenwoodUrbano) | 27,2 x 29,7 x 12,4 | 4.144 | precisa (dá para passar) | sim |  |
| RavenwoodPortaoFolha | [RavenwoodUrbano](../modelos/cidades/Ravenwood/RavenwoodUrbano) | 5,5 x 13,6 x 1,5 | 750 | caixa |  |  |
| RavenwoodPoste | [RavenwoodUrbano](../modelos/cidades/Ravenwood/RavenwoodUrbano) | 6,3 x 15,4 x 2,7 | 676 | coluna fina | sim | LuzDeEspirito |
| RavenwoodSantuario | [RavenwoodUrbano](../modelos/cidades/Ravenwood/RavenwoodUrbano) | 13,6 x 20 x 13,6 | 2.608 | precisa (dá para passar) | sim | LuzDeEspirito |
| SilverbrookAndarA | [SilverbrookCasas](../modelos/cidades/Silverbrook/SilverbrookCasas) | 17 x 10 x 17,6 | 2.250 | caixa |  |  |
| SilverbrookAndarB | [SilverbrookCasas](../modelos/cidades/Silverbrook/SilverbrookCasas) | 25 x 10 x 17,6 | 2.308 | caixa |  |  |
| SilverbrookArcada | [SilverbrookCasas](../modelos/cidades/Silverbrook/SilverbrookCasas) | 25 x 12,1 x 17 | 1.854 | precisa (dá para passar) | sim |  |
| SilverbrookChamine | [SilverbrookCasas](../modelos/cidades/Silverbrook/SilverbrookCasas) | 3,6 x 13,1 x 3,2 | 300 | casco |  | FumacaChamine |
| SilverbrookCupula | [SilverbrookCasas](../modelos/cidades/Silverbrook/SilverbrookCasas) | 8,4 x 22,2 x 8,4 | 1.920 | casco |  |  |
| SilverbrookPlaca | [SilverbrookCasas](../modelos/cidades/Silverbrook/SilverbrookCasas) | 1,1 x 5 x 4,8 | 544 | não |  |  |
| SilverbrookSacada | [SilverbrookCasas](../modelos/cidades/Silverbrook/SilverbrookCasas) | 9,2 x 5 x 4 | 916 | precisa (dá para passar) |  |  |
| SilverbrookTelhadoA | [SilverbrookCasas](../modelos/cidades/Silverbrook/SilverbrookCasas) | 18,6 x 18,4 x 20,1 | 3.112 | casco |  |  |
| SilverbrookTelhadoB | [SilverbrookCasas](../modelos/cidades/Silverbrook/SilverbrookCasas) | 24,6 x 16,1 x 20 | 3.292 | casco |  |  |
| SilverbrookTerreoA | [SilverbrookCasas](../modelos/cidades/Silverbrook/SilverbrookCasas) | 17 x 12 x 19,3 | 2.455 | caixa | sim |  |
| SilverbrookTerreoB | [SilverbrookCasas](../modelos/cidades/Silverbrook/SilverbrookCasas) | 25 x 12 x 20,2 | 3.192 | caixa |  |  |
| SilverbrookBanco | [SilverbrookUrbano](../modelos/cidades/Silverbrook/SilverbrookUrbano) | 6,2 x 3,8 x 2,8 | 464 | casco |  |  |
| SilverbrookBarco | [SilverbrookUrbano](../modelos/cidades/Silverbrook/SilverbrookUrbano) | 26,1 x 7,4 x 6,4 | 809 | casco | sim |  |
| SilverbrookBarracaA | [SilverbrookUrbano](../modelos/cidades/Silverbrook/SilverbrookUrbano) | 12,1 x 14,6 x 12,2 | 1.203 | precisa (dá para passar) | sim |  |
| SilverbrookBarracaB | [SilverbrookUrbano](../modelos/cidades/Silverbrook/SilverbrookUrbano) | 9,8 x 11 x 8,4 | 1.217 | precisa (dá para passar) |  |  |
| SilverbrookCanal | [SilverbrookUrbano](../modelos/cidades/Silverbrook/SilverbrookUrbano) | 24 x 12,7 x 9,6 | 698 | precisa (dá para passar) |  |  |
| SilverbrookCerca | [SilverbrookUrbano](../modelos/cidades/Silverbrook/SilverbrookUrbano) | 9,7 x 4,9 x 1,7 | 778 | caixa |  |  |
| SilverbrookEstandarte | [SilverbrookUrbano](../modelos/cidades/Silverbrook/SilverbrookUrbano) | 6,3 x 22,4 x 2,3 | 423 | coluna fina |  |  |
| SilverbrookFonte | [SilverbrookUrbano](../modelos/cidades/Silverbrook/SilverbrookUrbano) | 18 x 15,9 x 18 | 1.197 | casco |  | RespingoDeFonte |
| SilverbrookMuralha | [SilverbrookUrbano](../modelos/cidades/Silverbrook/SilverbrookUrbano) | 24,1 x 19,4 x 6,5 | 2.340 | caixa |  |  |
| SilverbrookMuralhaTorre | [SilverbrookUrbano](../modelos/cidades/Silverbrook/SilverbrookUrbano) | 15,9 x 42,4 x 15,9 | 3.923 | casco |  |  |
| SilverbrookPonte | [SilverbrookUrbano](../modelos/cidades/Silverbrook/SilverbrookUrbano) | 28,1 x 13,7 x 11,1 | 3.590 | precisa (dá para passar) | sim |  |
| SilverbrookPortao | [SilverbrookUrbano](../modelos/cidades/Silverbrook/SilverbrookUrbano) | 35,7 x 40,4 x 13 | 3.758 | precisa (dá para passar) | sim |  |
| SilverbrookPortaoFolha | [SilverbrookUrbano](../modelos/cidades/Silverbrook/SilverbrookUrbano) | 5 x 14,8 x 1 | 832 | caixa |  |  |
| SilverbrookPoste | [SilverbrookUrbano](../modelos/cidades/Silverbrook/SilverbrookUrbano) | 6,7 x 15,8 x 3,5 | 750 | coluna fina | sim |  |
| SilverbrookPulpito | [SilverbrookUrbano](../modelos/cidades/Silverbrook/SilverbrookUrbano) | 14,5 x 13,8 x 8,6 | 817 | precisa (dá para passar) |  |  |
| StonehavenAndarA | [StonehavenCasas](../modelos/cidades/Stonehaven/StonehavenCasas) | 18,2 x 10,2 x 18,3 | 1.520 | caixa |  |  |
| StonehavenAndarB | [StonehavenCasas](../modelos/cidades/Stonehaven/StonehavenCasas) | 26,2 x 10,2 x 18,3 | 1.996 | caixa |  |  |
| StonehavenChamine | [StonehavenCasas](../modelos/cidades/Stonehaven/StonehavenCasas) | 5,4 x 16,8 x 5,4 | 940 | casco |  | FumacaChamine |
| StonehavenEscudos | [StonehavenCasas](../modelos/cidades/Stonehaven/StonehavenCasas) | 6,9 x 4,1 x 1,2 | 402 | não |  |  |
| StonehavenPlaca | [StonehavenCasas](../modelos/cidades/Stonehaven/StonehavenCasas) | 2,2 x 6,9 x 6,8 | 572 | não |  |  |
| StonehavenPortico | [StonehavenCasas](../modelos/cidades/Stonehaven/StonehavenCasas) | 16,6 x 22,5 x 15 | 2.301 | precisa (dá para passar) | sim |  |
| StonehavenTelhadoA | [StonehavenCasas](../modelos/cidades/Stonehaven/StonehavenCasas) | 27 x 25,7 x 22,3 | 3.063 | casco |  |  |
| StonehavenTelhadoB | [StonehavenCasas](../modelos/cidades/Stonehaven/StonehavenCasas) | 35 x 25,7 x 22,3 | 3.664 | casco |  |  |
| StonehavenTerreoA | [StonehavenCasas](../modelos/cidades/Stonehaven/StonehavenCasas) | 18,9 x 12,2 x 21,5 | 1.890 | caixa | sim |  |
| StonehavenTerreoB | [StonehavenCasas](../modelos/cidades/Stonehaven/StonehavenCasas) | 26,6 x 12,2 x 21,4 | 2.238 | caixa | sim |  |
| StonehavenTorre | [StonehavenCasas](../modelos/cidades/Stonehaven/StonehavenCasas) | 18,8 x 48,4 x 16,3 | 3.876 | casco | sim |  |
| StonehavenAlvo | [StonehavenUrbano](../modelos/cidades/Stonehaven/StonehavenUrbano) | 5,9 x 10,1 x 6,4 | 382 | casco |  |  |
| StonehavenBanco | [StonehavenUrbano](../modelos/cidades/Stonehaven/StonehavenUrbano) | 7,6 x 2,2 x 2,8 | 180 | casco |  |  |
| StonehavenBarraca | [StonehavenUrbano](../modelos/cidades/Stonehaven/StonehavenUrbano) | 11,2 x 11,8 x 9,1 | 1.098 | precisa (dá para passar) |  |  |
| StonehavenBoneco | [StonehavenUrbano](../modelos/cidades/Stonehaven/StonehavenUrbano) | 7,3 x 11 x 3,8 | 620 | casco |  |  |
| StonehavenCerca | [StonehavenUrbano](../modelos/cidades/Stonehaven/StonehavenUrbano) | 9,4 x 5,4 x 1,4 | 577 | caixa |  |  |
| StonehavenCirculo | [StonehavenUrbano](../modelos/cidades/Stonehaven/StonehavenUrbano) | 24,5 x 5,8 x 23,9 | 1.746 | precisa (dá para passar) |  |  |
| StonehavenEstandarte | [StonehavenUrbano](../modelos/cidades/Stonehaven/StonehavenUrbano) | 8,5 x 19,1 x 3,4 | 852 | coluna fina |  |  |
| StonehavenFogueira | [StonehavenUrbano](../modelos/cidades/Stonehaven/StonehavenUrbano) | 16,3 x 2,6 x 14,1 | 1.139 | casco | sim | FogoVivo |
| StonehavenMarco | [StonehavenUrbano](../modelos/cidades/Stonehaven/StonehavenUrbano) | 17,5 x 18,3 x 17,5 | 2.239 | casco | sim |  |
| StonehavenMuralha | [StonehavenUrbano](../modelos/cidades/Stonehaven/StonehavenUrbano) | 24,1 x 19,6 x 6,8 | 1.793 | caixa |  |  |
| StonehavenMuralhaTorre | [StonehavenUrbano](../modelos/cidades/Stonehaven/StonehavenUrbano) | 17,3 x 43,7 x 17,2 | 4.256 | casco | sim |  |
| StonehavenPonte | [StonehavenUrbano](../modelos/cidades/Stonehaven/StonehavenUrbano) | 28,4 x 11,2 x 11,2 | 2.961 | precisa (dá para passar) |  |  |
| StonehavenPortao | [StonehavenUrbano](../modelos/cidades/Stonehaven/StonehavenUrbano) | 27,6 x 37,8 x 23,5 | 5.386 | precisa (dá para passar) | sim |  |
| StonehavenPortaoFolha | [StonehavenUrbano](../modelos/cidades/Stonehaven/StonehavenUrbano) | 5,2 x 16,6 x 2,2 | 320 | caixa |  |  |
| StonehavenPoste | [StonehavenUrbano](../modelos/cidades/Stonehaven/StonehavenUrbano) | 4,4 x 14,6 x 2,7 | 732 | coluna fina | sim |  |
| ValdoraAndarA | [ValdoraCasas](../modelos/cidades/Valdora/ValdoraCasas) | 18,8 x 10,7 x 19,5 | 1.518 | caixa |  |  |
| ValdoraAndarB | [ValdoraCasas](../modelos/cidades/Valdora/ValdoraCasas) | 26,8 x 11 x 19,5 | 2.142 | caixa |  |  |
| ValdoraChamine | [ValdoraCasas](../modelos/cidades/Valdora/ValdoraCasas) | 3,9 x 13,2 x 3,6 | 1.580 | casco |  | FumacaChamine |
| ValdoraPlaca | [ValdoraCasas](../modelos/cidades/Valdora/ValdoraCasas) | 1,3 x 4,2 x 4,3 | 305 | não |  |  |
| ValdoraSacada | [ValdoraCasas](../modelos/cidades/Valdora/ValdoraCasas) | 8,6 x 7 x 4,9 | 628 | precisa (dá para passar) |  |  |
| ValdoraTelhadoA | [ValdoraCasas](../modelos/cidades/Valdora/ValdoraCasas) | 20,8 x 16,8 x 21,8 | 1.397 | casco |  |  |
| ValdoraTelhadoB | [ValdoraCasas](../modelos/cidades/Valdora/ValdoraCasas) | 28,8 x 17,2 x 21,8 | 2.528 | casco |  |  |
| ValdoraTerreoA | [ValdoraCasas](../modelos/cidades/Valdora/ValdoraCasas) | 17,5 x 12,1 x 20,1 | 2.601 | caixa | sim |  |
| ValdoraTerreoB | [ValdoraCasas](../modelos/cidades/Valdora/ValdoraCasas) | 25,5 x 12,1 x 20 | 3.015 | caixa | sim |  |
| ValdoraTerreoLoja | [ValdoraCasas](../modelos/cidades/Valdora/ValdoraCasas) | 25,5 x 12,1 x 20,7 | 2.856 | caixa | sim |  |
| ValdoraTorre | [ValdoraCasas](../modelos/cidades/Valdora/ValdoraCasas) | 17,6 x 56,9 x 17,6 | 4.702 | casco | sim |  |
| ValdoraVaranda | [ValdoraCasas](../modelos/cidades/Valdora/ValdoraCasas) | 17,9 x 12,1 x 7,8 | 1.006 | precisa (dá para passar) | sim |  |
| ValdoraBanco | [ValdoraUrbano](../modelos/cidades/Valdora/ValdoraUrbano) | 6,2 x 3,9 x 2,5 | 388 | casco |  |  |
| ValdoraBarraca | [ValdoraUrbano](../modelos/cidades/Valdora/ValdoraUrbano) | 11,8 x 11 x 8,6 | 1.810 | precisa (dá para passar) | sim |  |
| ValdoraCerca | [ValdoraUrbano](../modelos/cidades/Valdora/ValdoraUrbano) | 8,8 x 4,8 x 0,8 | 208 | caixa |  |  |
| ValdoraEstandarte | [ValdoraUrbano](../modelos/cidades/Valdora/ValdoraUrbano) | 6,6 x 20,8 x 3,2 | 414 | coluna fina |  |  |
| ValdoraFonte | [ValdoraUrbano](../modelos/cidades/Valdora/ValdoraUrbano) | 15,5 x 16,5 x 15,5 | 1.521 | casco |  | RespingoDeFonte |
| ValdoraMuralha | [ValdoraUrbano](../modelos/cidades/Valdora/ValdoraUrbano) | 24 x 18,5 x 8,5 | 1.204 | caixa |  |  |
| ValdoraMuralhaTorre | [ValdoraUrbano](../modelos/cidades/Valdora/ValdoraUrbano) | 16,9 x 40,5 x 16,8 | 1.939 | casco |  |  |
| ValdoraPonte | [ValdoraUrbano](../modelos/cidades/Valdora/ValdoraUrbano) | 28 x 12,6 x 10,8 | 1.917 | precisa (dá para passar) | sim |  |
| ValdoraPortao | [ValdoraUrbano](../modelos/cidades/Valdora/ValdoraUrbano) | 37,7 x 37,9 x 14,5 | 4.000 | precisa (dá para passar) | sim |  |
| ValdoraPortaoFolha | [ValdoraUrbano](../modelos/cidades/Valdora/ValdoraUrbano) | 5,1 x 14 x 1,5 | 230 | caixa |  |  |
| ValdoraPoste | [ValdoraUrbano](../modelos/cidades/Valdora/ValdoraUrbano) | 6,6 x 15 x 2,5 | 396 | coluna fina | sim |  |

## Refazer ou criar variações

`modelos/urbe.py` é o kit de arquitetura, `modelos/<cidade>_casas.py` e `<cidade>_urbano.py` desenham as peças, `modelos/montagens.py` diz quais peças formam cada construção. Com o Blender e a skill instalados:

```
modelos/gerar.sh --final valdora_casas valdora_urbano
python modelos/organizar_cidades.py --mover
python modelos/pranchas_cidades.py
python modelos/guia_cidades.py
lune run modelos/testar-montar-cidades.luau
```
