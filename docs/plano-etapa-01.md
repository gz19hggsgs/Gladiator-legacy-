# Gladiator Legacy: Etapa 01, mundo aberto natural

## Context
Construir só o ambiente natural (relevo, água, vegetação, materiais, luz) que vai receber arena, seis cidades e dez masmorras nas próximas etapas. Nada de construções, criaturas, interface ou sistemas. Execução direta, sem agentes.

**Situação verificada**
- Rustudio: experiência `10794776773`, place `77708721874136`, chamado "Aether online". Contém só um terreno plano de 2048 x 2048, que será substituído. O nome do place não muda.
- Repositório privado `gz19hggsgs/Gladiator-legacy-`: acesso com gravação liberado.
- O aparelho marca 17 fps com o terreno liso. Este é o maior risco da etapa.
- O import de GLB amplia 3,57x (metros para studs): exportar com escala 0,28.

**Decisões do usuário**: mapa 4096 x 4096; modelos e texturas num segundo repositório, público.

## Direção artística
Um bioma: **terras altas encantadas**. Rocha cinza-lavanda, relva verde-oliva azulada, copas em verde-sálvia com toques de cobre, água verde-azulada, brilho ciano discreto só em plantas de sombra e cavernas. Marca do lugar: **árvores anciãs de raízes enormes que abraçam rochas**. Cinco variações do mesmo bioma, com transição gradual:

| Região | Onde | Caráter |
|---|---|---|
| Campos Altos | centro e sul | planície ondulada, flores, árvores isoladas |
| Floresta Anciã | oeste | densa, escura, musgo, cogumelos, raízes |
| Bosque de Prata | sudeste | árvores claras e finas, samambaias |
| Serra da Coroa | norte e borda | picos, penhascos, pinheiros, nascentes |
| Vale das Brumas | sudoeste | lago, margens úmidas, salgueiros, névoa |

## Geografia (X = leste, Z = sul; centro 0,0)
- Relevo de cerca de -60 a +620 studs. Borda em serra contínua, que fecha o mapa sem parede invisível. Silhuetas de montanhas distantes além da borda.
- **Rio principal**: nasce no norte (-250,-1700), cai em cachoeiras, passa a oeste da área da arena (-520,100), entra no lago principal (-450,1250) e sai por um desfiladeiro em (-700,1950).
- **Afluentes**: um do leste, passando ao norte da arena; um do sudeste até o lago; um do oeste. Mais riachos, um lago de montanha e duas lagoas.
- **Cachoeiras**: 1 grande (cerca de 120 studs), 3 médias, 4 pequenas. Corredeiras entre os trechos planos, porque a água de terreno do Roblox não fica inclinada.
- **Cavernas**: 5, só ambientais; uma atrás de uma cachoeira.

**Áreas reservadas** (planas ou preparadas, só com relva baixa; marcadas em `ServerStorage.Reservas`, invisíveis no mapa)

| Área | Centro (X, Z) | Raio |
|---|---|---|
| Arena | 0, 0 | 280 |
| Valdora | 350, 1150 | 210 |
| Silverbrook | -900, 900 | 210 |
| Ironhold | 450, -1200 | 200 |
| Stonehaven | 1250, -350 | 200 |
| Eldoria | -1150, -650 | 200 |
| Ravenwood | 1150, 650 | 200 |
| 10 masmorras | pés de serra, todas a mais de 1.700 da arena | 70 |

Ajusto posições ao relevo final sem reduzir raios nem aproximar masmorras da arena.

## Execução

**0. Prova técnica (antes de tudo)**
- Clonar o repositório; instalar Blender (`bpy` do PyPI) e Lune neste container.
- No Rustudio: testar download por link, gravação de um bloco de terreno, material personalizado no terreno e uma árvore de teste de ponta a ponta.
- Se o download funcionar, peço a criação do repositório público `gladiator-legacy-assets`. Se falhar, passo para pacotes importados por você, e aviso.

**1. Gerador de relevo e água** (`mundo/gerador/`)
- Módulos Luau: `Config`, `Relevo` (ruído + erosão), `Rios` (leito sempre decrescente), `Materiais`, `Cavernas`, `Distribuicao`, `Validar`. Semente fixa: mesmo código, mesmo mapa.
- O mesmo código roda aqui no Lune e gera prévias em imagem. Assim acerto o desenho do mapa sem usar seu aparelho e gastando pouco.
- No Rustudio, escrita do centro para fora em blocos retomáveis, medindo fps e memória. Salvo a cada quadrante.

**→ PAUSA: capturas do relevo e da água, mais 3 modelos-modelo (árvore anciã, rocha, planta luminosa) para você aprovar antes da vegetação.**

**2. Kit de natureza** (skill de modelagem, `modelos/`)
- Cerca de 45 modelos em poucas famílias com variações reais de forma: 5 espécies de árvore (13 modelos), raízes, troncos, arbustos, samambaias, relva alta, flores, cogumelos, plantas aquáticas e luminosas, rochas, penhascos, um arco natural e formações de caverna.
- Orçamento de triângulos: árvore repetida até 2.500; anciã até 8.000; rocha até 800; planta pequena até 300. Texturas de 512, compartilhadas por família sempre que possível.
- Cada modelo passa pelo conferidor da skill, com revisão visual em folha.

**3. Materiais**: relva, terra, lama, rocha, penhasco, musgo, areia e folhas secas como texturas próprias sem emenda, 512 px, foscas, com transição por inclinação, altura e umidade. Relva curta nativa do terreno.

**4. Distribuição**: espaçamento natural por região, inclinação e distância da água; cada objeto assentado por raio no chão, levemente enterrado, com giro e escala variados. Meta: cerca de 3.000 árvores, 1.200 rochas e 6.000 plantas, reduzida se o desempenho pedir.

**5. Água e atmosfera** (skill de efeitos): quedas com `Beam` de textura animada, espuma e névoa com poucas partículas, sem scripts. Sol baixo e quente, sombras suaves, `Atmosphere`, nuvens, raios de sol, partículas discretas.

**6. Otimização**: `StreamingEnabled`; colisão só em troncos e rochas grandes; plantas pequenas sem colisão, toque ou sombra; malhas reaproveitadas. Organização: `Workspace.Mundo.{Vegetacao,Rochas,Agua,Cavernas}` dividida em regiões de 512 studs.

## O que a aprovação deste plano autoriza
- **Substituir o terreno plano** de "Aether online" e **salvar** como nova versão. Não vou publicar para jogadores. O histórico do Roblox guarda a versão atual.
- **Enviar cerca de 45 modelos e 35 imagens à sua conta Roblox**, privados. Sem isso o mapa salvo não mostra os modelos. Esses envios são permanentes (só dá para arquivar).
- Gravar código, modelos e capturas no repositório privado. Sem pull request.

## Verificação
- **Por script**: rios sempre descendo; áreas reservadas com desnível de até 6 studs e sem árvore ou rocha; nenhum objeto a mais de 0,5 stud do chão; masmorras a mais de 1.700 studs da arena; nenhum item fora do escopo.
- **Visual**: 4 capturas aéreas e 8 ao nível do jogador, uma por região, mais cachoeira, caverna e margem. Corrigir e recapturar o que falhar.
- **Desempenho**: `mesh_cost`, memória e fps antes e depois; um Play andando pelo mapa.
- **Não dá para validar aqui**: desempenho no aplicativo Roblox em outros celulares. Fica como teste seu, entrando no place.
- **Entrega**: `docs/etapa-01.md` com resumo e limitações, capturas e arquivos no repositório. Não avanço para a Etapa 02.

## Riscos e saída
| Risco | Saída |
|---|---|
| Aparelho trava com o mapa grande | gerar e salvar por quadrante; reduzir plantas pequenas primeiro, depois árvores |
| Material próprio não aparece no terreno | materiais nativos com cores ajustadas |
| Aba do Rustudio pausa | cada passo é retomável; preciso dele visível nos passos 0, 1, 4, 5 e 6 |
| Detalhe a distância automático (SLIM) exige Team Create | fora desta etapa; registrado para depois |

Tempo de trabalho meu: estimativa de 3 a 5 horas, na maior parte renderização dos modelos; corrijo esse número depois do passo 0.
