# Talent Intelligence Dashboard
### India AI/ML Job Market: Bangalore vs Kolkata · 2024–2025

An interactive talent market analysis dashboard built to map AI/ML hiring trends across India's top startup hubs — skills in demand, salary benchmarks, hiring concentration by sector, and recruiter-grade insights.

> **Note on data:** This dashboard uses a synthetic dataset modelled on real India startup hiring patterns (company names, role types, salary ranges, and skill distributions are based on publicly known market data). The dataset was purpose-built for this project. The value is in the analysis framework — the same dashboard can be pointed at a live ATS export or Kaggle job dataset with no code changes.

---

## What It Shows

| Insight | Detail |
|--------|--------|
| Market split | 77% Bangalore vs 23% Kolkata across 600 postings |
| Salary gap | ₹14L median gap between the two cities |
| Top skills | Python, PyTorch, SQL dominate across 12 distinct roles |
| Sector breakdown | Fintech & SaaS lead AI/ML hiring concentration |
| Work mode | 43% of roles are hybrid — strongest candidate hook |
| Entry-level demand | 35% of postings target 0–2 year candidates |

---

## Dashboard Sections

- **KPI cards** — total postings, companies, median salary, median experience
- **Market distribution** — city split and top roles by volume
- **Skills intelligence** — most in-demand skills + city-by-city comparison
- **Salary intelligence** — box plots by role, experience vs salary scatter
- **Sector & work mode** — where hiring is concentrated
- **Auto-generated recruiter insights** — derived live from filtered data
- **Top hiring companies** — side by side for Bangalore and Kolkata

---

## Tech Stack

```
Python · Pandas · Plotly · Streamlit
```

---

## Run Locally

```bash
# Install dependencies
pip install pandas plotly streamlit

# Generate the dataset
python generate_dataset.py

# Launch the dashboard
streamlit run app.py
```

Then open `http://localhost:8501` in your browser.

---

## Why I Built This

As part of my research into talent consulting and recruitment intelligence, I built this dashboard to mirror the kind of market mapping a Talent Consultant actually does — identifying where talent is concentrated, what skills companies are filtering for, how compensation varies across cities, and what levers matter when sourcing or pitching roles to candidates.

The sidebar filters let you slice by city, role, sector, experience level, and work mode — so the recruiter insights update dynamically based on what segment you're looking at.


Live Demo

View on Streamlit Cloud → https://talent-intelligence-dashboard-xxcqkbds5bifgx9zehnk3j.streamlit.app/


Built by Tanya Hembrom Koomar · B.Tech CSE · KIIT Deemed University
