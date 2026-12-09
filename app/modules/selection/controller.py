from app.core.transaction.manager import TransactionManager


class SelectionController:
    def __init__(self, transactions: TransactionManager) -> None:
        self.transactions = transactions

    def select(self, source: str) -> str:
        if source not in {"usb", "bluetooth", "scan"}:
            raise ValueError("Unsupported retrieval source.")
        self.transactions.create()
        return source
