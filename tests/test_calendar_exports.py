import codecs
from datetime import date
from io import BytesIO

import pandas as pd
import streamlit as st
from streamlit.testing.v1 import AppTest

from components.tables import calendar_download
from services import model_versions as versions
from services.history_service import filter_history
from services.pattern_service import calendar_coverage, calendar_observations


def test_calendar_download_encodes_safe_text_and_keeps_original_numbers(monkeypatch):
    payloads = []
    monkeypatch.setattr(st, "download_button", lambda _, data, **kwargs: payloads.append(data))
    frame = pd.DataFrame({
        "nome": ["Feriado Único", " =1+1", "\ttexto", "＋1", "@célula", None],
        "carga": [-123.12345678901234, 23.12345678901234, 1, 2, 3, 4],
        "data": [date(2025, 6, 19)] * 6,
    })
    calendar_download("Exportar", "calendario.csv", frame.iloc[:0])
    assert not payloads
    calendar_download("Exportar", "calendario.csv", frame)
    assert payloads[0].startswith(codecs.BOM_UTF8)
    csv = pd.read_csv(BytesIO(payloads[0]), float_precision="round_trip")
    assert csv["nome"].fillna("").tolist() == ["Feriado Único", "' =1+1", "'\ttexto", "'＋1", "'@célula", ""]
    assert csv["carga"].tolist() == frame["carga"].tolist()
    assert csv["data"].unique().tolist() == ["2025-06-19"]
    assert frame["nome"].iloc[1] == " =1+1"


def test_calendar_exports_match_filtered_sources(monkeypatch):
    payloads = {}

    def save(label, data, *, file_name, **options):
        payloads[file_name] = data
        assert options["mime"] == "text/csv"
        assert data.startswith(codecs.BOM_UTF8)

    def downloaded(filename):
        return pd.read_csv(BytesIO(payloads[filename]), float_precision="round_trip")

    monkeypatch.setattr(st, "download_button", save)
    app = AppTest.from_string(
        "from app_pages.sazonalidade import _render_profiles\n"
        "from components.model_versions_views import render_seasonality\n"
        "render_seasonality(_render_profiles)", default_timeout=60,
    ).run()
    first, last = date(2024, 6, 1), date(2025, 9, 30)
    next(field for field in app.date_input if field.label == "Período da análise").set_value((first, last))
    next(field for field in app.multiselect if field.label == "Anos").set_value([2025]).run()
    pair = ("ponto_facultativo", "federal_administracao+municipal")
    next(field for field in app.multiselect if field.label == "Categorias de calendário").set_value([pair])
    payloads.clear()
    app.run()
    assert not app.exception
    assert len(payloads) == 5

    scenario = "hipotese_UTC"
    data = versions.load_scenario(str(versions.root()), scenario)
    history = filter_history(data.observations, first, last, versions.TZ)
    history = history.loc[history["timestamp"].dt.tz_convert(versions.TZ).dt.year.eq(2025)]
    hours = calendar_observations(history, data.calendar, versions.REGION, versions.TZ)
    selected = hours.loc[hours["day_type"].eq(pair[0]) & hours["holiday_scope"].eq(pair[1])]
    coverage = calendar_coverage(hours)
    count = coverage.loc[pair]
    expected_hours = (last - date(2025, 1, 1)).days * 24 + 24
    assert downloaded("calendario_cobertura_por_categoria.csv").to_dict("records") == [{
        "day_type": pair[0], "holiday_scope": pair[1], "observed_hours": count["observed_hours"],
        "civil_dates": count["civil_dates"], "share_pct": count["observed_hours"] / len(hours) * 100,
        "total_observed_hours": len(hours), "expected_hours": expected_hours,
    }]
    hourly = selected.groupby(["hour", "day_type", "holiday_scope"]).size().rename("observations").reset_index()
    pd.testing.assert_frame_equal(downloaded("calendario_observacoes_por_hora.csv"), hourly, check_dtype=False)
    rare = downloaded("calendario_registros_categorias_raras.csv")
    assert count["civil_dates"] < 5
    assert rare["unit"].eq("MWmed").all()
    assert rare["timestamp"].str.endswith("-03:00").all()
    rare["timestamp"] = pd.to_datetime(rare["timestamp"], utc=True)
    rare["date"] = pd.to_datetime(rare["date"]).dt.date
    pd.testing.assert_frame_equal(rare[selected.columns], selected.reset_index(drop=True), check_dtype=False)

    inventory = downloaded("calendario_inventario_versionado.csv")
    expected = pd.DataFrame(list(data.events.values()))
    assert "nota" not in inventory and inventory["cenario"].eq(scenario).all()
    pd.testing.assert_frame_equal(inventory, expected[list(inventory.columns)], check_dtype=False)
    pending = downloaded("calendario_pendencias.csv")
    pd.testing.assert_frame_equal(pending, data.pending, check_dtype=False)

    payloads.clear()
    next(field for field in app.multiselect if field.label == "Categorias de calendário").set_value([]).run()
    assert not app.exception
    assert set(payloads) == {"calendario_inventario_versionado.csv", "calendario_pendencias.csv"}
