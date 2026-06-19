from collections import defaultdict

from app.extraction import enrich_news
from app.schemas import RawNewsItem


UNKNOWN_VALUE = "unknown"


def cluster_news(news_items: list[RawNewsItem]) -> list[dict]:
    enriched_news = enrich_news(news_items)
    clusters = defaultdict(list)

    for news in enriched_news:
        cluster_key = (
            news.attributes.company or UNKNOWN_VALUE,
            news.attributes.location or UNKNOWN_VALUE,
            news.attributes.industry or UNKNOWN_VALUE,
        )

        clusters[cluster_key].append(news.id)

    result = []

    for (company, location, industry), news_ids in clusters.items():
        result.append(
            {
                "company": company,
                "location": location,
                "industry": industry,
                "news_ids": news_ids,
            }
        )

    return result
