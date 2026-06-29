from fastapi import APIRouter
from loguru import logger

from app.models.tradingview import TradingViewSignal

router = APIRouter(
    prefix="/webhook",
    tags=["TradingView"],
)


@router.post("/")
async def tradingview_webhook(signal: TradingViewSignal):

    logger.info(f"Signal received : {signal.symbol}")

    logger.info(f"Action : {signal.action}")

    logger.info(f"Price : {signal.price}")

    logger.info(f"Qty : {signal.quantity}")

    return {
        "status": "accepted",
        "symbol": signal.symbol,
        "action": signal.action,
    }