from app.redis.client import redis_client

async def setKey(key: str, value: str, ex: int = None):
  return await redis_client.set(key, value, ex=ex)

async def getKey(key: str):
  return await redis_client.get(key)

async def deleteKey(key: str):
  return await redis_client.delete(key)

async def expireKey(key: str, seconds: int):
  return await redis_client.expire(key, seconds)

async def persistKey(key: str):
  return await redis_client.persist(key)

async def incrKey(key: str):
  return await redis_client.incr(key)

async def decrKey(key: str):
  return await redis_client.decr(key)

async def getTtlByKey(key: str):
  return await redis_client.ttl(key)