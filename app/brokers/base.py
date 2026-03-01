from abc import ABC, abstractmethod
from typing import ClassVar, Dict, Type

from app.models.trade import TradeInstruction


class BrokerAdapter(ABC):
    broker_name: ClassVar[str]
    _registry: ClassVar[Dict[str, Type["BrokerAdapter"]]] = {}

    def __init_subclass__(cls, **kwargs) -> None:
        super().__init_subclass__(**kwargs)
        broker_name = getattr(cls, "broker_name", "").strip().lower()
        if broker_name:
            BrokerAdapter._registry[broker_name] = cls

    def __init__(self) -> None:
        self.authenticated = False

    @classmethod
    def get_registered_brokers(cls) -> Dict[str, Type["BrokerAdapter"]]:
        return dict(cls._registry)

    @abstractmethod
    def authenticate(self, credentials: Dict[str, str]) -> None:
        raise NotImplementedError

    @abstractmethod
    def place_order(self, order: TradeInstruction) -> Dict[str, str]:
        raise NotImplementedError
