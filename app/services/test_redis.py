import asyncio
from app.services.redis_services import test_redis_connection

async def main():
    try:
        result = await test_redis_connection()

        if result:
            print("Redis connected successfully!")

    except Exception as e:
        print("Redis connection failed:", e)


asyncio.run(main())