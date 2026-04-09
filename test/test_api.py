import asyncio
import sys

import pytest

from httpx import AsyncClient, ASGITransport

from app.main import create_app

app = create_app()

pytestmark = pytest.mark.asyncio
if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

transport = ASGITransport(app=app)


async def test_create_and_get_wallet():
    async with AsyncClient(
            transport=transport,
            base_url="http://test"
    ) as client:
        response_create = await client.post("/api/v1/wallets/")
        assert response_create.status_code == 200
        wallet_data = response_create.json()
        wallet_id = wallet_data["id"]
        response_get = await client.get(f"/api/v1/wallets/{wallet_id}")
        assert "id" in wallet_data
        assert wallet_data["balance"] == "0"

        assert response_get.status_code == 200
        assert response_get.json()["id"] == wallet_id


async def test_deposit_and_withdraw():
    async with AsyncClient(
            transport=transport,
            base_url="http://test"
    ) as client:
        resp_create = await client.post("api/v1/wallets/")
        wallet_id = resp_create.json()["id"]

        resp_deposit = await client.post(
            f"/api/v1/wallets/{wallet_id}/operation",
            json={"operation_type": "DEPOSIT", "amount": 1000.0}
        )
        assert resp_deposit.status_code == 200
        assert resp_deposit.json()["balance"] == "1000.0"

        resp_withdraw = await client.post(
            f"/api/v1/wallets/{wallet_id}/operation",
            json={"operation_type": "WITHDRAW", "amount": 500.0}
        )
        assert resp_withdraw.status_code == 200
        assert resp_withdraw.json()["balance"] == "500.0"

        resp_fail = await client.post(
            f"/api/v1/wallets/{wallet_id}/operation",
            json={"operation_type": "WITHDRAW", "amount": 1000.0}
        )
        assert resp_fail.status_code == 400
