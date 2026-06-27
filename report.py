import pandas as pd
import json
import os


def generate_report(dict_latencies, redis_latencies):

    os.makedirs("output", exist_ok=True)

    df = pd.DataFrame({
        "Dictionary (ms)": dict_latencies,
        "Redis (ms)": redis_latencies
    })

    csv_path = "output/benchmark.csv"
    df.to_csv(csv_path, index=False)

    report = {
        "Dictionary": {
            "Average (ms)": float(df["Dictionary (ms)"].mean()),
            "Minimum (ms)": float(df["Dictionary (ms)"].min()),
            "Maximum (ms)": float(df["Dictionary (ms)"].max()),
            "Median (ms)": float(df["Dictionary (ms)"].median())
        },
        "Redis": {
            "Average (ms)": float(df["Redis (ms)"].mean()),
            "Minimum (ms)": float(df["Redis (ms)"].min()),
            "Maximum (ms)": float(df["Redis (ms)"].max()),
            "Median (ms)": float(df["Redis (ms)"].median())
        }
    }

    json_path = "output/benchmark.json"

    with open(json_path, "w") as file:
        json.dump(report, file, indent=4)

    print(f"\n✅ CSV Report Saved : {csv_path}")
    print(f"✅ JSON Report Saved: {json_path}")