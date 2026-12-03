"""Entrada do painel de previsão de carga elétrica, local ou hospedado."""

import os
from pathlib import Path

import streamlit as st

from services import model_versions

from app_pages import desempenho, explorador, sazonalidade
from components.sidebar import render_sidebar, select_data_mode
from services.app_data import has_model_files, imported_config_path, load_app_context
from services.runtime_revision import log_runtime_revision


APP_NAME = "Monitor de Previsão"


def main() -> None:
    log_runtime_revision(Path(__file__))
    st.set_page_config(
        page_title=APP_NAME,
        page_icon=None,
        layout="wide",
        initial_sidebar_state="auto",
    )
    st.html(Path(__file__).with_name("components") / "dashboard.css")
    # A versão pública usa somente fontes reais. A demonstração é uma opção
    # explícita de desenvolvimento/teste, nunca um fallback de dados ausentes.
    mode = select_data_mode(
        has_imported=imported_config_path().is_file(),
        has_versions=model_versions.enabled(),
        has_model_files=has_model_files(),
        allow_demo=os.environ.get("ENERGY_FORECAST_ALLOW_DEMO", "").strip().lower() == "true",
    )
    st.session_state["version_catalog_mode"] = mode == "versions"
    if mode != "versions":
        with st.spinner("Carregando os dados locais…"):
            bundle, catalog = load_app_context(mode)
        settings = render_sidebar(bundle, catalog)
        st.session_state["data_bundle"] = bundle
        st.session_state["app_settings"] = settings
        st.session_state["forecast_catalog"] = catalog

    navigation = st.navigation(
        [
            st.Page(explorador.render, title="Previsões", url_path="explorador", default=True),
            st.Page(desempenho.render, title="Desempenho", url_path="desempenho"),
            st.Page(sazonalidade.render, title="Sazonalidade", url_path="sazonalidade"),
        ],
        position="top",
    )
    navigation.run()


if __name__ == "__main__":
    main()
