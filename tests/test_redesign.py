"""Verifica a composição visual sem substituir os testes de dados e métricas."""

from pathlib import Path

import streamlit as st
from streamlit.testing.v1 import AppTest


ROOT = Path(__file__).resolve().parents[1]


def test_three_native_routes_are_text_only_and_forecast_precedes_tables(monkeypatch):
    navigation = st.navigation
    registered = []

    def capture(pages, **options):
        registered.append(([(page.title, page.url_path, page.icon) for page in pages], options))
        return navigation(pages, **options)

    monkeypatch.setattr(st, "navigation", capture)
    app = AppTest.from_file(ROOT / "streamlit_app.py", default_timeout=60).run()
    assert not app.exception
    assert registered == [([
        ("Previsões", "", ""),
        ("Desempenho", "desempenho", ""),
        ("Sazonalidade", "sazonalidade", ""),
    ], {"position": "top"})]
    assert not app.title
    assert [header.value for header in app.header] == ["Explorador de Previsões"]
    widgets = list(app)
    assert widgets.index(app.metric[0]) < widgets.index(app.get("plotly_chart")[0]) < widgets.index(app.dataframe[0])


def test_native_cards_keep_units_missing_values_and_signed_delta():
    app = AppTest.from_string(
        "from components.metrics_cards import metric_cards\n"
        "metric_cards([{'label': 'Medido', 'value': '1.234,56 MWmed', 'detail': '48 pares'},"
        " {'label': 'Sem pares', 'value': 'N/D', 'delta': 'N/D', 'delta_color': 'off'},"
        " {'label': 'Referência', 'value': '230 MWmed', 'delta': '-1,20%'}], group='performance_cards')"
    ).run()
    assert not app.exception
    assert [card.value for card in app.metric] == ["1.234,56 **MWmed**", "N/D", "230 **MWmed**"]
    assert [card.delta for card in app.metric] == ["", "N/D", "-1,20%"]
    assert app.caption[0].value == "48 pares"
    assert [card.proto.direction for card in app.metric] == [st.proto.Metric_pb2.Metric.NONE] * 3
