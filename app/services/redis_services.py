import os
import json
from dotenv import load_dotenv
from redis.asyncio import Redis

load_dotenv()

redis_url = os.getenv("REDIS_URL")

if not redis_url:
    raise ValueError("REDIS_URL is missing")

# Connect to Redis
redis_client = Redis.from_url(
    redis_url,
    decode_responses=True
)


# Test Redis connection
async def test_redis_connection() -> bool:
    return await redis_client.ping()


# Get previous conversation messages
async def get_chat_history(session_id: str) -> str:

    key = f"chat:{session_id}"
    messages = await redis_client.lrange(key, 0, -1)
    chat_history = ""

    for message in messages:
        data = json.loads(message)

        if data["role"] == "user":
            chat_history += f"User: {data['content']}\n"

        else:
            chat_history += f"Assistant: {data['content']}\n"

    return chat_history


# Save conversation messages
async def save_chat_history(
    session_id: str,
    user_message: str,
    assistant_message: str
) -> None:

    key = f"chat:{session_id}"

    messages = [
        json.dumps({
            "role": "user",
            "content": user_message
        }),
        json.dumps({
            "role": "assistant",
            "content": assistant_message
        })
    ]

    await redis_client.rpush(key, *messages)

    # Keep conversation for 24 hours
    await redis_client.expire(key, 86400)
