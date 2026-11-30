# Dicionário do experimento XGBoost com desenho V5

As tabelas experimentais usam `versao=exp_xgboost_v5`, `alvo_id=ONS_SECO_piloto`, `unidade=MWmed` e `escopo_avaliacao=retrospectiva_nao_cego`. Os três CSVs de contexto conservam seus bytes e identificadores V5. Use versão, cenário, etapa, horizonte e estimador em todas as chaves de previsão e métricas.

| Arquivo | Grão e chave complementar |
| --- | --- |
| `previsoes_{24,48}h_xgboost.csv` | Origem UTC e passo por estimador. As 25 colunas e sua ordem seguem a V5. |
| `metricas_globais_xgboost.csv` | Bloco de passos |
| `metricas_por_passo_xgboost.csv` | Passo |
| `metricas_por_hora_xgboost.csv` | Bloco e hora civil do alvo |
| `metricas_por_mes_xgboost.csv` | Bloco e mês civil do alvo |
| `comparacao_xgboost_regressoes_pares_comuns.csv` | Estimador XGBoost selecionado e comparador V5 por bloco. Chave adicional `versao_ref`, `modelo_ref`, `tipo_comparacao`. |
| `disponibilidade_metricas.csv` | Ausências estruturais. Dimensões de recorte vazias abrangem todos os blocos ou passos daquela tabela para a combinação identificada. |
| `serie_horaria_auditada_v5.csv`, `eventos_calendario_v5.csv`, `eventos_pendentes_v5.csv` | Cópias da V5, inclusive a exceção de esquema dos eventos pendentes. |

O relógio canônico é UTC. `origem_ons_raw` e `alvo_ons_raw` preservam os textos originais. Hora e mês civis usam `America/Sao_Paulo` nos dois cenários. Cada emissão tem todos os passos e os dois baselines da V5. `n_atributos` vale 169 em 24 h e 241 em 48 h. A validação preserva as seis configurações, com `eh_selecionado=1` apenas para a vencedora do cenário e horizonte. O teste e a retrospectiva preservam somente as vencedoras congeladas. A saída numérica nativa do XGBoost é promovida a float64 sem arredondamento editorial.

O erro assinado é o previsto menos o observado. `erro_abs` é seu módulo. `erro_pct` multiplica por 100 o módulo do erro dividido pelo módulo do observado e fica vazio em observado zero. MAE, RMSE e `erro_medio_mwmed` têm unidade MWmed. MAPE é a média dos erros percentuais válidos e fica em %. Os denominadores incluem pares, origens, alvos distintos e pares válidos para MAPE. O fator de sobreposição é `n_pares/n_alvos_unicos`. O bloco 1–24 h do modelo de 48 h pertence à especificação de 241 atributos.

Na comparação, os sufixos históricos são preservados por compatibilidade de esquema. **`_v4` designa o comparador V5** e **`_v5` designa o XGBoost experimental**. `versao_ref=v5` e `tipo_comparacao=xgboost_vs_comparador_v5`. Os deltas são experimento menos comparador. A diferença de MAPE é em pontos percentuais. Os campos `n_excluidos_v4` e `n_excluidos_v5` contabilizam os pares descartados na referência e no experimento. Os dois denominadores correspondem aos mesmos pares nesta entrega.
