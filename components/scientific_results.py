"""Apresentação dos resultados científicos a partir dos dados originais."""

from datetime import timedelta
import logging
from math import isfinite
from urllib.error import URLError

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from components.charts import AMBER, LAVENDER, PLOTLY_CONFIG, TEAL, explorer_chart, style_comparison
from components.metrics_cards import format_number, metric_cards
from components.page_frame import available_choice, model_label, scope_label
from components.tables import csv_bytes, data_table
from services import model_versions as versions
from services.scientific_results import (
    ISSUE_COLUMNS, NEW_YEAR_STAGE, SCENARIOS, common_issue_metrics, issue_frame,
    new_year_issue, reference_metrics, scope_rows, time_sensitivity,
)

logger = logging.getLogger(__name__)


def _number(value, suffix):
    label = format_number(value, 2)
    return label if label == "N/D" else f"{label} {suffix}"


def _describe(row):
    version = row["versao"].upper() if row["versao"] != "piloto" else "Piloto histórico"
    return (f"{version} · {model_label(row['modelo'])} · {row['horizonte_h']} h · {row['bloco_horas']} · "
            f"{versions.STAGES[row['etapa']]} · {versions.SCENARIOS[row['cenario']]}")


def render_headline(frame, selected):
    st.markdown("#### Resultados frente às referências")
    if selected is None:
        st.caption("N/D para este recorte. Selecione um estimador com métricas disponíveis para comparar com as referências.")
        return
    table = reference_metrics(frame, selected)
    cards = []
    for index, (name, row) in enumerate(table.iterrows()):
        reduction = format_number(row["reducao_pct"], 2)
        if reduction == "-0,00":
            reduction = "0,00"
        available = reduction != "N/D"
        delta = f"{reduction}% · redução do MAE" if available else "N/D · redução do MAE"
        cards.append(
            dict(label=model_label(name), value=_number(row["mae_mwmed"], "MWmed"), delta=delta if index else None,
                 delta_color="normal" if available and reduction != "0,00" else "off",
                 help=f"{_describe(selected)} · {selected['alvo_id']} · MAE em MWmed",
                 detail=f"{format_number(row['n_pares'], 0)} pares", tone=("teal", "amber", "lavender")[index]),
        )
    metric_cards(cards, group="performance_cards")
    values = table["mae_mwmed"].dropna()
    if values.empty:
        return
    labels = [model_label(name) for name in table.index]
    figure = go.Figure(go.Bar(
        x=labels, y=table["mae_mwmed"], marker_color=[TEAL, AMBER, LAVENDER], width=.58,
        text=[format_number(value, 2) if pd.notna(value) else "" for value in table["mae_mwmed"]],
        textposition="outside", cliponaxis=False,
        hovertemplate="%{x}<br>MAE: %{y:,.2f} MWmed<extra></extra>",
    ))
    style_comparison(figure, y_title="MAE (MWmed)", maximum=values.max(), height=280)
    st.plotly_chart(figure, width="stretch", config=PLOTLY_CONFIG)


def render_time_sensitivity(frame, selected):
    with st.expander("Sensibilidade à hipótese de horário"):
        st.write(
            "UTC e São Paulo são interpretações alternativas dos carimbos originais do ONS. "
            "A interface exibe as horas civis no horário de São Paulo para ambas. "
            "O fuso oficial e a convenção da hora de carga continuam em aberto (CON-01)."
        )
        if selected is None or selected["cenario"] not in SCENARIOS:
            st.caption("N/D: o recorte não dispõe da combinação de estimador e hipóteses UTC e São Paulo.")
            return
        table, counts = time_sensitivity(frame, selected)
        st.caption(
            f"{selected['versao'].upper()} · {model_label(selected['modelo'])} · {selected['horizonte_h']} h · "
            f"{selected['bloco_horas']} · {versions.STAGES[selected['etapa']]} · "
            f"UTC: {format_number(counts.iloc[0], 0)} pares · São Paulo: {format_number(counts.iloc[1], 0)} pares."
        )
        data_table(table, decimals=4, alt="Sensibilidade descritiva entre as duas hipóteses")
        st.caption(
            "Variação relativa = 100 × (São Paulo − UTC) / UTC. A diferença do MAPE está em pontos percentuais. "
            "Os agregados são descritivos e usam pares de cada hipótese. Proximidade de valores não estabelece equivalência estatística."
        )


def render_xgboost(horizon, stage, scenario, block):
    with st.expander("Experimento complementar · XGBoost"):
        st.caption(f"{versions.REGION} · {versions.SCENARIOS[scenario]} · {versions.STAGES[stage]} · {horizon} h · {block}.")
        if scenario not in SCENARIOS:
            st.info("N/D. O experimento usa as hipóteses UTC e São Paulo.")
            return
        try:
            global_metrics, comparisons, availability = versions.xgboost_tables(str(versions.root()))
        except (OSError, KeyError, ValueError):
            logger.exception("Falha ao carregar as métricas do experimento XGBoost")
            st.warning("Métricas experimentais indisponíveis. Consulte a equipe responsável pelo painel.")
            return
        candidates = list(dict.fromkeys([versions.XGBOOST_WINNER, *sorted(global_metrics["modelo"].unique())]))
        model = available_choice("Configuração experimental", candidates, key="xgboost_model", format_func=model_label,
                                 default=versions.XGBOOST_WINNER)
        if model == versions.XGBOOST_WINNER:
            st.badge("Selecionado na validação do experimento", color="violet")
            st.write(
                "A configuração selecionada do XGBoost teve MAE e MAPE maiores que o OLS estabilizado "
                "nos 24 recortes em pares comuns. O RMSE foi maior em 23 recortes. A exceção foi a "
                "retrospectiva de 2026 de 24 h na hipótese São Paulo, com RMSE menor para o XGBoost. "
                "O OLS permanece como estimador selecionado da V5."
            )
        scope = {"horizonte_h": horizon, "etapa": stage, "cenario": scenario, "modelo": model}
        rows = scope_rows(global_metrics, **scope, bloco_horas=block)
        labels = {
            "n_origens": "Emissões", "n_pares": "Pares", "n_alvos_unicos": "Alvos distintos",
            "n_mape_validos": "Pares MAPE", **versions.METRICS, "erro_medio_mwmed": "Erro médio (MWmed)",
        }
        data_table(rows[list(labels)].reset_index(drop=True).reindex([0]), labels=labels,
                   integer_columns=("n_origens", "n_pares", "n_alvos_unicos", "n_mape_validos"),
                   alt="Métricas globais da configuração experimental")
        st.caption(
            "Erro médio (`erro_medio_mwmed`) = previsto − observado. Valor positivo indica superestimação. "
            "Valor negativo indica subestimação."
        )
        if rows.empty:
            unavailable = scope_rows(availability, **scope, versao=versions.XGBOOST,
                                     tabela="metricas_globais_xgboost.csv")
            reason = unavailable["motivo"].iloc[0] if not unavailable.empty else "Sem métricas globais para este recorte."
            st.caption(f"N/D. {reason}")
        else:
            st.download_button("Exportar métricas do XGBoost", csv_bytes(rows),
                               file_name="metricas_globais_xgboost.csv", mime="text/csv")

        paired = scope_rows(comparisons, **scope, bloco_horas=block)
        st.markdown("**XGBoost × comparadores da V5 · pares comuns**")
        if paired.empty:
            st.caption("N/D. A comparação em pares comuns só foi publicada para a configuração selecionada.")
            return
        labels = {
            "modelo_ref": "Comparador V5", "n_pares_comuns": "Pares comuns", "n_mape_validos_comuns": "Pares MAPE",
            "mae_mwmed_v4": "MAE do comparador (MWmed)", "mae_mwmed_v5": "MAE do XGBoost (MWmed)",
            "delta_mae_mwmed": "Δ MAE (MWmed)",
            "rmse_mwmed_v4": "RMSE do comparador (MWmed)", "rmse_mwmed_v5": "RMSE do XGBoost (MWmed)",
            "delta_rmse_mwmed": "Δ RMSE (MWmed)",
            "mape_pct_v4": "MAPE do comparador (%)", "mape_pct_v5": "MAPE do XGBoost (%)", "delta_mape_pp": "Δ MAPE (p.p.)",
        }
        st.caption("Δ = XGBoost − comparador da V5. Um valor positivo indica erro maior do XGBoost.")
        data_table(paired[list(labels)].assign(modelo_ref=paired["modelo_ref"].map(model_label)),
                   decimals=4, labels=labels, alt="Comparação do XGBoost com a V5 nas mesmas horas previstas")
        st.download_button("Exportar pares comuns do XGBoost", csv_bytes(paired),
                           file_name="comparacao_xgboost_regressoes_pares_comuns.csv", mime="text/csv")


def render_new_year(frame, *, default_scenario, default_horizon):
    with st.expander("Estudo de caso · Ano-Novo de 2026"):
        st.caption(
            "Compare os erros da emissão de 1º de janeiro com os do recorte da retrospectiva. "
            "As curvas de carga do Natal e do Ano-Novo foram semelhantes nas duas hipóteses."
        )
        if not st.toggle("Carregar emissão de Ano-Novo", key="science_load_new_year"):
            return
        left, right = st.columns(2)
        with left:
            scenario = available_choice("Hipótese do episódio", list(SCENARIOS), key="science_case_scenario",
                                        format_func=versions.SCENARIOS.__getitem__, default=default_scenario)
        with right:
            horizon = st.radio("Horizonte do episódio", [24, 48], index=[24, 48].index(default_horizon),
                               horizontal=True, format_func=lambda hours: f"{hours} h", key="science_case_horizon")
        try:
            issued, detail = new_year_issue(scenario, horizon)
            observed = versions.load_scenario(str(versions.root()), scenario)
            labels = [versions.classify(row, observed.events) for row in detail.itertuples(index=False)]
        except (OSError, ValueError, KeyError, URLError):
            logger.exception("Falha ao carregar a emissão de Ano-Novo")
            st.warning("Emissão de Ano-Novo indisponível. Confira a hipótese e o horizonte selecionados.")
            return

        future = issue_frame(detail)
        history = observed.observations.loc[observed.observations["timestamp"].between(
            issued - timedelta(hours=72), issued, inclusive="right"), ["timestamp", "observed_load"]]
        columns = ["timestamp", "observed_load", "predicted_load", "seasonal_load", "persistence_load", "phase"]
        chart_data = pd.concat([history.assign(phase="histórico"), future[columns]], ignore_index=True)
        figure = explorer_chart(chart_data, issued)
        st.caption(
            f"V5 · OLS estabilizado · {horizon} h independentes · {versions.SCENARIOS[scenario]} · "
            f"emissão em {issued.tz_convert(versions.TZ):%d/%m/%Y às %H:%M} no horário de São Paulo."
        )
        st.plotly_chart(figure, width="stretch", config=PLOTLY_CONFIG)

        common, metrics = common_issue_metrics(future, ISSUE_COLUMNS)
        full = scope_rows(frame, alvo_id=versions.TARGET, unidade="MWmed", versao="v5",
                          escopo_avaliacao="retrospectiva_nao_cego", etapa=NEW_YEAR_STAGE, cenario=scenario, horizonte_h=horizon,
                          bloco_horas=f"1–{horizon} h").set_index("modelo").reindex(list(ISSUE_COLUMNS))
        summary = pd.DataFrame([{
            "Método": model_label(name), "MAE da emissão (MWmed)": result["mae"], "MAPE da emissão (%)": result["mape"],
            "MAE do recorte (MWmed)": full.at[name, "mae_mwmed"], "MAPE do recorte (%)": full.at[name, "mape_pct"],
            "Pares no recorte": full.at[name, "n_pares"], "Pares MAPE no recorte": full.at[name, "n_mape_validos"],
        } for name, result in metrics.items()])
        st.caption(f"{len(common)} de {horizon} alvos comuns para MAE · {common['observed_load'].ne(0).sum()} para MAPE. "
                   "As métricas agregadas vêm do recorte completo da retrospectiva.")
        data_table(summary, alt="Métricas pareadas da emissão de Ano-Novo e agregados do recorte",
                   highlight=("Método", model_label("ols_estabilizado")))
        if not common.empty:
            errors = common["predicted_load"].sub(common["observed_load"]).abs()
            worst = common.loc[errors.idxmax()]
            stamp = worst["timestamp"].tz_convert(versions.TZ)
            st.write(f"Maior erro absoluto do OLS: **{_number(errors.max(), 'MWmed')}**, no passo **{worst['passo_h']}**, "
                     f"em **{stamp:%d/%m/%Y às %H:%M}** (horário de São Paulo).")
        else:
            st.caption("Maior erro absoluto do OLS · N/D sem alvos comuns.")

        events = future.assign(
            Data=future["timestamp"].dt.tz_convert(versions.TZ).dt.strftime("%d/%m/%Y"),
            Âmbito=[scope_label(row[1]) for row in labels],
            Eventos=[row[2] for row in labels],
        )
        events = events.loc[events["Eventos"].ne(""), ["Data", "Âmbito", "Eventos", "evento_versao_ids"]]
        if events.empty:
            st.caption("Nenhum evento ativo identificado nos alvos desta emissão.")
        else:
            grouped = events.value_counts(sort=False).rename("Horas").reset_index()
            data_table(grouped.rename(columns={"evento_versao_ids": "IDs dos eventos"}),
                       alt="Eventos de calendário nos alvos do caso de Ano-Novo")
        seasonal = metrics["sazonal_semanal"]["mae"]
        ols = metrics["ols_estabilizado"]["mae"]
        full_ols = full.at["ols_estabilizado", "mae_mwmed"]
        full_seasonal = full.at["sazonal_semanal", "mae_mwmed"]
        if (not common.empty and all(pd.notna(value) and isfinite(value) and value >= 0
                                     for value in (seasonal, ols, full_ols, full_seasonal))
                and seasonal < ols and full_ols < full_seasonal):
            st.markdown(":red[A referência sazonal semanal teve MAE menor nesta emissão.] "
                        "O OLS teve MAE menor no recorte completo.")
        st.write(
            "Nos passos 1 a 23, a Sazonal semanal (alvo menos 168 h) reproduziu as mesmas horas do Natal "
            "de 2025 (25/12). Nas 24 horas civis, as curvas observadas de Natal e Ano-Novo tiveram correlação "
            "de 0,994 e diferença absoluta média de 455 a 493 MWmed entre as hipóteses de horário. "
            "Do passo 24 em diante, a referência passa a usar datas posteriores ao Natal."
        )
        st.write(
            "De janeiro de 2025 a outubro de 2026, foram avaliadas 16 datas de feriado administrativo federal "
            "no modelo independente de 24 h, pela data civil do alvo em São Paulo. Em cada hipótese de horário, "
            "foram usados 8.616 pares comuns de emissão e alvo, com o mesmo peso por par. "
            "Emissões sobrepostas podem repetir o mesmo alvo. Nesse protocolo, o MAE do OLS foi de 2.517 a "
            "2.541 MWmed, ante 4.329 a 4.534 MWmed da Sazonal semanal. O OLS teve MAE menor em 11 das 16 datas "
            "em cada hipótese. Restringindo as origens à meia-noite local, foram oito datas na hipótese São Paulo "
            "e nove na hipótese UTC."
        )
        st.write(
            "O dicionário da V5 declara atributos de calendário por passo, incluindo `eh_feriado`. "
            "A semelhança entre Natal e Ano-Novo ajuda a formular uma hipótese para o desempenho da referência "
            "sazonal nessa emissão. Verificar o papel dos atributos no OLS exige as matrizes, os coeficientes "
            "e o código de treinamento executado."
        )
        st.caption("Um resultado agregado favorável pode coexistir com erros maiores em emissões específicas. "
                   "O calendário descreve o contexto observado do episódio.")


def render_version_examples(paired):
    st.markdown("**V2 × V3 × V4**")
    st.write(
        "A comparação V2 × V3 é descritiva. Os agregados têm contagens compatíveis e o pareamento por emissão "
        "e alvo ainda precisa dos registros detalhados. A documentação histórica descreve padronização e "
        "ajuste da tolerância numérica na passagem do OLS bruto ao estabilizado. Em 24 h (UTC), o MAE caiu de "
        "1.088,13 para 1.080,91 MWmed na validação "
        "e subiu de 1.094,37 para 1.098,97 MWmed no teste. Em 48 h (São Paulo), o OLS estabilizado "
        "teve MAE 0,47 MWmed menor que o Ridge 1 na validação e 0,25 MWmed maior no teste "
        "(1.285,14 ante 1.284,89 MWmed). A V4 ajustou a verificação de posto e manteve o ajuste selecionado da V3."
    )
    scope = {
        "alvo_id": versions.TARGET, "unidade": "MWmed", "cenario": "hipotese_Sao_Paulo",
        "horizonte_h": 48, "bloco_horas": "1–48 h", "escopo_avaliacao": "retrospectiva_nao_cego",
    }
    rows = scope_rows(paired, **scope, versao="v5", versao_ref="v4", modelo="ols_estabilizado",
                      modelo_ref="ols_estabilizado", tipo_comparacao="mesmo_estimador")
    for row in rows.itertuples(index=False):
        delta = row.delta_mae_mwmed
        st.write(f"{versions.STAGES[row.etapa]} · V5 − V4 (OLS estabilizado): {_number(delta, 'MWmed')} "
                 f"de MAE em {format_number(row.n_pares_comuns, 0)} pares comuns. "
                 "Sinal negativo indica MAE menor na V5.")
