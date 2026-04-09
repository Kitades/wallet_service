"""
    "operation_type": "DEPOSIT" or "WITHDRAW",
    "amount": 1000
"""
from enum import Enum

from _decimal import Decimal
from pydantic import BaseModel, Field, UUID4


class OperationType(str, Enum):
    DEPOSIT = "DEPOSIT"
    WITHDRAW = "WITHDRAW"


class WalletOperation(BaseModel):
    operation_type: OperationType
    amount: Decimal = Field(..., decimal_places=1)


class WalletResponse(BaseModel):
    id: UUID4
    balance: Decimal

    class Config:
        from_attributes = True
