import pandas as pd
import matplotlib.pyplot as plt

# Read benchmark results
df = pd.read_csv("output/benchmark.csv")

# Calculate average latency
dict_avg = df["Dictionary (ms)"].mean()
redis_avg = df["Redis (ms)"].mean()

# Create bar chart
plt.figure(figsize=(6, 5))

plt.bar(
    ["Python Dictionary", "Redis"],
    [dict_avg, redis_avg]
)

plt.title("Average Retrieval Latency Comparison")
plt.ylabel("Latency (ms)")

# Save chart
plt.savefig("output/latency_comparison.png")

plt.show()

print("✅ Chart saved successfully!")