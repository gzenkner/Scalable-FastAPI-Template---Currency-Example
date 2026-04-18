# Currency API (Demo)

FastAPI service for currency conversion using USD-baseline historical data.

## Endpoints

![Currency API Diagram](docs/assets/api_front_page.png)

- `GET /api/v1/currencies`
  - Returns available currencies plus dataset metadata (`total_records`, `min_date`, `max_date`, `missing_records`, etc.).
- `GET /api/v1/rates/latest?target_currency=EUR&base_currency=USD`
  - Returns latest converted rate.
- `GET /api/v1/rates/historical?target_currency=EUR&base_currency=USD&date_from=2026-01-01&date_to=2026-04-01`
  - Returns a continuous daily series with forward-fill.
  - Response includes `forward_filled: true|false` per row.

## Notes

- Source data is USD-based; non-USD pairs are derived from available dataset rates.
- Historical output starts at the earliest real date available for the requested pair.
- `date_from` and `date_to` are required on the historical endpoint.

## Run Locally

```bash
uv run pytest -q
uv run uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Docs:
- `http://localhost:8000/docs`
- `http://localhost:8000/redoc`

## Run with Docker

```bash
docker compose up --build -d
```

## Before Public Push

- Do not commit `.env`.
- Do not commit local DB files (`currency.db`, `test.db`).
- Remove local artifacts like `.DS_Store` and `__pycache__/`.
- Keep real credentials only in GitHub/GCP secret stores.
