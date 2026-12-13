from datetime import datetime, timezone
from typing import Literal
from pydantic import BaseModel, Field, field_validator

Category = Literal["mobility", "commerce", "media", "wellness", "education"]

class ProductIn(BaseModel):
    pseudonym_id: str = Field(pattern=r"^[A-Za-z0-9_-]{8,64}$")
    region: str = Field(min_length=2, max_length=32)
    age_band: Literal["18-24", "25-34", "35-44", "45-54", "55+"]
    categories: list[Category] = Field(min_length=1, max_length=5)
    features: dict[str, float] = Field(min_length=1, max_length=64)
    updated_at: datetime
    consent: bool
    quality_claim: float = Field(ge=0, le=1)

    @field_validator("features")
    @classmethod
    def finite_bounded(cls, value):
        for key, number in value.items():
            if not key.replace("_", "").isalnum() or not -1_000 <= number <= 1_000:
                raise ValueError("Feature names or values are invalid")
        return value

class Product(ProductIn):
    quality_score: float

class MatchRequest(BaseModel):
    region: str | None = Field(default=None, max_length=32)
    age_bands: list[str] = Field(default_factory=list, max_length=5)
    categories: list[Category] = Field(min_length=1, max_length=5)
    quantity: int = Field(ge=1, le=1000)
    minimum_quality: float = Field(default=0, ge=0, le=1)

class MatchResult(BaseModel):
    products: list[Product]
    total_candidates: int

class AuditResult(BaseModel):
    pseudonym_id: str
    completeness: float
    freshness: float
    consistency: float
    score: float
    reasons: list[str]

class Rating(BaseModel):
    miner_id: str = Field(min_length=1, max_length=64)
    value: float = Field(ge=0, le=1)

class ScoreRequest(BaseModel):
    miner_id: str = Field(min_length=1, max_length=64)
    samples: list[Product] = Field(min_length=1, max_length=100)
    buyer_ratings: list[float] = Field(default_factory=list, max_length=100)
