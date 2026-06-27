import time
import random
import redis

from data_generator import generate_users
from report import generate_report
 
# Generate Data
 
users = generate_users(10000)

 
# Connect to Redis
 
redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

# Store all users in Redis
for key, value in users.items():
    redis_client.set(key, value)

print("✅ Data loaded into Redis.")

 
# Select 1000 random keys
 
keys = random.sample(list(users.keys()), 1000)

dict_latencies = []
redis_latencies = []
 
# Benchmark Dictionary
 
for key in keys:

    start = time.perf_counter()

    users[key]

    end = time.perf_counter()

    dict_latencies.append((end - start) * 1000)
 
# Benchmark Redis
 
for key in keys:

    start = time.perf_counter()

    redis_client.get(key)

    end = time.perf_counter()

    redis_latencies.append((end - start) * 1000)
 
# Print Summary
 
print("\n===== SUMMARY =====")

print(f"Dictionary Average : {sum(dict_latencies)/len(dict_latencies):.6f} ms")

print(f"Redis Average      : {sum(redis_latencies)/len(redis_latencies):.6f} ms")


# Generate Reports
 
generate_report(dict_latencies, redis_latencies)