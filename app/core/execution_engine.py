import importlib
import pkgutil
from typing import Type

from app.brokers.base import BrokerAdapter
from app.models.trade import ExecutionRequest, ExecutionSummary, OrderExecutionResult
from app.utils.exceptions import BrokerOrderError, UnsupportedBrokerError


class ExecutionEngine:
    def _load_broker_modules(self) -> None:
        package = importlib.import_module("app.brokers")
        for _, module_name, is_pkg in pkgutil.iter_modules(package.__path__):
            if is_pkg or module_name in {"base"}:
                continue
            importlib.import_module(f"app.brokers.{module_name}")

    def _resolve_broker_adapter(self, broker_name: str) -> Type[BrokerAdapter]:
        self._load_broker_modules()
        broker_registry = BrokerAdapter.get_registered_brokers()
        adapter_class = broker_registry.get(broker_name.lower())
        if adapter_class is None:
            supported = ", ".join(sorted(broker_registry.keys()))
            raise UnsupportedBrokerError(f"Unsupported broker: {broker_name}. Supported brokers: {supported}")
        return adapter_class

    def execute(self, payload: ExecutionRequest) -> ExecutionSummary:
        adapter_class = self._resolve_broker_adapter(payload.broker.value)
        adapter = adapter_class()
        adapter.authenticate(payload.credentials)

        results: list[OrderExecutionResult] = []
        success_count = 0

        for order in payload.orders:
            try:
                broker_response = adapter.place_order(order)
                results.append(
                    OrderExecutionResult(
                        symbol=order.symbol,
                        action=order.action,
                        quantity=order.quantity,
                        status="success",
                        broker_order_id=broker_response.get("broker_order_id"),
                        message=broker_response.get("message", "Order executed successfully."),
                    )
                )
                success_count += 1
            except BrokerOrderError as exc:
                results.append(
                    OrderExecutionResult(
                        symbol=order.symbol,
                        action=order.action,
                        quantity=order.quantity,
                        status="failed",
                        message=exc.message,
                    )
                )

        total_orders = len(payload.orders)
        failed_orders = total_orders - success_count
        if success_count == total_orders:
            overall_status = "success"
        elif success_count == 0:
            overall_status = "failed"
        else:
            overall_status = "partial_success"

        return ExecutionSummary(
            overall_status=overall_status,
            broker=payload.broker,
            total_orders=total_orders,
            successful_orders=success_count,
            failed_orders=failed_orders,
            results=results,
        )
