from datetime import date
from decimal import Decimal

from sqlalchemy import Date, Index, Numeric, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class ExchangeRate(Base):
    __tablename__ = "exchange_rates"

    exchange_rate_sk: Mapped[str] = mapped_column(String(64), primary_key=True)
    currency: Mapped[str] = mapped_column(String(64), index=True)
    date: Mapped[date] = mapped_column(Date, index=True)
    currency_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    rate: Mapped[Decimal] = mapped_column(Numeric(30, 10), nullable=False)

    __table_args__ = (Index("ix_exchange_rates_currency_date", "currency", "date"),)
