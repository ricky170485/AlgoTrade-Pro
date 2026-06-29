from typing import Literal

from pydantic import BaseModel, Field


class TradingViewSignal(BaseModel):
    secret: str = Field(...)

    symbol: str

    exchange: str

    action: Literal["BUY", "SELL"]

    price: float

    quantity: int

    strategy: str

    timeframe: str

    timestamp: str