"""One seat. Each method is one simulated atomic event, with no persistence."""


class Desk:
    def __init__(self):
        self.active: int | None = None
        self.buyers: dict[int, str] = {}
        self.receipts: dict[int, tuple[int, str]] = {}
        self.tickets: list[tuple[int, str]] = []

    def hold(self, key: int, buyer: str) -> bool:
        if self.active is not None or key in self.buyers:
            return False
        self.buyers[key] = buyer
        self.active = key
        return True

    def confirm(self, key: int, buyer: str) -> tuple[int, str]:
        if self.buyers.get(key) != buyer:
            raise ValueError("Unknown reservation or changed buyer")
        if key in self.receipts:
            # A historical receipt confers no right to reopen a canceled sale.
            return self.receipts[key]
        if self.active != key:
            raise ValueError("Hold expired")
        receipt = (key, buyer)
        self.tickets.append(receipt)
        self.receipts[key] = receipt
        return receipt

    def expire(self, key: int) -> bool:
        if self.active != key or key in self.receipts:
            return False
        self.active = None
        return True

    def cancel(self, key: int) -> bool:
        if self.active != key or key not in self.receipts:
            return False
        self.active = None
        return True
