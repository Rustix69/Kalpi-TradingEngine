from datetime import datetime
from typing import Dict
from uuid import uuid4

from app.brokers.base import BrokerAdapter
from app.models.trade import TradeInstruction
from app.utils.exceptions import BrokerAuthenticationError, BrokerOrderError


class AngelOneBrokerAdapter(BrokerAdapter):
    broker_name = "angelone"

    def authenticate(self, credentials: Dict[str, str]) -> None:
        required_keys = {"api_key", "jwt_token", "client_code"}
        if not required_keys.issubset(credentials):
            missing = ", ".join(sorted(required_keys - set(credentials)))
            raise BrokerAuthenticationError(f"AngelOne authentication failed. Missing fields: {missing}")
        if len(credentials["jwt_token"]) < 12:
            raise BrokerAuthenticationError("AngelOne authentication failed. Invalid JWT token.")
        self.authenticated = True

    def place_order(self, order: TradeInstruction) -> Dict[str, str]:
        if not self.authenticated:
            raise BrokerOrderError("AngelOne order placement failed. Adapter is not authenticated.")
        if order.action.value == "SELL" and order.quantity > 20000:
            raise BrokerOrderError("AngelOne rejected order: sell quantity exceeds risk limit.")
        broker_order_id = f"AO-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}-{uuid4().hex[:8].upper()}"
        return {"broker_order_id": broker_order_id, "message": "Order accepted by AngelOne mock OMS."}
