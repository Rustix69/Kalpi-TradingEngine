from enum import Enum
from typing import Dict, List, Optional

from pydantic import BaseModel, Field, PositiveInt, field_validator


class BrokerName(str, Enum):
    ZERODHA = "zerodha"
    FYERS = "fyers"
    ANGELONE = "angelone"
    GROWW = "groww"
    UPSTOX = "upstox"


class TradeAction(str, Enum):
    BUY = "BUY"
    SELL = "SELL"
    REBALANCE = "REBALANCE"


class TradeInstruction(BaseModel):
    symbol: str = Field(min_length=1, max_length=32)
    quantity: PositiveInt
    action: TradeAction
    product_type: str = Field(default="CNC", min_length=1, max_length=16)
    exchange: str = Field(default="NSE", min_length=1, max_length=8)
    order_type: str = Field(default="MARKET", min_length=1, max_length=16)
    price: Optional[float] = None

    @field_validator("symbol")
    @classmethod
    def normalize_symbol(cls, value: str) -> str:
        return value.strip().upper()


class ExecutionRequest(BaseModel):
    broker: BrokerName
    credentials: Dict[str, str] = Field(min_length=1)
    orders: List[TradeInstruction] = Field(min_length=1)


class OrderExecutionResult(BaseModel):
    symbol: str
    action: TradeAction
    quantity: int
    status: str
    broker_order_id: Optional[str] = None
    message: str


class ExecutionSummary(BaseModel):
    overall_status: str
    broker: BrokerName
    total_orders: int
    successful_orders: int
    failed_orders: int
    results: List[OrderExecutionResult]
