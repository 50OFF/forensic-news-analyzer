from collections import defaultdict

from app.schemas import NewsItem


def cluster_news(news_items: list[NewsItem]) -> list[dict]:
    clusters = defaultdict(list)

    for news in news_items:
        cluster_key = (
            news.company.lower(),
            news.location.lower(),
            news.industry.lower(),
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
