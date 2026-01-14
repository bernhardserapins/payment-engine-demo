import httpx
import asyncio

WEBHOOK_URL = "http://localhost:8000/webhook-receiver"

def send_webhook(event: str, payload: dict):
    async def _send():
        async with httpx.AsyncClient() as client:
            await client.post(
                WEBHOOK_URL,
                json={
                    "event": event,
                    "data": payload,
                },
                timeout=5,
            )

    asyncio.create_task(_send())
