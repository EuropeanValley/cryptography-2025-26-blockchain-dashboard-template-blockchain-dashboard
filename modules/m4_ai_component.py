"""M4 — AI Component."""

import streamlit as st


def render() -> None:
    """Render the AI Component module inside the Streamlit app."""
    st.header("M4 — AI Component")
    st.markdown(
        "Integrate an AI/ML technique to analyze blockchain data. "
        "Examples: anomaly detection on hash-rate, price prediction, "
        "on-chain pattern recognition, or NLP on block metadata."
    )

    st.subheader("Chosen AI Approach")
    st.info(
        "📝 Replace this placeholder with a description of your chosen "
        "AI approach and your implementation."
    )

    # ------------------------------------------------------------------ #
    # Suggested structure — uncomment and fill in as you build           #
    # ------------------------------------------------------------------ #

    # from modules.m3_difficulty_history import get_difficulty_history
    # import pandas as pd

    # @st.cache_data(ttl=300)
    # def load_data():
    #     raw = get_difficulty_history(days=180)
    #     df = pd.DataFrame(raw)
    #     df["date"] = pd.to_datetime(df["x"], unit="s")
    #     df.rename(columns={"y": "value"}, inplace=True)
    #     return df

    # df = load_data()

    # --- Train / run your model here ---
    # model = ...
    # predictions = model.predict(df[["value"]])

    # --- Visualise results ---
    # import plotly.express as px
    # fig = px.line(df, x="date", y="value")
    # st.plotly_chart(fig, use_container_width=True)

    st.divider()
    st.caption(
        "Reference your AI approach in the report/README.md and cite any "
        "external libraries or datasets you use."
    )
