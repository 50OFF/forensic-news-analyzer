from fastapi import FastAPI

app = FastAPI(
    title="Forensic News Analyzer",
    description="PoC service for company news clustering and sentiment ranking",
    version="0.1.0",
)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}