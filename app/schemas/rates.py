from datetime import date

from pydantic import BaseModel, ConfigDict


class ExchangeRateRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    exchange_rate_sk: str
    currency: str
    date: date
    currency_name: str | None
    rate: float


class ExchangeRateQueryResult(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    count: int
    items: list[ExchangeRateRead]


class CurrencyRead(BaseModel):
    currency: str
    currency_name: str | None


class DatasetMetadata(BaseModel):
    total_records: int
    min_date: date | None
    max_date: date | None
    number_of_currencies: int
    expected_daily_records: int
    missing_records: int


class CurrencyQueryResult(BaseModel):
    count: int
    items: list[CurrencyRead]
    metadata: DatasetMetadata


class ConvertedRateRead(BaseModel):
    base_currency: str
    target_currency: str
    date: date
    rate: float
    target_currency_name: str | None
    forward_filled: bool


class ConvertedRateQueryResult(BaseModel):
    count: int
    items: list[ConvertedRateRead]
