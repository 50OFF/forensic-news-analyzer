from app.schemas import RawNewsItem


NEGATIVE_WORDS = {
    "убыток",
    "убытки",
    "штраф",
    "санкции",
    "санкция",
    "расследование",
    "обыск",
    "арест",
    "банкротство",
    "долг",
    "долги",
    "суд",
    "иск",
    "падение",
    "снижение",
    "кризис",
    "нарушение",
    "мошенничество",
}

POSITIVE_WORDS = {
    "рост",
    "прибыль",
    "выручка",
    "инвестиции",
    "расширение",
    "запуск",
    "развитие",
    "партнерство",
    "контракт",
    "успех",
    "увеличение",
    "улучшение",
}


def calculate_sentiment_score(news: RawNewsItem) -> float:
    text = f"{news.title} {news.text}".lower()

    positive_count = sum(1 for word in POSITIVE_WORDS if word in text)
    negative_count = sum(1 for word in NEGATIVE_WORDS if word in text)

    total = positive_count + negative_count

    if total == 0:
        return 0.0

    score = (positive_count - negative_count) / total

    return round(score, 2)


def get_sentiment_label(score: float) -> str:
    if score > 0.2:
        return "positive"

    if score < -0.2:
        return "negative"

    return "neutral"


def rank_news_sentiment(news_items: list[RawNewsItem]) -> list[dict]:
    result = []

    for news in news_items:
        score = calculate_sentiment_score(news)

        result.append(
            {
                "news_id": news.id,
                "sentiment_score": score,
                "sentiment": get_sentiment_label(score),
            }
        )

    return sorted(result, key=lambda item: item["sentiment_score"])
