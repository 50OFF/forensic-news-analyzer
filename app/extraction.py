from app.schemas import EnrichedNewsItem, ExtractedAttributes, RawNewsItem


COMPANY_PATTERNS = {
    "сбер": "Сбербанк",
    "яндекс": "Яндекс",
    "газпром": "Газпром",
    "лукойл": "Лукойл",
    "втб": "ВТБ",
    "норникел": "Норникель",
    "x5": "X5 Group",
    "магнит": "Магнит",
}


LOCATION_PATTERNS = {
    "москв": "Москва",
    "санкт-петербург": "Санкт-Петербург",
    "петербург": "Санкт-Петербург",
    "казан": "Казань",
    "новосибирск": "Новосибирск",
    "екатеринбург": "Екатеринбург",
    "нижн": "Нижний Новгород",
    "красноярск": "Красноярск",
    "тюмен": "Тюмень",
    "краснодар": "Краснодар",
}


INDUSTRY_PATTERNS = {
    "Банки": {
        "банк",
        "банков",
        "кредит",
        "ипотек",
        "вклад",
        "финанс",
        "платеж",
    },
    "IT": {
        "it",
        "технолог",
        "цифров",
        "сервис",
        "платформ",
        "приложен",
        "искусственн",
        "интеллект",
        "облач",
        "датацентр",
    },
    "Нефть и газ": {
        "нефт",
        "газ",
        "месторожд",
        "добыч",
        "нефтепереработ",
        "трубопровод",
        "топлив",
    },
    "Ритейл": {
        "магазин",
        "ритейл",
        "торгов",
        "постав",
        "продукт",
        "логист",
        "склад",
    },
    "Металлургия": {
        "металл",
        "никел",
        "мед",
        "руд",
        "горнодобы",
        "металлург",
    },
}


def extract_attributes(news: RawNewsItem) -> ExtractedAttributes:
    text = f"{news.title} {news.text}".lower()

    return ExtractedAttributes(
        company=extract_company(text),
        location=extract_location(text),
        industry=extract_industry(text),
    )


def extract_company(text: str) -> str | None:
    for pattern, company in COMPANY_PATTERNS.items():
        if pattern in text:
            return company

    return None


def extract_location(text: str) -> str | None:
    for pattern, location in LOCATION_PATTERNS.items():
        if pattern in text:
            return location

    return None


def extract_industry(text: str) -> str | None:
    scores = {}

    for industry, patterns in INDUSTRY_PATTERNS.items():
        score = sum(1 for pattern in patterns if pattern in text)

        if score > 0:
            scores[industry] = score

    if not scores:
        return None

    return max(scores, key=scores.get)


def enrich_news(news_items: list[RawNewsItem]) -> list[EnrichedNewsItem]:
    return [
        EnrichedNewsItem(
            id=news.id,
            title=news.title,
            text=news.text,
            attributes=extract_attributes(news),
        )
        for news in news_items
    ]
