from datetime import datetime
from typing import Dict
from uuid import uuid4

from app.brokers.base import BrokerAdapter
from app.models.trade import TradeInstruction
from app.utils.exceptions import BrokerAuthenticationError, BrokerOrderError


class ZerodhaBrokerAdapter(BrokerAdapter):
    broker_name = "zerodha"

    def authenticate(self, credentials: Dict[str, str]) -> None:
        required_keys = {"api_key", "access_token", "client_id"}
        if not required_keys.issubset(credentials):
            missing = ", ".join(sorted(required_keys - set(credentials)))
            raise BrokerAuthenticationError(f"Zerodha authentication failed. Missing fields: {missing}")
        if not credentials["access_token"].startswith("zt_"):
            raise BrokerAuthenticationError("Zerodha authentication failed. Invalid access token format.")
        self.authenticated = True

    def place_order(self, order: TradeInstruction) -> Dict[str, str]:
        if not self.authenticated:
            raise BrokerOrderError("Zerodha order placement failed. Adapter is not authenticated.")
        if order.quantity > 50000:
            raise BrokerOrderError("Zerodha rejected order: quantity exceeds allowed threshold.")
        broker_order_id = f"ZD-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}-{uuid4().hex[:8].upper()}"
        return {"broker_order_id": broker_order_id, "message": "Order accepted by Zerodha mock OMS."}
