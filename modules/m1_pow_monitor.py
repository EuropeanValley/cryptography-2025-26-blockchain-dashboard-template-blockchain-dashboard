"""M1 — Proof-of-Work Monitor."""

import streamlit as st

from api.blockchain_client import get_hashrate_history, get_latest_block


def render() -> None:
    """Render the PoW Monitor module inside the Streamlit app."""
    st.header("M1 — Proof-of-Work Monitor")
    st.markdown(
        "Displays current network hash-rate and basic PoW metrics for the "
        "Bitcoin blockchain."
    )

    # ------------------------------------------------------------------ #
    # Latest block summary                                                #
    # ------------------------------------------------------------------ #
    with st.spinner("Fetching latest block…"):
        try:
            block = get_latest_block()
            col1, col2, col3 = st.columns(3)
            col1.metric("Block Height", f"{block.get('height', 'N/A'):,}")
            col2.metric("Transactions", f"{block.get('n_tx', 'N/A'):,}")
            col3.metric(
                "Block Hash",
                str(block.get("hash", "N/A"))[:16] + "…",
            )
        except Exception as exc:
            st.error(f"Could not fetch latest block: {exc}")

    # ------------------------------------------------------------------ #
    # Hash-rate history chart                                             #
    # ------------------------------------------------------------------ #
    st.subheader("Network Hash-Rate (last 30 days)")

    days = st.slider("Days to display", min_value=7, max_value=90, value=30)

    with st.spinner("Fetching hash-rate history…"):
        try:
            import pandas as pd
            import plotly.express as px

            data = get_hashrate_history(days=days)
            if data:
                df = pd.DataFrame(data)
                df["date"] = pd.to_datetime(df["x"], unit="s")
                fig = px.line(
                    df,
                    x="date",
                    y="y",
                    labels={"y": "Hash-rate (TH/s)", "date": "Date"},
                    title="Bitcoin Network Hash-Rate",
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No hash-rate data available.")
        except Exception as exc:
            st.error(f"Could not render hash-rate chart: {exc}")

    # ------------------------------------------------------------------ #
    # TODO: add your own PoW analysis here                               #
    # ------------------------------------------------------------------ #
    st.info("💡 Extend this module with your own PoW analysis.")
