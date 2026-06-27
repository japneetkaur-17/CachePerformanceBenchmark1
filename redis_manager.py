import redis

# Connect to Redis
redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

def store_users(users):
    """
    Store all users in Redis.
    """

    for key, value in users.items():
        redis_client.set(key, value)

    print(f"✅ Stored {len(users)} users in Redis.")