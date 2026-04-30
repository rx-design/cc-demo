from fastapi import FastAPI, Query, HTTPException
from pydantic import BaseModel
import openfoodfacts

app = FastAPI(
    title="Food Search API",
    description="Search Open Food Facts by free text",
    version="1.0.0",
)

# NOTE: a real User-Agent is required by Open Food Facts
off_api = openfoodfacts.API(user_agent="ClaudeCodeWorkshop/1.0")


class Product(BaseModel):
    code: str | None = None
    name: str | None = None
    brands: str | None = None
    nutriscore: str | None = None
    energy_kcal: float | None = None
    image_url: str | None = None


class SearchResponse(BaseModel):
    query: str
    count: int
    page: int
    products: list[Product]


def parse_product(raw: dict) -> Product:
    nutriments = raw.get("nutriments", {})
    return Product(
        code=raw.get("code"),
        name=raw.get("product_name") or raw.get("product_name_en"),
        brands=raw.get("brands"),
        nutriscore=raw.get("nutriscore_grade"),
        energy_kcal=nutriments.get("energy-kcal_100g"),
        image_url=raw.get("image_front_small_url"),
    )


@app.get("/search", response_model=SearchResponse)
def search_products(
    q: str = Query(..., description="Free-text search query, e.g. 'oat milk'"),
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(10, ge=1, le=50, description="Results per page"),
):
    """Search Open Food Facts by free text and return clean product data."""
    result = off_api.product.text_search(q, page=page, page_size=page_size)
    if result is None:
        raise HTTPException(status_code=502, detail="Open Food Facts returned no response")

    products = [parse_product(p) for p in result.get("products", [])]
    return SearchResponse(
        query=q,
        count=result.get("count", 0),
        page=result.get("page", page),
        products=products,
    )


@app.get("/product/{barcode}", response_model=Product)
def get_product(barcode: str):
    """Look up a single product by barcode."""
    raw = off_api.product.get(barcode, fields=["code", "product_name", "brands",
                                                "nutriscore_grade", "nutriments",
                                                "image_front_small_url"])
    if not raw:
        raise HTTPException(status_code=404, detail="Product not found")
    return parse_product(raw)


@app.get("/health")
def health():
    return {"status": "ok"}
