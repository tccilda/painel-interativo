"""Tabelas com valores numéricos preservados e exibição brasileira."""

import pandas as pd
import streamlit as st

from components.metrics_cards import format_number


def data_table(
    frame: pd.DataFrame, decimals: int = 2, height: int | str = "auto",
    integer_columns: tuple[str, ...] = (), *, labels: dict[str, str] | None = None,
    alt: str | None = None, column_decimals: dict[str, int] | None = None,
    highlight: tuple[str, str] | None = None,
) -> None:
    numeric = list(frame.select_dtypes(include="number").columns)
    sorted_frame = frame
    if numeric and len(frame) > 1:
        directions = {True: "crescente", False: "decrescente"}
        options = [None, *((column, ascending) for column in numeric for ascending in directions)]
        choices = {None: "Ordem original"}
        for column, ascending in options[1:]:
            heading = (labels or {}).get(column, column)
            choices[(column, ascending)] = f"{heading} · {directions[ascending]}"
        with st.expander("Ordenar tabela"):
            selection = st.selectbox(
                "Ordenação numérica", options, format_func=choices.__getitem__,
                help="Ordena pelos valores originais. Ausências ficam no fim. O cabeçalho da grade ordena o texto exibido.",
                placeholder="Selecione uma opção",
            )
        if selection is not None:
            column, ascending = selection
            sorted_frame = frame.sort_values(
                column, ascending=ascending, kind="stable", na_position="last",
                key=lambda values: values.replace([float("-inf"), float("inf")], float("nan")),
            )
    display = sorted_frame.astype("string").fillna("N/D").replace("", "N/D")
    for column in numeric:
        places = 0 if column in integer_columns or pd.api.types.is_integer_dtype(frame[column]) else decimals
        places = (column_decimals or {}).get(column, places)
        display[column] = sorted_frame[column].map(lambda value: format_number(value, places))
    columns = dict(labels or {})
    for column in numeric:
        columns[column] = st.column_config.TextColumn(label=columns.get(column, column), alignment="right")
    styled = display
    if len(display) <= 48:
        def row_style(row: pd.Series) -> list[str]:
            if highlight and row[highlight[0]] == highlight[1]:
                style = "background-color: #EAF6F5; font-weight: 600"
            else:
                style = "background-color: #F5F7FA" if row.name % 2 else "background-color: #FFFFFF"
            return [style] * len(row)

        styled = display.reset_index(drop=True).style.apply(row_style, axis=1)
    st.dataframe(styled, hide_index=True, width="stretch", height=height, row_height=32, column_config=columns, alt=alt)


def csv_bytes(frame: pd.DataFrame) -> bytes:
    """Exporta os números originais, sem usar as strings arredondadas da tela."""
    return frame.to_csv(index=False, lineterminator="\n").encode("utf-8-sig")


def _safe_calendar_text(value):
    if isinstance(value, str) and (
        value.startswith(("\t", "\n", "\r")) or value.lstrip().startswith(("=", "+", "-", "@", "＝", "＋", "－", "＠"))
    ):
        return "'" + value
    return value


def calendar_download(label: str, filename: str, frame: pd.DataFrame) -> None:
    """Publica apenas as colunas fornecidas, neutralizando fórmulas em textos."""
    if frame.empty:
        return
    export = frame.copy()
    for column in export.select_dtypes(include=["object", "string", "category"]):
        export[column] = export[column].map(_safe_calendar_text)
    st.download_button(label, csv_bytes(export), file_name=filename, mime="text/csv", on_click="ignore")
