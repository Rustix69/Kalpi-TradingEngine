class ExecutionEngineError(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class UnsupportedBrokerError(ExecutionEngineError):
    pass


class BrokerAuthenticationError(ExecutionEngineError):
    pass


class BrokerOrderError(ExecutionEngineError):
    pass
