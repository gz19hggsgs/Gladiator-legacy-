# Biblioteca de natureza

108 peças em 21 famílias, feitas no Blender com a skill roblox-modelagem-detalhada do luisgroblox. Os efeitos seguem a skill roblox-vfx-personalizado. Nada aqui foi colocado no mapa.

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

93.785 triângulos somando as 108 peças; de 150 a 2.524 por peça. Medidas em studs, já no tamanho do jogo: largura x altura x profundidade.

### Árvores

![Árvores](capturas/biblioteca/01-arvores.jpg)

| Peça | Família | No jogo (studs) | Triângulos | Colisão | Brilha |
|---|---|---|---|---|---|
| SecaA | [ArvoresSecas](../modelos/biblioteca/01-arvores/ArvoresSecas) | 12,9 x 24,9 x 11,7 | 993 | só o tronco |  |
| SecaB | [ArvoresSecas](../modelos/biblioteca/01-arvores/ArvoresSecas) | 16,9 x 24,9 x 11,8 | 1.472 | só o tronco |  |
| SecaC | [ArvoresSecas](../modelos/biblioteca/01-arvores/ArvoresSecas) | 24,4 x 24,1 x 12,9 | 1.065 | só o tronco |  |
| BetulaA | [Betulas](../modelos/biblioteca/01-arvores/Betulas) | 16,6 x 42,7 x 10,4 | 1.909 | só o tronco |  |
| BetulaB | [Betulas](../modelos/biblioteca/01-arvores/Betulas) | 26,2 x 38,2 x 10,6 | 2.224 | só o tronco |  |
| BetulaC | [Betulas](../modelos/biblioteca/01-arvores/Betulas) | 20,3 x 31,7 x 10,5 | 1.714 | só o tronco |  |
| BordoA | [Bordos](../modelos/biblioteca/01-arvores/Bordos) | 28,8 x 23,5 x 13,1 | 2.017 | só o tronco |  |
| BordoB | [Bordos](../modelos/biblioteca/01-arvores/Bordos) | 19,3 x 30,4 x 11,2 | 1.436 | só o tronco |  |
| BordoC | [Bordos](../modelos/biblioteca/01-arvores/Bordos) | 18,9 x 16,4 x 10,6 | 1.028 | só o tronco |  |
| CarvalhoA | [Carvalhos](../modelos/biblioteca/01-arvores/Carvalhos) | 34,7 x 27,5 x 25,1 | 2.191 | só o tronco |  |
| CarvalhoB | [Carvalhos](../modelos/biblioteca/01-arvores/Carvalhos) | 25,1 x 34 x 18,9 | 2.079 | só o tronco |  |
| CarvalhoC | [Carvalhos](../modelos/biblioteca/01-arvores/Carvalhos) | 17,4 x 19,8 x 11,7 | 964 | só o tronco |  |
| CarvalhoD | [Carvalhos](../modelos/biblioteca/01-arvores/Carvalhos) | 30,8 x 26,6 x 15,6 | 1.719 | só o tronco |  |
| LunariaA | [Lunarias](../modelos/biblioteca/01-arvores/Lunarias) | 26 x 28,4 x 17,4 | 2.487 | só o tronco | sim |
| LunariaB | [Lunarias](../modelos/biblioteca/01-arvores/Lunarias) | 15,4 x 23 x 11,2 | 1.064 | só o tronco | sim |
| LunariaC | [Lunarias](../modelos/biblioteca/01-arvores/Lunarias) | 12,2 x 13 x 8,8 | 947 | só o tronco | sim |
| PinheiroA | [Pinheiros](../modelos/biblioteca/01-arvores/Pinheiros) | 15,4 x 51,3 x 15,1 | 1.402 | só o tronco |  |
| PinheiroB | [Pinheiros](../modelos/biblioteca/01-arvores/Pinheiros) | 21,1 x 37,3 x 22,4 | 1.235 | só o tronco |  |
| PinheiroC | [Pinheiros](../modelos/biblioteca/01-arvores/Pinheiros) | 19,4 x 38,3 x 12,2 | 998 | só o tronco |  |
| PinheiroD | [Pinheiros](../modelos/biblioteca/01-arvores/Pinheiros) | 9,2 x 18,5 x 10,3 | 742 | só o tronco |  |
| SalgueiroA | [Salgueiros](../modelos/biblioteca/01-arvores/Salgueiros) | 29,1 x 28,5 x 22,6 | 2.524 | só o tronco |  |
| SalgueiroB | [Salgueiros](../modelos/biblioteca/01-arvores/Salgueiros) | 32,3 x 23,4 x 17,2 | 2.299 | só o tronco |  |
| SalgueiroC | [Salgueiros](../modelos/biblioteca/01-arvores/Salgueiros) | 12,4 x 19,2 x 12,6 | 1.067 | só o tronco |  |

### Arbustos, gramíneas, flores e samambaias

![Arbustos, gramíneas, flores e samambaias](capturas/biblioteca/02-arbustos-e-flores.jpg)

| Peça | Família | No jogo (studs) | Triângulos | Colisão | Brilha |
|---|---|---|---|---|---|
| ArbustoA | [Arbustos](../modelos/biblioteca/02-arbustos-e-flores/Arbustos) | 7,3 x 5 x 5,7 | 686 | não |  |
| ArbustoB | [Arbustos](../modelos/biblioteca/02-arbustos-e-flores/Arbustos) | 5,7 x 5,4 x 5,2 | 886 | não |  |
| ArbustoC | [Arbustos](../modelos/biblioteca/02-arbustos-e-flores/Arbustos) | 6 x 4,7 x 5 | 1.074 | não |  |
| ArbustoD | [Arbustos](../modelos/biblioteca/02-arbustos-e-flores/Arbustos) | 6,8 x 1,9 x 7,2 | 156 | não |  |
| ArbustoE | [Arbustos](../modelos/biblioteca/02-arbustos-e-flores/Arbustos) | 12,9 x 5,1 x 4,9 | 946 | não |  |
| FlorA | [Flores](../modelos/biblioteca/02-arbustos-e-flores/Flores) | 3,3 x 5,3 x 3,2 | 287 | não |  |
| FlorB | [Flores](../modelos/biblioteca/02-arbustos-e-flores/Flores) | 2,8 x 5,7 x 3 | 498 | não |  |
| FlorC | [Flores](../modelos/biblioteca/02-arbustos-e-flores/Flores) | 3,9 x 3,2 x 3,5 | 474 | não |  |
| FlorD | [Flores](../modelos/biblioteca/02-arbustos-e-flores/Flores) | 3,7 x 5 x 3,9 | 192 | não |  |
| FlorE | [Flores](../modelos/biblioteca/02-arbustos-e-flores/Flores) | 5 x 4,4 x 4,9 | 156 | não |  |
| FlorF | [Flores](../modelos/biblioteca/02-arbustos-e-flores/Flores) | 3,9 x 1,2 x 4,3 | 391 | não |  |
| RelvaA | [Relvas](../modelos/biblioteca/02-arbustos-e-flores/Relvas) | 2,7 x 1,8 x 2,4 | 150 | não |  |
| RelvaB | [Relvas](../modelos/biblioteca/02-arbustos-e-flores/Relvas) | 4,1 x 3,4 x 4,9 | 272 | não |  |
| RelvaC | [Relvas](../modelos/biblioteca/02-arbustos-e-flores/Relvas) | 3,3 x 6,7 x 2,6 | 325 | não |  |
| RelvaD | [Relvas](../modelos/biblioteca/02-arbustos-e-flores/Relvas) | 4 x 6,5 x 3,5 | 376 | não |  |
| RelvaE | [Relvas](../modelos/biblioteca/02-arbustos-e-flores/Relvas) | 8,7 x 2,5 x 2,4 | 300 | não |  |
| TrevoA | [Relvas](../modelos/biblioteca/02-arbustos-e-flores/Relvas) | 3,9 x 1,1 x 3,5 | 280 | não |  |
| FetoArvore | [Samambaias](../modelos/biblioteca/02-arbustos-e-flores/Samambaias) | 11,7 x 12,2 x 13 | 1.306 | só o tronco |  |
| LinguaDeVeado | [Samambaias](../modelos/biblioteca/02-arbustos-e-flores/Samambaias) | 5,5 x 3,3 x 4,6 | 242 | não |  |
| SamambaiaA | [Samambaias](../modelos/biblioteca/02-arbustos-e-flores/Samambaias) | 8,2 x 4,3 x 8 | 690 | não |  |
| SamambaiaB | [Samambaias](../modelos/biblioteca/02-arbustos-e-flores/Samambaias) | 7,3 x 2,9 x 7 | 742 | não |  |
| SamambaiaPendente | [Samambaias](../modelos/biblioteca/02-arbustos-e-flores/Samambaias) | 4,5 x 5,4 x 2,6 | 561 | não |  |

### Cogumelos e plantas de fantasia

![Cogumelos e plantas de fantasia](capturas/biblioteca/03-cogumelos-e-fantasia.jpg)

| Peça | Família | No jogo (studs) | Triângulos | Colisão | Brilha |
|---|---|---|---|---|---|
| CogumeloA | [Cogumelos](../modelos/biblioteca/03-cogumelos-e-fantasia/Cogumelos) | 4,9 x 5,3 x 4,3 | 607 | não |  |
| CogumeloB | [Cogumelos](../modelos/biblioteca/03-cogumelos-e-fantasia/Cogumelos) | 5,7 x 3,5 x 3,7 | 372 | não |  |
| CogumeloBola | [Cogumelos](../modelos/biblioteca/03-cogumelos-e-fantasia/Cogumelos) | 4,5 x 2,4 x 3,3 | 490 | não |  |
| CogumeloC | [Cogumelos](../modelos/biblioteca/03-cogumelos-e-fantasia/Cogumelos) | 3,9 x 3,6 x 3,9 | 868 | não |  |
| CogumeloD | [Cogumelos](../modelos/biblioteca/03-cogumelos-e-fantasia/Cogumelos) | 3,9 x 7,3 x 3,3 | 580 | não |  |
| CogumeloGigante | [Cogumelos](../modelos/biblioteca/03-cogumelos-e-fantasia/Cogumelos) | 10,4 x 11,9 x 10,3 | 1.012 | sim |  |
| CogumeloParede | [Cogumelos](../modelos/biblioteca/03-cogumelos-e-fantasia/Cogumelos) | 5,6 x 3,6 x 1,9 | 528 | não |  |
| PlantaEspiral | [PlantasFantasia](../modelos/biblioteca/03-cogumelos-e-fantasia/PlantasFantasia) | 5,2 x 7,8 x 4,1 | 919 | não |  |
| PlantaGuardaSol | [PlantasFantasia](../modelos/biblioteca/03-cogumelos-e-fantasia/PlantasFantasia) | 5,4 x 9,1 x 5,5 | 232 | não |  |
| PlantaHarpa | [PlantasFantasia](../modelos/biblioteca/03-cogumelos-e-fantasia/PlantasFantasia) | 7,1 x 8,9 x 4,8 | 529 | não |  |
| PlantaJarra | [PlantasFantasia](../modelos/biblioteca/03-cogumelos-e-fantasia/PlantasFantasia) | 6,6 x 5,6 x 6,5 | 942 | não |  |
| PlantaLeque | [PlantasFantasia](../modelos/biblioteca/03-cogumelos-e-fantasia/PlantasFantasia) | 10,5 x 6,6 x 3,5 | 350 | não |  |

### Plantas luminosas

![Plantas luminosas](capturas/biblioteca/04-luminosas.jpg)

| Peça | Família | No jogo (studs) | Triângulos | Colisão | Brilha |
|---|---|---|---|---|---|
| CogumeloLume | [PlantasLuminosas](../modelos/biblioteca/04-luminosas/PlantasLuminosas) | 4,7 x 4,6 x 3,6 | 1.077 | não | sim |
| CoralEstrela | [PlantasLuminosas](../modelos/biblioteca/04-luminosas/PlantasLuminosas) | 4 x 3,7 x 2,3 | 802 | não | sim |
| CordaoLume | [PlantasLuminosas](../modelos/biblioteca/04-luminosas/PlantasLuminosas) | 2 x 5,1 x 1,3 | 439 | não | sim |
| FlorLua | [PlantasLuminosas](../modelos/biblioteca/04-luminosas/PlantasLuminosas) | 6,5 x 2,5 x 5,9 | 236 | não | sim |
| LanternaDeBrejo | [PlantasLuminosas](../modelos/biblioteca/04-luminosas/PlantasLuminosas) | 3,6 x 4,2 x 2,9 | 306 | não | sim |
| SinoLumeB | [PlantasLuminosas](../modelos/biblioteca/04-luminosas/PlantasLuminosas) | 4,8 x 4,3 x 4,1 | 339 | não | sim |
| TapeteDeEstrelas | [PlantasLuminosas](../modelos/biblioteca/04-luminosas/PlantasLuminosas) | 6,3 x 1,2 x 6 | 366 | não | sim |

### Rochas e formações

![Rochas e formações](capturas/biblioteca/05-rochas.jpg)

| Peça | Família | No jogo (studs) | Triângulos | Colisão | Brilha |
|---|---|---|---|---|---|
| ArcoNatural | [Penhascos](../modelos/biblioteca/05-rochas/Penhascos) | 44 x 31,5 x 13,7 | 1.434 | sim |  |
| PenhascoA | [Penhascos](../modelos/biblioteca/05-rochas/Penhascos) | 38,4 x 37,3 x 18,5 | 1.669 | sim |  |
| PenhascoB | [Penhascos](../modelos/biblioteca/05-rochas/Penhascos) | 21 x 40,8 x 16,9 | 1.117 | sim |  |
| PenhascoD | [Penhascos](../modelos/biblioteca/05-rochas/Penhascos) | 32,4 x 23,3 x 15,8 | 1.038 | sim |  |
| RochaA | [Rochas](../modelos/biblioteca/05-rochas/Rochas) | 16,4 x 10,8 x 9,4 | 460 | sim |  |
| RochaB | [Rochas](../modelos/biblioteca/05-rochas/Rochas) | 12 x 16,6 x 6,7 | 400 | sim |  |
| RochaC | [Rochas](../modelos/biblioteca/05-rochas/Rochas) | 9,8 x 12,8 x 7,6 | 470 | sim |  |
| RochaD | [Rochas](../modelos/biblioteca/05-rochas/Rochas) | 15,2 x 10,6 x 9,4 | 477 | sim |  |
| RochaE | [Rochas](../modelos/biblioteca/05-rochas/Rochas) | 12,2 x 4,7 x 9,3 | 476 | sim |  |
| RochaF | [Rochas](../modelos/biblioteca/05-rochas/Rochas) | 8,3 x 1,5 x 9,2 | 284 | sim |  |

### Troncos, galhos e raízes

![Troncos, galhos e raízes](capturas/biblioteca/06-troncos-e-raizes.jpg)

| Peça | Família | No jogo (studs) | Triângulos | Colisão | Brilha |
|---|---|---|---|---|---|
| RaizArco | [RaizesExpostas](../modelos/biblioteca/06-troncos-e-raizes/RaizesExpostas) | 27,2 x 17,3 x 8 | 1.383 | sim |  |
| RaizBarranco | [RaizesExpostas](../modelos/biblioteca/06-troncos-e-raizes/RaizesExpostas) | 16,1 x 11,3 x 10 | 1.597 | sim |  |
| RaizGarra | [RaizesExpostas](../modelos/biblioteca/06-troncos-e-raizes/RaizesExpostas) | 15,2 x 14,8 x 12,2 | 1.383 | sim |  |
| RaizJoelho | [RaizesExpostas](../modelos/biblioteca/06-troncos-e-raizes/RaizesExpostas) | 10,1 x 7,5 x 5,6 | 606 | sim |  |
| RaizRasteira | [RaizesExpostas](../modelos/biblioteca/06-troncos-e-raizes/RaizesExpostas) | 19,1 x 3,3 x 9,2 | 874 | sim |  |
| GalhosA | [Troncos](../modelos/biblioteca/06-troncos-e-raizes/Troncos) | 11 x 1,8 x 7 | 266 | não |  |
| GalhosB | [Troncos](../modelos/biblioteca/06-troncos-e-raizes/Troncos) | 12,2 x 3,6 x 7,2 | 333 | não |  |
| TocoA | [Troncos](../modelos/biblioteca/06-troncos-e-raizes/Troncos) | 9 x 10,2 x 13,4 | 508 | sim |  |
| TocoB | [Troncos](../modelos/biblioteca/06-troncos-e-raizes/Troncos) | 12,6 x 8,4 x 10,5 | 563 | sim |  |
| TroncoA | [Troncos](../modelos/biblioteca/06-troncos-e-raizes/Troncos) | 22,1 x 9,1 x 9,7 | 991 | sim |  |
| TroncoB | [Troncos](../modelos/biblioteca/06-troncos-e-raizes/Troncos) | 20,2 x 5 x 6,7 | 619 | sim |  |
| TroncoC | [Troncos](../modelos/biblioteca/06-troncos-e-raizes/Troncos) | 24,3 x 9,2 x 4,3 | 608 | sim |  |

### Água e margem

![Água e margem](capturas/biblioteca/07-agua-e-margem.jpg)

| Peça | Família | No jogo (studs) | Triângulos | Colisão | Brilha |
|---|---|---|---|---|---|
| AlgaFita | [PlantasAquaticas](../modelos/biblioteca/07-agua-e-margem/PlantasAquaticas) | 3,1 x 9,2 x 2,2 | 344 | não |  |
| AlgaPluma | [PlantasAquaticas](../modelos/biblioteca/07-agua-e-margem/PlantasAquaticas) | 3,8 x 5,4 x 3 | 489 | não |  |
| IrisDeMargem | [PlantasAquaticas](../modelos/biblioteca/07-agua-e-margem/PlantasAquaticas) | 8 x 7,3 x 2,2 | 296 | não |  |
| Junco | [PlantasAquaticas](../modelos/biblioteca/07-agua-e-margem/PlantasAquaticas) | 3,4 x 5,9 x 3,6 | 256 | não |  |
| Ninfeia | [PlantasAquaticas](../modelos/biblioteca/07-agua-e-margem/PlantasAquaticas) | 6,4 x 0,9 x 6,1 | 288 | não |  |
| PedrasDeMargem | [PlantasAquaticas](../modelos/biblioteca/07-agua-e-margem/PlantasAquaticas) | 12,6 x 2,9 x 7,4 | 654 | sim |  |
| Taboa | [PlantasAquaticas](../modelos/biblioteca/07-agua-e-margem/PlantasAquaticas) | 5,2 x 10,7 x 4,8 | 563 | não |  |
| VitoriaRegia | [PlantasAquaticas](../modelos/biblioteca/07-agua-e-margem/PlantasAquaticas) | 11,2 x 1 x 9,4 | 478 | não |  |

### Cavernas

![Cavernas](capturas/biblioteca/08-cavernas.jpg)

| Peça | Família | No jogo (studs) | Triângulos | Colisão | Brilha |
|---|---|---|---|---|---|
| ColunaDeCaverna | [Cavernas](../modelos/biblioteca/08-cavernas/Cavernas) | 10,1 x 25,7 x 9,7 | 904 | sim |  |
| CortinaDePedra | [Cavernas](../modelos/biblioteca/08-cavernas/Cavernas) | 15 x 9,8 x 5,4 | 1.378 | sim |  |
| CristalCiano | [Cavernas](../modelos/biblioteca/08-cavernas/Cavernas) | 9,4 x 11 x 7,3 | 931 | sim | sim |
| CristalLilas | [Cavernas](../modelos/biblioteca/08-cavernas/Cavernas) | 9,2 x 6,9 x 8,5 | 577 | sim | sim |
| EstalactiteA | [Cavernas](../modelos/biblioteca/08-cavernas/Cavernas) | 10,9 x 12,5 x 8,1 | 1.027 | sim |  |
| EstalactiteB | [Cavernas](../modelos/biblioteca/08-cavernas/Cavernas) | 8,4 x 17,9 x 7,5 | 634 | sim |  |
| EstalagmiteA | [Cavernas](../modelos/biblioteca/08-cavernas/Cavernas) | 9,9 x 10,1 x 7,3 | 842 | sim |  |
| EstalagmiteB | [Cavernas](../modelos/biblioteca/08-cavernas/Cavernas) | 7,1 x 11,2 x 7,4 | 648 | sim |  |
| RaizPendente | [Cavernas](../modelos/biblioteca/08-cavernas/Cavernas) | 7,1 x 12,4 x 5,2 | 875 | não |  |

### Cachoeiras

![Cachoeiras](capturas/biblioteca/09-cachoeiras.jpg)

| Peça | Família | No jogo (studs) | Triângulos | Colisão | Brilha |
|---|---|---|---|---|---|
| AnelDeRespingo | [PedrasDeCachoeira](../modelos/biblioteca/09-cachoeiras/PedrasDeCachoeira) | 26,4 x 4,6 x 20,1 | 1.512 | sim |  |
| EscadariaDagua | [PedrasDeCachoeira](../modelos/biblioteca/09-cachoeiras/PedrasDeCachoeira) | 25,2 x 17,1 x 22,8 | 1.783 | sim |  |
| LabioDeQueda | [PedrasDeCachoeira](../modelos/biblioteca/09-cachoeiras/PedrasDeCachoeira) | 33 x 23,7 x 17,8 | 1.707 | sim |  |
| ParedeMolhada | [PedrasDeCachoeira](../modelos/biblioteca/09-cachoeiras/PedrasDeCachoeira) | 22,6 x 27,2 x 11,7 | 1.598 | sim |  |
| PedraDaQueda | [PedrasDeCachoeira](../modelos/biblioteca/09-cachoeiras/PedrasDeCachoeira) | 12,2 x 16,6 x 10 | 885 | sim |  |

## Refazer ou criar variações

`modelos/<familia>.py` desenha a família, `modelos/kit.py` tem as peças comuns. Com o Blender e a skill instalados:

```
modelos/gerar.sh --final carvalho rocha
python modelos/organizar.py --mover
python modelos/pranchas.py
python modelos/guia_biblioteca.py
```
