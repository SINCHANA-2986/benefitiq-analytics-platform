<div align="center">

# BenefitIQ

**Find the card benefits customers are paying for and not using.**

BenefitIQ is an analytics platform for credit-card benefit utilization. It maps each customer's card to the benefits it entitles them to, measures how much of each benefit their spending has used, scores the unclaimed value, and turns that into prioritized nudges and per-customer PDF reports. A FastAPI backend serves the pipeline's output and an XGBoost classifier to a React dashboard. The pipeline runs on a synthetic dataset of 1,000 customers and 50,000 transactions.

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.139-009688?logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=black)
![Vite](https://img.shields.io/badge/Vite-8-646CFF?logo=vite&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-3.3-1f2428)
![BigQuery](https://img.shields.io/badge/BigQuery-optional-4285F4?logo=googlecloud&logoColor=white)

</div>

## At a glance

| Property | What the code does | Where to check |
|---|---|---|
| **Dataset** | 1,000 customers, 50,000 transactions over 12 months, 3 card tiers, 7 catalogued benefits, and 2,330 customer-benefit rows. All synthetic (Faker) | `services/data_generator.py`, `data/` |
| **Utilization** | Spend in each benefit's category counts toward that benefit's annual limit. Used = `min(spend, limit)` | `services/utilization_engine.py` |
| **Opportunity score** | `100 − utilization %`, bucketed into Low / Medium / High / Critical at 25 / 50 / 75 | `services/opportunity_engine.py` |
| **Nudges** | One recommendation per customer-benefit row, worded by priority and quoting the rupee amount left | `services/recommendation_engine.py` |
| **ML model** | XGBoost multi-class classifier (300 trees, depth 6) with an 80/20 stratified split, served per customer | `ml/train_model.py`, `ml/predict.py` |
| **API** | 9 GET endpoints on FastAPI, with interactive docs at `/docs` | `backend/main.py`, `backend/api/` |
| **Reports** | A portfolio analytics PDF and a per-customer PDF (profile, utilization, opportunities, recommendations), built with ReportLab | `reports/`, `sample-reports/` |

<div align="center">

<img src="screenshots/01-dashboard-overview.png" alt="BenefitIQ dashboard: 1,000 customers, 50,000 transactions, 2,330 benefit opportunities, average opportunity score 11.54" width="100%">

<sub>The headline cards come live from <code>/analytics/summary</code>: 1,000 customers, 50,000 transactions, 2,330 benefit opportunities, and an average opportunity score of 11.54.</sub>

</div>

---

## How it works

```mermaid
flowchart LR
  subgraph Pipeline["Offline pipeline · python -m backend.…"]
    G["data_generator<br/>customers · transactions"] --> E["entitlement_engine<br/>card → benefits"]
    E --> U["utilization_engine<br/>spend vs annual limit"]
    U --> O["opportunity_engine<br/>score + priority"]
    O --> R["recommendation_engine<br/>nudge text"]
    G --> F["ml/feature_engineering<br/>+ create_risk_labels"]
    F --> T["ml/train_model<br/>XGBoost → .pkl"]
  end
  CSV[("data/*.csv")]
  BQ[("BigQuery<br/>optional mirror")]
  subgraph Serve["FastAPI · :8000"]
    API["customers · recommendations<br/>analytics · reports"]
    PDF["ReportLab PDFs"]
  end
  UI["React + Vite dashboard · :5173"]
  R --> CSV
  T --> API
  CSV --> API --> UI
  API --> PDF
  CSV -. "upload_to_bigquery" .-> BQ
```

- **Batch first, then serve.** Each engine is a small script that reads the previous step's CSV and writes its own, so you can inspect, rerun or swap out any step on its own. The API only reads the finished files and the saved model.
- **Simple, explainable scoring.** The opportunity score and its priority come from two lines of arithmetic, so every nudge can be traced back to a customer's spend and a benefit's limit.
- **BigQuery is a mirror, not a dependency.** `upload_to_bigquery.py` loads the customers, transactions and benefit catalog into the `benefit_iq` dataset. The API runs entirely from local CSVs, so you don't need a GCP account to try it.

### Card benefits modelled

| Card | Benefits (annual limit) |
|---|---|
| Gold | Dining Cashback (₹5,000) · Fuel Cashback (₹3,000) |
| Platinum | Travel Credit (₹20,000) · Airport Lounge (8 visits) |
| Reserve | Travel Credit (₹50,000) · Airport Lounge (unlimited) · Purchase Protection (₹1,00,000) |

## Quick start

You need Python 3.11+ and Node 20.19+. Run every Python command from the repo root, because the code uses paths like `data/customers.csv`.

**1. Backend**

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt reportlab matplotlib
uvicorn backend.main:app --reload
```

The API runs at <http://127.0.0.1:8000>, and you can try every endpoint at <http://127.0.0.1:8000/docs>.

> [!NOTE]
> `reportlab` and `matplotlib` are used by the PDF reports but aren't in `requirements.txt` yet. That's why the install line adds them.

**2. Frontend**

```bash
cd frontend
npm install
npm run dev
```

Open <http://localhost:5173>. Search for a customer by ID (1–1000), then open **Benefits**, **AI Insights** or **Settings → Download report**.

**3. Rebuild the data and model (optional)**

The CSVs and trained model are committed, so you only need this to regenerate them. The generator isn't seeded, so each run produces a new dataset.

```bash
python -m backend.services.data_generator
python -m backend.services.entitlement_engine
python -m backend.services.utilization_engine
python -m backend.services.opportunity_engine
python -m backend.services.recommendation_engine
python -m backend.ml.feature_engineering
python -m backend.ml.create_risk_labels
python -m backend.ml.train_model
```

**4. BigQuery (optional)**

Put a service-account key at `backend/service-account.json` (it's git-ignored), set `PROJECT_ID` in `backend/config.py`, then run:

```bash
python -m backend.services.bigquery_service      # test the connection
python -m backend.services.upload_to_bigquery    # load the CSVs
```

## API

| Method | Endpoint | Returns |
|---|---|---|
| `GET` | `/` | Health message |
| `GET` | `/customers/` | All customers |
| `GET` | `/customers/{id}` | One customer profile |
| `GET` | `/recommendations/` | All 2,330 nudges |
| `GET` | `/analytics/summary` | Customer, transaction and opportunity counts, plus the average opportunity score |
| `GET` | `/analytics/predict/{id}` | `{"customer_id": 6, "risk": "Critical", "probability": 0.9983}` |
| `GET` | `/analytics/charts` | Data for the dashboard charts |
| `GET` | `/reports/pdf` | Portfolio analytics PDF |
| `GET` | `/reports/customer/{id}` | Per-customer PDF |

## Screens, demo and sample reports

| Analytics | Customer insights |
|---|---|
| ![Analytics dashboard](screenshots/02-analytics-dashboard.png) | ![Customer insights](screenshots/03-customer-insights.png) |
| **Benefits** | **AI insights** |
| ![Benefits overview](screenshots/04-benefits-overview.png) | ![AI insights](screenshots/05-ai-insights.png) |

- **Walkthrough video:** [`demo/benefitiq-project-demo.mp4`](demo/benefitiq-project-demo.mp4) (52 MB; GitHub may offer it as a download instead of playing it).
- **Sample customer reports**, one per risk level: [low](sample-reports/Customer_499-low-risk-report.pdf) · [medium](sample-reports/Customer_1000-medium-risk-report.pdf) · [high](sample-reports/Customer_677-high-risk-report.pdf) · [critical](sample-reports/Customer_6-critical-risk-report.pdf).

## Status and known limits

| Area | Status |
|---|---|
| Data pipeline, scoring, nudges | Working. Every API endpoint returns data and both PDF types generate |
| Frontend build | `vite build` passes, with a warning about bundle size. `eslint` reports 2 errors |
| Dashboard summary cards, customer search, prediction, PDF download | Use live API data |
| Dashboard charts, "AI Insights" panel, Benefits page KPIs | **Placeholder values:** `/analytics/charts` returns fixed numbers, the insights panel is static text, and the Benefits page derives its figures from the customer ID instead of from `opportunity_scores.csv` |
| Risk model | **A pipeline demo, not yet predictive.** The labels are spend percentiles (top 10% = Critical, the next 15% = High, the next 25% = Medium, the rest = Low), and `total_spend` is also an input feature. The model therefore relearns that threshold, which is why test accuracy is 100% |
| Two meanings of "risk" | The API's risk comes from the model. The per-customer PDF's risk comes from the customer's highest opportunity score. The two can disagree for the same customer |
| Utilization proxy | Category spend stands in for benefit usage. Visit-based benefits (lounges) are compared against rupee spend, so they always show as fully used |
| Tests | None yet |

## What's next

1. **Make the model predict something you can't simply look up.** Train it on an outcome such as "opportunity score ≥ 50 next quarter", drop `total_spend` from the features, split the data by time, and report precision and recall per class.
2. **Wire the placeholder screens to real data.** Build the charts and Benefits KPIs from `opportunity_scores.csv`, and generate the insight bullets from the data instead of fixed text.
3. **Use one definition of risk** across the API, the UI and the PDFs.
4. **Make the backend easier to rely on.** Return `404` for unknown customers (today the API returns `200` with a message, and the PDF endpoint errors with a `500`), add `reportlab` and `matplotlib` to `requirements.txt`, seed the generator so results can be reproduced, and add pytest coverage for each engine.
5. **Clean up the repo.** Delete the empty placeholder files (`backend/benefit_engine.py`, `nudge_engine.py`, the duplicate `data_generator.py` and `utilization_engine.py`, and `dashboard/app.py`) and rename `utils/_init_.py` to `__init__.py`.

## Repository layout

```text
backend/
  main.py                FastAPI app, CORS, router registration
  api/                   customers · recommendations · analytics · reports
  services/              Pipeline engines (generate → entitle → utilize → score → recommend) and BigQuery upload
  ml/                    Feature engineering, labels, training, prediction, saved .pkl model and encoders
  reports/               ReportLab PDF builders (portfolio and per-customer)
  config.py              BigQuery client (only for the optional upload)
frontend/                React 19 + Vite dashboard (Recharts, MUI)
  src/pages/             Dashboard · Customers · Benefits · AI Insights · Settings
  src/components/        Charts, cards, customer search, sidebar
  src/api/api.js         API client (base URL http://127.0.0.1:8000)
data/                    Generated CSVs (customers, transactions, entitlements, utilization, scores, nudges, ML dataset)
sample-reports/          Example per-customer PDFs
screenshots/ · demo/     UI captures and walkthrough video
```

## Author

Built by **Sinchana Shekhar** ([@SINCHANA-2986](https://github.com/SINCHANA-2986)).

Issues and pull requests are welcome.

## License

No license has been chosen yet, so please ask the author before reusing the code.
