"""Minimal FastAPI app for diff2test demonstration."""

from fastapi import FastAPI, HTTPException

from app.discounts import calculate_discount

app = FastAPI(title="diff2test-demo")


@app.get("/health")
def health() -> dict[str, str]:
    """Return service health status."""
    return {"status": "ok"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None) -> dict[str, object]:
    """Return an item payload by ID."""
    return {"item_id": item_id, "q": q}


@app.get("/discounts/apply")
def apply_discount(price: float, percent: float) -> dict[str, float]:
    """Apply a percentage discount to a price."""
    try:
        final_price = calculate_discount(price, percent)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"price": price, "percent": percent, "final_price": final_price}
