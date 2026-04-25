import os
from fastapi import HTTPException, Request
from dotenv import load_dotenv

from app.redis.service import expireKey, incrKey, getTtlByKey

load_dotenv()

RATE_LIMIT = int(os.getenv("RATE_LIMIT", 5))
RATE_WINDOW = int(os.getenv("RATE_WINDOW", 60))


async def rate_limit(request: Request):
  ip = request.client.host
  key = f"rate:{ip}"

  count = await incrKey(key)

  if count == 1:
    await expireKey(key, RATE_WINDOW)

  if count > RATE_LIMIT:
    ttl = await getTtlByKey(key)
    raise HTTPException(
      status_code=429,
      detail=f"Too many requests, please try again in {ttl} seconds"
    )