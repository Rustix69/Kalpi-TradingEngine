import json
from datetime import datetime, timezone

from app.models.trade import ExecutionSummary


class ExecutionNotifier:
    def notify(self, summary: ExecutionSummary) -> None:
        payload = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "broker": summary.broker.value,
            "overall_status": summary.overall_status,
            "total_orders": summary.total_orders,
            "successful_orders": summary.successful_orders,
            "failed_orders": summary.failed_orders,
        }
        print(json.dumps(payload))
