"""
Blockchain API client.

Wraps public blockchain REST APIs so that modules can fetch data without
duplicating HTTP logic.  Replace BASE_URL or add authentication headers as
needed for your chosen data source.
"""

import requests

BASE_URL = "https://blockchain.info"
TIMEOUT = 10  # seconds


def get_latest_block() -> dict:
    """Return metadata for the latest Bitcoin block."""
    response = requests.get(f"{BASE_URL}/latestblock", timeout=TIMEOUT)
    response.raise_for_status()
    return response.json()


def get_block(block_hash: str) -> dict:
    """Return full block data for the given hash."""
    response = requests.get(
        f"{BASE_URL}/rawblock/{block_hash}", timeout=TIMEOUT
    )
    response.raise_for_status()
    return response.json()


def get_difficulty_history(days: int = 30) -> list[dict]:
    """
    Return a list of {timestamp, difficulty} dicts for the past *days* days.

    Uses the blockchain.info chart API endpoint.
    """
    response = requests.get(
        f"{BASE_URL}/charts/difficulty",
        params={"timespan": f"{days}days", "format": "json"},
        timeout=TIMEOUT,
    )
    response.raise_for_status()
    return response.json().get("values", [])


def get_hashrate_history(days: int = 30) -> list[dict]:
    """
    Return a list of {timestamp, y} dicts representing network hash-rate
    over the past *days* days.
    """
    response = requests.get(
        f"{BASE_URL}/charts/hash-rate",
        params={"timespan": f"{days}days", "format": "json"},
        timeout=TIMEOUT,
    )
    response.raise_for_status()
    return response.json().get("values", [])
