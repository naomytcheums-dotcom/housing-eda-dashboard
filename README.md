# Housing EDA Dashboard

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat&logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat&logo=scikitlearn&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white)
![Chart.js](https://img.shields.io/badge/Chart.js-FF6384?style=flat&logo=chartdotjs&logoColor=white)
![Render](https://img.shields.io/badge/Render-46E3B7?style=flat&logo=render&logoColor=white)

An exploratory data analysis dashboard over a **real public dataset** — the California Housing dataset (1990 US Census, 20,640 block groups), not synthetic data. A FastAPI backend computes the statistics; a small static frontend (vanilla JS + Chart.js, no build step) renders them as an interactive dashboard.

![Dashboard screenshot](docs/screenshots/dashboard.jpeg)

## The dataset

California Housing, distributed via `scikit-learn.datasets.fetch_california_housing` — median house value per census block group, alongside median income, housing age, average rooms/bedrooms, population, and location (latitude/longitude). A well-known, respected dataset in the ML community, first published by Pace & Barry (1997) and derived from the 1990 US Census.

## What the dashboard shows

- **Feature summary** — mean, std, min, median, max for every numeric feature, computed on the fly
- **Distribution** — a histogram for any feature, bin count adjustable via the API
- **Relationship between two features** — a scatter plot for any pair (e.g. median income vs. median house value), sampled to 500 points for a responsive chart
- **Correlation matrix** — every feature against every other, color-coded from red (negative) to green (positive)

Everything on the page is driven by the backend's real computed statistics on the real dataset — nothing here is a static screenshot.

## Endpoints

- `GET /api/features` — list of available feature names
- `GET /api/summary` — per-feature mean/std/min/median/max
- `GET /api/correlation` — full correlation matrix
- `GET /api/histogram?feature=MedInc&bins=20` — binned histogram data for one feature
- `GET /api/scatter?x=MedInc&y=MedHouseVal&sample=500` — sampled point pairs for a scatter plot
- `GET /api/health` — `{"status": "ok"}`
- `GET /docs` — interactive Swagger UI for the API
- `GET /` — the dashboard itself

**Headers**: `X-API-Key` is required on the `/api/*` data endpoints only if `API_ACCESS_KEY` is set on the server; the dashboard page itself always stays public.

**Errors**: `422` for an unknown feature name.

## Tech stack

FastAPI, Pydantic, pandas, scikit-learn (dataset only, no model training here). Frontend: plain HTML/CSS/JS with Chart.js loaded from a CDN — no npm, no build step, no framework.

## Running locally

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8122
```

Then open `http://localhost:8122/` for the dashboard, or `http://localhost:8122/docs` for the API.

The dataset downloads once on first request (a small `.tgz` fetched by scikit-learn) and is cached locally afterward.

## Deploying

**Render:**
- New Web Service, root directory: repo root (no subfolder)
- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- Environment variables: `API_ACCESS_KEY` (optional), `CORS_ORIGINS`

No external API key, no LLM — this project runs entirely on public data and classic statistics.

## Status

This is an MVP built for portfolio purposes. The dataset is loaded once into memory at first request and held for the process lifetime — fine at this dataset's size (20,640 rows), but a much larger dataset would need a real query engine instead of an in-memory pandas DataFrame.
