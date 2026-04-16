"""M2 — Block Header Explorer."""

import streamlit as st

from api.blockchain_client import get_block, get_latest_block


def render() -> None:
    """Render the Block Header Explorer module inside the Streamlit app."""
    st.header("M2 — Block Header Explorer")
    st.markdown(
        "Inspect the fields inside a Bitcoin block header: version, "
        "previous hash, Merkle root, timestamp, bits, and nonce."
    )

    # Allow the user to look up a specific block hash or use the latest
    default_hash = ""
    with st.spinner("Fetching latest block hash…"):
        try:
            latest = get_latest_block()
            default_hash = latest.get("hash", "")
        except Exception:
            pass

    block_hash = st.text_input(
        "Block hash (leave empty to use the latest block)",
        value=default_hash,
        placeholder="000000000000000000…",
    )

    if st.button("Load block"):
        with st.spinner(f"Fetching block {block_hash[:16]}…"):
            try:
                block = get_block(block_hash)
                _display_header(block)
            except Exception as exc:
                st.error(f"Could not fetch block: {exc}")
    elif default_hash:
        with st.spinner("Loading latest block header…"):
            try:
                block = get_block(default_hash)
                _display_header(block)
            except Exception as exc:
                st.error(f"Could not fetch block: {exc}")

    # ------------------------------------------------------------------ #
    # TODO: add your own block-header analysis here                      #
    # ------------------------------------------------------------------ #
    st.info("💡 Extend this module with your own block-header analysis.")


def _display_header(block: dict) -> None:
    """Render a structured view of the block header fields."""
    st.subheader(f"Block #{block.get('height', '?')}")

    fields = {
        "Hash": block.get("hash"),
        "Version": block.get("ver"),
        "Previous Block Hash": block.get("prev_block"),
        "Merkle Root": block.get("mrkl_root"),
        "Timestamp (UTC)": block.get("time"),
        "Bits": block.get("bits"),
        "Nonce": block.get("nonce"),
        "Transaction Count": block.get("n_tx"),
        "Size (bytes)": block.get("size"),
    }

    for label, value in fields.items():
        st.text(f"{label}: {value}")
