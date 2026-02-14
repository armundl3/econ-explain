"""FastAPI app scaffold for local development."""

from fastapi import FastAPI

app = FastAPI(title="Economy Copilot API", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    """Simple health probe for local and CI smoke checks."""
    return {"status": "ok"}
