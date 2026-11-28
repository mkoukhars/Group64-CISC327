# Inventory Management System (IMS)

A small Flask REST API for tracking products, suppliers, and stock transactions.
Data is stored **in memory** (plain Python objects, no database) and is reset
every time the app restarts — this project is meant to run before you've
covered databases.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

The API runs at `http://127.0.0.1:5000`.

## Web UI

Open `http://127.0.0.1:5000/` in a browser for a basic HTML front end (plain
forms and tables, no JavaScript) to add/delete products and suppliers, and
record stock transactions:

| Page | Path |
|---|---|
| Home | `/` |
| Products | `/ui/products` |
| Suppliers | `/ui/suppliers` |
| Transactions | `/ui/transactions` |

This UI is separate from the JSON API below — it's there so you can see the
app working without a REST client, and calls the same in-memory store.

## Entities

- **Product**: `id, name, sku, unit_price, quantity_on_hand`
- **Supplier**: `id, name, contact_email`
- **Transaction**: `id, product_id, supplier_id, type (IN/OUT), quantity, transaction_date`

## JSON API Endpoints

| Method | Path | Description |
|---|---|---|
| GET | `/products` | List all products |
| POST | `/products` | Create a product |
| GET | `/products/<id>` | Get one product |
| PUT | `/products/<id>` | Update a product |
| DELETE | `/products/<id>` | Delete a product |
| GET | `/products/<id>/stock-level` | Current quantity on hand |
| GET | `/suppliers` | List all suppliers |
| POST | `/suppliers` | Create a supplier |
| GET | `/suppliers/<id>` | Get one supplier |
| PUT | `/suppliers/<id>` | Update a supplier |
| DELETE | `/suppliers/<id>` | Delete a supplier |
| POST | `/transactions` | Record a stock movement (`product_id`, `type`: IN/OUT, `quantity`, optional `supplier_id`) |
| GET | `/transactions?product_id=&supplier_id=` | Look up transactions |
| GET | `/alerts?severity=` | List active low-stock alerts (products at or below `reorder_level`), most urgent first. `severity`: `low_stock` or `out_of_stock` |
| GET | `/alerts/<product_id>` | Get the active alert for one product (404 if it has none) |
| GET |    `/reports/bestsellers?days=30` | Returns products ranked by average units sold per day over the requested number of days. Defaults to 30 days. |
| GET |	/reports/bestsellers?days=30 | Returns products ranked by average units sold per day over the requested number of days. Defaults to 30 days. |

## Tests

```bash
pytest
```
## Prerequisites

- Python 3.12
- Docker Desktop (macOS/Windows) or Docker Engine (Linux)
- For E2E tests: `pip install pytest-playwright` and `python3 -m playwright install chromium`

## Run with Docker

Build the image (run from the folder containing the `Dockerfile`):

```
docker build -t cisc327-a4 .
```

Run the container (exposes port **5000**):

```
docker run --rm -p 5000:5000 cisc327-a4
```

Open http://localhost:5000/ui/products in a browser.

Stop the container with Ctrl+C in its terminal, or from another terminal:

```
docker ps
docker stop <container id>
```

> **Note:** the app stores data in memory. All products, suppliers and
> transactions are lost when the container stops.

## Run the end-to-end tests

1. Start the app in one terminal, either locally (`python3 run.py`) or in Docker (command above). Only one can use port 5000 at a time.
2. In a second terminal, from the project root:

```
python3 -m pytest tests/e2e -v --headed
```

The same tests run against the local server and the container, because both listen on `http://localhost:5000`.