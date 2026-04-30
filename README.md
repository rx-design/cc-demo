# Food Search API

FastAPI service wrapping the [Open Food Facts](https://world.openfoodfacts.org/) free-text search API.

## Setup

```bash
# Clone the project
git clone https://github.com/rx-design/cc-demo.git
cd cc-demo

# Create and activate virtual environment
python3.11 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn main:app --reload
```

Then open http://localhost:8000/docs for the interactive Swagger UI.

To deactivate the virtual environment when done:

```bash
deactivate
```

## Endpoints

- `GET /search?q=oat+milk` — free-text product search
- `GET /product/{barcode}` — look up a single product by barcode
- `GET /health` — health check

## Extension ideas

1. Add a `/search/vegan` endpoint that filters results to vegan products
2. Add pagination metadata (next/prev page URLs) to `SearchResponse`
3. Add a `min_nutriscore` query param (e.g. only return A or B rated products)
4. Cache repeated searches in a simple dict to avoid duplicate API calls
5. Add CORS middleware so a frontend can call this API
6. Write pytest tests for the `parse_product` helper function
