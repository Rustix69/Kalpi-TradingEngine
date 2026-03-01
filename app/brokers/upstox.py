from datetime import datetime
from typing import Dict
from uuid import uuid4

from app.brokers.base import BrokerAdapter
from app.models.trade import TradeInstruction
from app.utils.exceptions import BrokerAuthenticationError, BrokerOrderError


class UpstoxBrokerAdapter(BrokerAdapter):
    broker_name = "upstox"

    def authenticate(self, credentials: Dict[str, str]) -> None:
        required_keys = {"api_key", "access_token", "user_id"}
        if not required_keys.issubset(credentials):
            missing = ", ".join(sorted(required_keys - set(credentials)))
            raise BrokerAuthenticationError(f"Upstox authentication failed. Missing fields: {missing}")
        if not credentials["access_token"].startswith("up_"):
            raise BrokerAuthenticationError("Upstox authentication failed. Invalid access token format.")
        self.authenticated = True

    def place_order(self, order: TradeInstruction) -> Dict[str, str]:
        if not self.authenticated:
            raise BrokerOrderError("Upstox order placement failed. Adapter is not authenticated.")
        if order.action.value == "REBALANCE" and order.quantity > 75000:
            raise BrokerOrderError("Upstox rejected order: rebalance quantity exceeds threshold.")
        broker_order_id = f"UP-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}-{uuid4().hex[:8].upper()}"
        return {"broker_order_id": broker_order_id, "message": "Order accepted by Upstox mock OMS."}
