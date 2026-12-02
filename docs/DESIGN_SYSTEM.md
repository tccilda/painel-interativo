# Design system do Monitor de Previsão

O tema nativo está em [config.toml](../.streamlit/config.toml). O [CSS complementar](../components/dashboard.css) define a composição e os estados visuais que o tema não cobre. [charts.py](../components/charts.py) reúne as cores, margens, tipografia e configurações de interação do Plotly.

## Paleta

| Uso | Cor |
| --- | --- |
| Identidade, navegação ativa e cabeçalho de tabela | `#0B5363` |
| Títulos e labels | `#084553` |
| Fundo geral, superfície, controles | `#F5F7FA`, `#FFFFFF`, `#F1F5F9` |
| Texto principal e secundário | `#142338`, `#64748B` |
| Bordas e grade | `#D8E1EB`, `#E2E8F0` |
| Séries e barras | Azul `#78A6D4`, turquesa `#159C9C`, lavanda `#A47AC3`, âmbar `#E5AF59`, cinza azulado `#64748B` |
| Fundos dos indicadores | Turquesa `#EAF6F5`, lavanda `#F4EFF9`, âmbar `#FCF6EC`, azul `#EEF4FA` |
| Redução positiva, resultado negativo | `#21834A`, `#C04444` |

As linhas de histórico (`#638FBC`), observado futuro (`#8253A8`) e referência semanal (`#B56A11`) usam variações de maior contraste sobre branco. Tracejado no previsto, pontilhado na semana anterior e traço-ponto na persistência mantêm as referências distinguíveis.

## Tipografia e espaçamento

- Segoe UI, Arial e fallback nativo sem serifa. A identidade usa 32 px em desktop, as páginas 28 px e as seções 18–20 px. Os títulos de gráfico usam 16 px.
- Valores tabulares nos cartões. Os números usam 21–32 px conforme a largura e a unidade aparece em escala reduzida. Os números e unidades continuam disponíveis no mesmo elemento nativo.
- Espaçamentos principais de 4, 8, 12, 16, 24 e 32 px, com margem lateral de 28 px em desktop. Superfícies com bordas de 1 px e raios de 8–10 px.

## Componentes

| Componente | Convenção |
| --- | --- |
| Navegação | `st.navigation` superior com três links de texto. A aba ativa usa azul petróleo e texto branco. A navegação nativa oferece menu de transbordamento nas larguras menores. |
| Filtros | Blocos compactos em colunas nativas. Uma opção única é exibida como texto fixo com label. Chaves, validações e dependências dos filtros seguem o fluxo existente. |
| Cartões | [metrics_cards.py](../components/metrics_cards.py) compõe `st.metric` em superfícies identificadas por chaves do app. O comparativo exibe pares dentro dos cartões, usa a mesma altura em desktop e preserva o sinal e o estado N/D. |
| Gráficos | [charts.py](../components/charts.py) aplica a mesma grade, fonte, legendas interativas, formatação brasileira e barra de ferramentas. Os comparativos em barras partem de zero. A série horária conserva pontos, lacunas, unidades e marcadores de emissão. |
| Tabelas | [tables.py](../components/tables.py) mantém `st.dataframe`, cabeçalho configurado pelo tema, alinhamento de números e ordenação por valores originais. Grades compactas recebem faixas suaves e destaque contextual. As grandes mantêm a grade nativa. |
| Metadados | Recortes, cobertura amostral, pares e ressalvas ficam junto aos valores pertinentes, em tooltips ou expansores. As exportações operam sobre os dados originais. |

## Responsividade

Em Full HD, os filtros principais de Previsões ficam em uma linha, os cartões em outra e o gráfico de 380 px aparece antes das tabelas. Até 1450 px, os filtros de Previsões e Desempenho se distribuem em duas linhas quando necessário. Até 800 px, as grades largas e as tabelas comparativas são empilhadas. Os cartões de Previsões mantêm duas colunas em telas estreitas e os de Desempenho são empilhados até 430 px.

A grade nativa rola horizontalmente quando as colunas científicas superam sua largura. Expandir, redimensionar colunas e exportar continuam disponíveis. A página mantém a largura do viewport.

O CSS usa chaves da aplicação, semântica dos links e identificadores do Streamlit 1.67.0. Em uma atualização do Streamlit, confira especialmente a navegação, os cartões, as legendas e os marcadores de seleção de calendário.
