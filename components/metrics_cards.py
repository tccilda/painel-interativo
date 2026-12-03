"""Indicadores curtos, numeração brasileira e valores ausentes explícitos."""

from math import isfinite

import streamlit as st


def format_number(value: float | None, decimals: int = 1) -> str:
    """Formata valores finitos; indisponíveis nunca são convertidos em zero."""
    if decimals < 0:
        raise ValueError("A quantidade de casas decimais deve ser não negativa.")
    try:
        number = float(value)
    except (TypeError, ValueError, OverflowError):
        return "N/D"
    if not isfinite(number):
        return "N/D"
    return f"{number:,.{decimals}f}".translate(str.maketrans({",": ".", ".": ","}))


def metric_cards(items: list[dict], *, group: str = "forecast_cards") -> None:
    """Renderiza indicadores nativos com uma superfície e rodapé opcionais."""
    with st.container(key=group):
        for start in range(0, len(items), 4):
            row = items[start:start + 4]
            for offset, (column, item) in enumerate(zip(st.columns(len(row)), row, strict=True)):
                tone = item.get("tone", ("teal", "lavender", "amber", "blue")[offset])
                with column.container(key=f"monitor_kpi_{tone}_{group}_{start + offset}"):
                    value = item["value"]
                    if isinstance(value, str):
                        for unit in ("MWmed", "MW", "°C"):
                            if value.endswith(f" {unit}"):
                                value = f"{value.removesuffix(unit)}**{unit}**"
                                break
                    st.metric(
                        item["label"], value, help=item.get("help"), delta=item.get("delta"),
                        delta_color=item.get("delta_color", "normal"), delta_arrow="off",
                    )
                    if "detail" in item:
                        st.caption(item["detail"])
