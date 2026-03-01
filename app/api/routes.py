from fastapi import APIRouter, HTTPException, status

from app.core.execution_engine import ExecutionEngine
from app.models.trade import ExecutionRequest, ExecutionSummary
from app.services.notifier import ExecutionNotifier
from app.utils.exceptions import BrokerAuthenticationError, UnsupportedBrokerError

router = APIRouter(prefix="/api/v1", tags=["execution"])


@router.post("/execute", response_model=ExecutionSummary)
def execute_portfolio(payload: ExecutionRequest) -> ExecutionSummary:
    engine = ExecutionEngine()
    notifier = ExecutionNotifier()
    try:
        summary = engine.execute(payload)
        notifier.notify(summary)
        return summary
    except UnsupportedBrokerError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=exc.message) from exc
    except BrokerAuthenticationError as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=exc.message) from exc
