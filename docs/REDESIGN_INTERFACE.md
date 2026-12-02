# Redesign do Monitor de Previsão

A branch `feat/redesign-interface` parte da `dev` em `0786b98`, merge do [PR #5](https://github.com/tccilda/painel-interativo/pull/5). O redesign usa o tema, os componentes e as convenções registrados no [design system](DESIGN_SYSTEM.md).

## Antes e depois

| Aba | Antes | Depois |
| --- | --- | --- |
| Previsões | [Captura anterior](redesign/antes-previsoes.jpg). As tabelas ocupavam a área inicial e o gráfico vinha em seguida. | [Captura atual](redesign/previsoes.jpg). Filtros, quatro cartões e gráfico aparecem juntos em Full HD. As duas tabelas conservam emissões e recortes separados. |
| Desempenho | [Captura anterior](redesign/antes-desempenho.jpg). As referências usavam cartões de alturas diferentes, denominadores em uma linha separada e barras pouco distintas. | [Captura atual](redesign/desempenho.jpg). Os três cartões têm a mesma altura em desktop. Cada método mostra seu denominador e sua barra correspondente. |
| Sazonalidade | [Captura anterior](redesign/antes-sazonalidade.jpg). Filtros em linhas independentes e perfil horário e semanal no primeiro bloco. | [Captura atual](redesign/sazonalidade.jpg). Os filtros gerais compartilham uma linha. A dupla escala vem antes dos perfis e a evolução mensal conserva a ordem cronológica. |

### Previsões

![Filtros, cartões, gráfico e referências da emissão](redesign/previsoes.jpg)

### Desempenho

![Cartões de MAE com reduções e denominadores e evolução ao lado da tabela](redesign/desempenho.jpg)

### Sazonalidade

![Filtros gerais, série de carga e temperatura em dupla escala e perfis](redesign/sazonalidade.jpg)

### Outras evidências

- [Comparação V1–V5, N/D e pares comuns V4 × V5](redesign/comparacao-versoes.jpg)
- [Ano-Novo de 2026, hipótese UTC, 48 h e comparação pareada](redesign/ano-novo.jpg)
- [Calendário e cobertura por categoria](redesign/calendario.jpg)
- [Tabela detalhada da retrospectiva de 48 h e ação de exportação](redesign/tabelas-detalhadas.jpg)

As capturas anteriores são da base metodológica `f18d942`, que tem a mesma árvore do merge `0786b98`. As capturas atuais foram feitas em Chromium com a amostra pública real. A referência aprovada orientou a hierarquia, as proporções, os cartões e as cores.

## Diferenças em relação à referência

- Campos com valor único são texto fixo rotulado. Controles ativos, toolbar, zoom, legenda e exportação conservam a interação nativa.
- O gráfico preserva todos os pontos originais, com segmentos retos, eixo local e marcador de emissão. As tabelas mantêm colunas, números e denominadores da seleção real, com emissão e recorte completo lado a lado.
- O Streamlit controla a grade virtualizada, a barra de ferramentas e o menu de navegação em telas estreitas. Tabelas mais largas rolam dentro da grade para preservar os campos. Ícones funcionais da plataforma continuam disponíveis.
- O alvo do painel continua sendo a carga regional do ONS Sudeste/Centro-Oeste. A identificação territorial, as hipóteses de horário, os denominadores e as ressalvas aparecem junto às comparações ou em detalhes recolhíveis.

## Verificação local

- CI de base aprovada em Windows e Ubuntu. A suíte de base coletava 514 testes.
- No redesign, 516 testes passaram em Windows com Python 3.13.14. O smoke respondeu HTTP 200 nas três rotas e as dependências passaram em `pip check`.
- Em ensaio de contingência, o smoke e os dois testes novos passaram com as conexões externas bloqueadas nos processos Python. As fontes usam fallback local e os estilos são servidos pelo próprio app.
- Chromium validado em 1280 × 720, 1366 × 768, 1920 × 1080, 2560 × 1440 e 390 × 844. Nas três abas, a área principal e a página conservaram a largura do viewport após a renderização. Em Full HD, o gráfico de Previsões terminou na posição vertical 715 da primeira tela e os três cartões de Desempenho mediram 150 px cada. Nos dois desktops menores, parte da legenda de Previsões fica abaixo da primeira dobra.
- Conferidos no navegador a navegação, a retrospectiva de 24 h e 48 h, a ordenação numérica da série prevista, a seleção do episódio de Ano-Novo de 48 h, os perfis e a tabela do calendário. Os seletores de categoria usam chips de 22 px com fundo claro.
- Comparação com `0786b98` sem alterações em `data/`, `contracts/`, `services/` ou nas dependências. A amostra V5 conserva 1.420 emissões, 51.120 passos, 22 meses e 88 partições.
- Exportação conferida no navegador com 48 linhas, passos de 1 a 48, MWmed, `ONS_SECO_piloto` e etapa `retrospectiva_2026`.
