# The Renewables Migration - Chapter 7 Proof Engine
### The Hydrogen Mirage: Transporting the Impossible

This repository contains the complete mathematical proof engine for Chapter 7 of "The Renewables Migration" by Vincenzo Grimaldi. It verifies every claim, equation, and figure related to **Hydrogen Efficiency**, **Molecular Arbitrage**, and the **Sovereign Molecule**.

## 🚀 Quick Start (Under 60 Seconds)
```bash
# Clone the repository
git clone https://github.com/iceccarelli/Renewables_Migration_Chapter7_Proof_Engine.git
cd Renewables_Migration_Chapter7_Proof_Engine

# Install dependencies
pip install -r requirements.txt

# Run the interactive dashboard
streamlit run main_interactive.py

# Run the automated proofs
PYTHONPATH=. pytest tests/test_book_numbers.py
```

## 📊 Chapter 7 Metrics Verified
- **Hydrogen Energy Loss:** 55-60% in import chain
- **Legacy H2 Loop Efficiency:** 33%
- **MCP-Optimized H2 Loop Efficiency:** 52%
- **Transoceanic Drain (Legacy):** 42% energy retained
- **Transoceanic Drain (MCP-Optimized):** 58% energy retained
- **Transoceanic Drain Protocol Dividend:** 16% efficiency gain
- **H2-Ready Retrofit Cost:** €45 Million

## 🛠️ Package Structure
- `chapter7_core.py`: Mathematical engine for hydrogen efficiency, molecular arbitrage, and AHP/AMP frameworks.
- `main_interactive.py`: Streamlit dashboard with "Spy Mode" to highlight book claims.
- `data/book_numbers.csv`: Hardcoded metrics extracted from the book.
- `tests/test_book_numbers.py`: Pytest suite validating all book numbers.
- `notebooks/01_Prove_Chapter7.ipynb`: Jupyter notebook with step-by-step proofs and interactive sliders.
- `plots/`: Reproduced figures (Figure 7.1, 7.2).

## ⚖️ License
MIT License - Copyright (c) 2026 Vincenzo Grimaldi
