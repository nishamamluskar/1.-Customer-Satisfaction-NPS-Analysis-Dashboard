# Customer Satisfaction & NPS Analysis Dashboard

An interactive Streamlit dashboard that shows how customers feel, where scores are weakest and what unhappy customers mention.

## Business questions
- What are our NPS and CSAT, and how are they trending?
- Which regions, products, segments and channels need attention?
- Does slower issue resolution go with lower scores?
- What do detractors talk about?

## Sample results (synthetic data)
- Overall NPS is -19.3 (±2.8) and CSAT is 61.0%.
- Lowest-scoring region: East (NPS -30.6). Highest-scoring product: Premium (NPS -4.6).
- NPS is -4.9 for resolutions within 24 hours and -53.1 beyond that.

## Features
- Filters for segment, region, channel and product
- NPS with a 95% margin of error, CSAT, response count and median resolution time
- Promoter, passive and detractor mix, monthly trend and detractor themes
- Segment comparison table, CSV upload and filtered CSV download

## Quick start
Requires Python 3.10+.
```bash
git clone https://github.com/<your-username>/nps-dashboard.git
cd nps-dashboard
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m streamlit run app.py
```
Run the tests with `python -m pytest -q`. Regenerate the sample CSV with `python src/generate_data.py`.

## Project structure
```
app.py                     Dashboard
src/generate_data.py       Synthetic data generator
src/metrics.py             NPS, CSAT, trend and theme logic
sql/analysis_queries.sql   SQLite analysis queries
data/survey_responses.csv  3,000 sample responses
tests/test_metrics.py      Unit tests
.github/workflows/ci.yml   Tests on every push and pull request
```

## Metric definitions
| Metric | Definition |
|---|---|
| NPS | % promoters (9–10) minus % detractors (0–6); passives are 7–8 |
| CSAT | % of ratings that are 4 or 5 on a 1–5 scale |
| Margin of error | 1.96 × √((p + d − (p − d)²) / n) × 100, where p and d are the promoter and detractor shares |

## Data dictionary
| Column | Meaning |
|---|---|
| response_id, customer_id | Identifiers |
| response_date | Survey date (YYYY-MM-DD) |
| segment, region, channel, product | Filter dimensions |
| resolution_hours | Hours taken to resolve the issue |
| nps_score | 0–10 |
| csat_score | 1–5 |
| comment | Free-text feedback |

Uploaded files need every column except the two identifiers.

## Deploy
Push to GitHub, then create an app on Streamlit Community Cloud pointing at `app.py`.

## Limitations
- The data is **synthetic**. Effects of resolution time, region and product were built into the generator, so they are not real findings.
- Theme detection is English keyword matching tuned to the sample comments.
- Associations in survey data do not prove cause, and small groups have wide margins.

## Next steps
Weight responses by customer base, track response rate, and replace keyword themes with a text classification model.

## License
MIT. Add your name in `LICENSE`.
