from datetime import datetime
from typing import Dict
from uuid import uuid4

from app.brokers.base import BrokerAdapter
from app.models.trade import TradeInstruction
from app.utils.exceptions import BrokerAuthenticationError, BrokerOrderError


class FyersBrokerAdapter(BrokerAdapter):
    broker_name = "fyers"

    def authenticate(self, credentials: Dict[str, str]) -> None:
        required_keys = {"app_id", "access_token", "pin"}
        if not required_keys.issubset(credentials):
            missing = ", ".join(sorted(required_keys - set(credentials)))
            raise BrokerAuthenticationError(f"Fyers authentication failed. Missing fields: {missing}")
        if not credentials["access_token"].startswith("fy_"):
            raise BrokerAuthenticationError("Fyers authentication failed. Invalid access token format.")
        self.authenticated = True

    def place_order(self, order: TradeInstruction) -> Dict[str, str]:
        if not self.authenticated:
            raise BrokerOrderError("Fyers order placement failed. Adapter is not authenticated.")
        if order.symbol.endswith("BE"):
            raise BrokerOrderError("Fyers rejected order: illiquid segment restriction.")
        broker_order_id = f"FY-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}-{uuid4().hex[:8].upper()}"
        return {"broker_order_id": broker_order_id, "message": "Order accepted by Fyers mock OMS."}
