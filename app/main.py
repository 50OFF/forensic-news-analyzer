from fastapi import FastAPI

from app.clustering import cluster_news
from app.sentiment import rank_news_sentiment
from app.schemas import NewsBatch

app = FastAPI(
    title="Forensic News Analyzer",
    description="PoC service for company news clustering and sentiment ranking",
    version="0.1.0",
)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/cluster")
def cluster(batch: NewsBatch):
    return cluster_news(batch.items)


@app.post("/sentiment")
def sentiment(batch: NewsBatch):
    return rank_news_sentiment(batch.items)


@app.post("/analyze")
def analyze(batch: NewsBatch):
    return {
        "clusters": cluster_news(batch.items),
        "sentiment_ranking": rank_news_sentiment(batch.items),
    }
