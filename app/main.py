from fastapi import FastAPI, Request
from strawberry.fastapi import GraphQLRouter
from .schema import schema
from .db import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Stitch API Simulator")

graphql_app = GraphQLRouter(schema)
app.include_router(graphql_app, prefix="/graphql")

@app.post("/webhook-receiver")
async def webhook_receiver(request: Request):
    payload = await request.json()
    print("Webhook received:", payload)
    return {"status": "ok"}
