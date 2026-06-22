import time
import os
import redis
from fastapi import FastAPI, HTTPException

app = FastAPI()

print("Booting application...")
time.sleep(5)
print("Startup complete.")

REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_SERVICE_PORT", "6379"))

redis_client = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    decode_responses=True
)

@app.get("/")
def root():
    try:
        redis_client.incr("visitor_count")
        count = redis_client.get("visitor_count")

        return {
            "message": "Pipeline automatically working or not ",
            "visitor_count": count
        }
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Redis unavailable"
        )

@app.get("/health")
def health():
    try:
        redis_client.ping()
        return {"status": "healthy"}
    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Redis unavailable"
        )
