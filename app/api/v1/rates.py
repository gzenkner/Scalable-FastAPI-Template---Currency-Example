from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.rates import (
    ConvertedRateQueryResult,
    ConvertedRateRead,
    CurrencyRead,
    CurrencyQueryResult,
)
from app.services.rates_service import RatesService

router = APIRouter(tags=["rates"])


def get_rates_service(db: Session = Depends(get_db)) -> RatesService:
    return RatesService(db=db)


@router.get("/rates/latest", response_model=ConvertedRateRead)
def latest_converted_rate(
    target_currency: str = Query(...),
    base_currency: str = Query("USD"),
    service: RatesService = Depends(get_rates_service),
):
    item = service.latest_converted_rate(
        target_currency=target_currency,
        base_currency=base_currency,
    )
    if not item:
        raise HTTPException(status_code=404, detail="Currency pair not found")
    return ConvertedRateRead.model_validate(item)


@router.get("/rates/historical", response_model=ConvertedRateQueryResult)
def historical_converted_rates(
    target_currency: str = Query(...),
    base_currency: str = Query("USD"),
    date_from: date = Query(...),
    date_to: date = Query(...),
    service: RatesService = Depends(get_rates_service),
):
    if date_from > date_to:
        raise HTTPException(status_code=400, detail="date_from must be <= date_to")
    items = service.historical_converted_rates(
        target_currency=target_currency,
        base_currency=base_currency,
        date_from=date_from,
        date_to=date_to,
    )
    normalized = [ConvertedRateRead.model_validate(item) for item in items]
    return ConvertedRateQueryResult(count=len(normalized), items=normalized)


@router.get("/currencies", response_model=CurrencyQueryResult)
def list_currencies(service: RatesService = Depends(get_rates_service)):
    items = service.list_currencies()
    metadata = service.dataset_metadata()
    normalized = [CurrencyRead.model_validate(item) for item in items]
    return CurrencyQueryResult(
        count=len(normalized),
        items=normalized,
        metadata=metadata,
    )
