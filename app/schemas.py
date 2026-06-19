from pydantic import BaseModel, Field


class RawNewsItem(BaseModel):
    id: int = Field(gt=0)
    title: str = Field(min_length=1)
    text: str = Field(min_length=1)


class NewsBatch(BaseModel):
    items: list[RawNewsItem]


class ExtractedAttributes(BaseModel):
    company: str | None = None
    location: str | None = None
    industry: str | None = None


class EnrichedNewsItem(RawNewsItem):
    attributes: ExtractedAttributes
    