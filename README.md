# Blockchain Dashboard — Student Template

## Student Information

| Field | Value |
|---|---|
| **Student Name** | _Your full name here_ |
| **GitHub Username** | _@your-username_ |
| **Project Title** | _Your project title here_ |
| **Chosen AI Approach** | _Describe the AI/ML technique you will use (e.g. anomaly detection, price prediction, NLP…)_ |

---

## Module Status

| Module | Description | Status |
|---|---|---|
| M1 — PoW Monitor | Proof-of-Work metrics dashboard | ⬜ Not started |
| M2 — Block Header | Block header explorer & visualisation | ⬜ Not started |
| M3 — Difficulty History | Historical mining difficulty chart | ⬜ Not started |
| M4 — AI Component | AI/ML integration layer | ⬜ Not started |

> Replace ⬜ with 🟡 In progress or ✅ Done as you work through each module.

---

## How to Run

```bash
# 1. Clone the repository
git clone https://github.com/<org>/<your-repo>.git
cd <your-repo>

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch the Streamlit dashboard
streamlit run app.py
```

The dashboard will be available at `http://localhost:8501`.

---

## Project Structure

```
template-blockchain-dashboard/
├── app.py                        # Streamlit entry point
├── requirements.txt
├── .gitignore
├── api/
│   └── blockchain_client.py      # Blockchain API wrapper
├── modules/
│   ├── m1_pow_monitor.py
│   ├── m2_block_header.py
│   ├── m3_difficulty_history.py
│   └── m4_ai_component.py
├── report/
│   └── README.md                 # Project report / write-up
├── data/                         # Local data files (git-ignored content)
└── tests/
    └── test_structure.py         # CI structure validation
```

---

## Next Milestone

_Describe what you plan to implement or submit next (e.g. "Complete M1 PoW Monitor with live mempool data")._

---

## References

_List any APIs, papers, libraries, or tutorials you used._