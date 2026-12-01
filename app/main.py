"""Minimal FastAPI app for diff2test demonstration."""

from fastapi import FastAPI

app = FastAPI(title="diff2test-demo")


@app.get("/health")
def health() -> dict[str, str]:
    """Return service health status."""
    return {"status": "ok"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None) -> dict[str, object]:
    """Return an item payload by ID."""
    return {"item_id": item_id, "q": q}
