import asyncio
import logging
import random

from fastapi import FastAPI, HTTPException

app = FastAPI(title="Shop API")
log = logging.getLogger("shop")
logging.basicConfig(level=logging.INFO)

chaos = {"error_rate": 0.0, "latency_ms": 0}

PRODUCTS = [
    {"id": 1, "name": "Keyboard", "price": 49},
    {"id": 2, "name": "Mouse", "price": 25},
    {"id": 3, "name": "Monitor", "price": 199},
]


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/products")
async def products():
    await asyncio.sleep(random.uniform(0.01, 0.05))
    log.info("listed products")
    return PRODUCTS


@app.post("/orders")
async def create_order(product_id: int = 1):
    await asyncio.sleep(random.uniform(0.05, 0.15) + chaos["latency_ms"] / 1000)
    if random.random() < chaos["error_rate"]:
        log.error("order failed", extra={"product_id": product_id})
        raise HTTPException(status_code=500, detail="payment backend unavailable")
    log.info("order created", extra={"product_id": product_id})
    return {"order": "created", "product_id": product_id}


@app.post("/chaos")
async def set_chaos(error_rate: float = 0.0, latency_ms: int = 0):
    chaos["error_rate"] = error_rate
    chaos["latency_ms"] = latency_ms
    log.warning("chaos updated: %s", chaos)
    return chaos