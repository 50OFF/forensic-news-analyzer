from fastapi import FastAPI

from app.schemas import NewsBatch

app = FastAPI(
    title="Forensic News Analyzer",
    description="PoC service for company news clustering and sentiment ranking",
    version="0.1.0",
)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/news")
def upload_news(batch: NewsBatch) -> dict[str, int]:
    return {"received": len(batch.items)}