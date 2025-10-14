from fastapi import FastAPI
from redis import Redis
import os
import uvicorn
import time

app = FastAPI()

# Configuration from environment variables
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

redis = None
for i in range(5):
    try:
        redis = Redis(host=REDIS_HOST, port=REDIS_PORT, socket_connect_timeout=5)
        redis.ping()
        print(f"✅ Connected to Redis at {REDIS_HOST}:{REDIS_PORT}")
        break
    except Exception as e:
        print(f"⚠️ Redis connection attempt {i+1} failed: {e}")
        time.sleep(2)
else:
    print("🚫 Could not connect to Redis after 5 attempts. Continuing without Redis.")
    redis = None

@app.get("/")
def hello():
    if redis:
        try:
            redis.incr("hits")
            hits = redis.get("hits").decode("utf-8")
            return {"message": f"Hello! This page has been visited {hits} times."}
        except Exception as e:
            return {"message": "Hello! (Redis error)", "error": str(e)}
    else:
        return {"message": "Hello! (Redis unavailable)"}

@app.get("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
