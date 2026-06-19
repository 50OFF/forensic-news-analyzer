from pydantic import BaseModel, Field


class NewsItem(BaseModel):
    id: int = Field(gt=0)
    title: str = Field(min_length=1)
    text: str = Field(min_length=1)
    company: str = Field(min_length=1)
    location: str = Field(min_length=1)
    industry: str = Field(min_length=1)


class NewsBatch(BaseModel):
    items: list[NewsItem]
    