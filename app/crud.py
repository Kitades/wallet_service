from pydantic import UUID4
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from app.models import Wallet
from app.schemas import WalletOperation, OperationType

"""для теста содание"""
async def create_wallet(db: AsyncSession) -> Wallet:
    new_wallet = Wallet(balance=0.0)
    db.add(new_wallet)
    await db.commit()
    await db.refresh(new_wallet)
    return new_wallet


async def get_wallet(db: AsyncSession, wallet_id: UUID4) -> Wallet:
    query = select(Wallet).where(Wallet.id == wallet_id)
    result = await db.execute(query)
    wallet = result.scalar_one_or_none()

    if not wallet:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return wallet


async def update_wallet_balance(db: AsyncSession, wallet_id: UUID4, request: WalletOperation) -> Wallet:
    query = select(Wallet).where(Wallet.id == wallet_id).with_for_update()
    result = await db.execute(query)
    wallet = result.scalar_one_or_none()

    if not wallet:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

    if request.operation_type == OperationType.DEPOSIT:
        wallet.balance += request.amount
    elif request.operation_type == OperationType.WITHDRAW:
        if wallet.balance < request.amount:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)
        wallet.balance -= request.amount

    await db.commit()
    await db.refresh(wallet)
    return wallet
