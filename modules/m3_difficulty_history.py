"""M3 — Difficulty History."""

import streamlit as st

from api.blockchain_client import get_difficulty_history


def render() -> None:
    """Render the Difficulty History module inside the Streamlit app."""
    st.header("M3 — Mining Difficulty History")
    st.markdown(
        "Visualizes the evolution of Bitcoin's proof-of-work target "
        "difficulty over a configurable time window."
    )

    days = st.slider("Days to display", min_value=7, max_value=365, value=90)

    with st.spinner("Fetching difficulty history…"):
        try:
            import pandas as pd
            import plotly.express as px

            data = get_difficulty_history(days=days)
            if data:
                df = pd.DataFrame(data)
                df["date"] = pd.to_datetime(df["x"], unit="s")
                df.rename(columns={"y": "difficulty"}, inplace=True)

                fig = px.line(
                    df,
                    x="date",
                    y="difficulty",
                    labels={"difficulty": "Difficulty", "date": "Date"},
                    title="Bitcoin Mining Difficulty",
                )
                st.plotly_chart(fig, use_container_width=True)

                # Summary statistics
                st.subheader("Summary Statistics")
                col1, col2, col3 = st.columns(3)
                col1.metric("Min", f"{df['difficulty'].min():.2e}")
                col2.metric("Max", f"{df['difficulty'].max():.2e}")
                col3.metric("Latest", f"{df['difficulty'].iloc[-1]:.2e}")
            else:
                st.info("No difficulty data available.")
        except Exception as exc:
            st.error(f"Could not render difficulty chart: {exc}")

    # ------------------------------------------------------------------ #
    # TODO: add your own difficulty analysis here                        #
    # ------------------------------------------------------------------ #
    st.info("💡 Extend this module with your own difficulty analysis.")
