from datetime import datetime
from typing import Dict
from uuid import uuid4

from app.brokers.base import BrokerAdapter
from app.models.trade import TradeInstruction
from app.utils.exceptions import BrokerAuthenticationError, BrokerOrderError


class GrowwBrokerAdapter(BrokerAdapter):
    broker_name = "groww"

    def authenticate(self, credentials: Dict[str, str]) -> None:
        required_keys = {"client_id", "session_token", "mobile"}
        if not required_keys.issubset(credentials):
            missing = ", ".join(sorted(required_keys - set(credentials)))
            raise BrokerAuthenticationError(f"Groww authentication failed. Missing fields: {missing}")
        if not credentials["mobile"].isdigit() or len(credentials["mobile"]) != 10:
            raise BrokerAuthenticationError("Groww authentication failed. Invalid mobile number.")
        self.authenticated = True

    def place_order(self, order: TradeInstruction) -> Dict[str, str]:
        if not self.authenticated:
            raise BrokerOrderError("Groww order placement failed. Adapter is not authenticated.")
        if order.symbol.startswith("PENNY"):
            raise BrokerOrderError("Groww rejected order: blocked high-volatility symbol.")
        broker_order_id = f"GR-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}-{uuid4().hex[:8].upper()}"
        return {"broker_order_id": broker_order_id, "message": "Order accepted by Groww mock OMS."}
