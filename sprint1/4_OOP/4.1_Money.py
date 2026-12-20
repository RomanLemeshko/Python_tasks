from decimal import Decimal
from dataclasses import dataclass

# Вариант 1
class Money:

    __slots__ = ("_amount", "_currency")

    def __init__(self, amount: Decimal, currency: str) -> None:
        self._amount = amount
        self._currency = currency
        
    @property
    def amount(self) -> Decimal:
        return self._amount

    @property
    def currency(self) -> str:
        return self._currency


    def __repr__(self) -> str:
        return f"Money(amount={self.amount!r}, currency={self.currency!r})"
    
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Money):
            return NotImplemented
        return self.amount == other.amount and self.currency == other.currency
    
    def __hash__(self) -> int:
        return hash((self.amount, self.currency))
    
    def __add__(self, other: "Money") -> "Money":
        if self.currency != other.currency:
            raise ValueError("Валюты должны совпадать")
        return Money(self.amount + other.amount, self.currency)
    

assert Money(Decimal("10.10"), "RUB") + Money(Decimal("5"), "RUB") == Money(Decimal("15.10"), "RUB")
assert len({Money(Decimal("1"), "RUB"), Money(Decimal("1"), "RUB")}) == 1


# Вариант 2
@dataclass(frozen=True)
class Money_2:
    amount: Decimal
    currency: str

    def __add__(self, other: "Money_2") -> "Money_2":
        if self.currency != other.currency:
            raise ValueError("Валюты должны совпадать")
        return Money_2(self.amount + other.amount, self.currency)



assert Money_2(Decimal("10.10"), "RUB") + Money_2(Decimal("5"), "RUB") == Money_2(Decimal("15.10"), "RUB")
assert len({Money_2(Decimal("1"), "RUB"), Money_2(Decimal("1"), "RUB")}) == 1