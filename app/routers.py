from fastapi import APIRouter, Depends
from pydantic import UUID4
from sqlalchemy.ext.asyncio import AsyncSession

from app import crud
from app.database import get_db
from app.schemas import WalletResponse, WalletOperation

router = APIRouter(prefix="/api/v1/wallets", tags=["wallets"])


@router.get("/{wallet_uuid}", response_model=WalletResponse)
async def get_wallet(wallet_uuid: UUID4, db: AsyncSession = Depends(get_db)) -> WalletResponse:
    wallet = await crud.get_wallet(db, wallet_uuid)
    return WalletResponse(id=wallet.id, balance=wallet.balance)


@router.post("/{wallet_uuid}/operation", response_model=WalletResponse)
async def process_operation(wallet_uuid: UUID4, request: WalletOperation,
                            db: AsyncSession = Depends(get_db)) -> WalletResponse:
    wallet = await crud.update_wallet_balance(db, wallet_uuid, request)
    return WalletResponse(id=wallet.id, balance=wallet.balance)

"""для теста содание"""
@router.post("/", response_model=WalletResponse)
async def create_new_wallet(db: AsyncSession = Depends(get_db)):
    return await crud.create_wallet(db)
