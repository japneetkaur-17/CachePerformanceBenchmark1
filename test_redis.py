import redis

# Connect to Redis
redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

print("✅ Connected to Redis!")

# Store data
redis_client.set("name", "Japneet")

# Retrieve data
name = redis_client.get("name")

print("Retrieved Value:", name)