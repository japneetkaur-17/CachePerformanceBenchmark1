# Cache Performance Benchmarking Tool

## Overview

This project benchmarks the retrieval performance of a Python Dictionary and Redis Cache by measuring lookup latency.

The tool generates fake user data, stores it in both a Python Dictionary and Redis, performs random retrieval operations, and generates performance reports in CSV and JSON formats.

---

## Objective

Compare the retrieval latency of:

- Python Dictionary
- Redis

Generate:

- CSV latency report
- JSON summary report

---

## Technologies Used

- Python 3.11
- Redis
- Docker
- Pandas
- Faker
- Matplotlib

---

## Project Structure

CachePerformanceBenchmark/

├── benchmark.py

├── data_generator.py

├── redis_manager.py

├── report.py

├── plot.py

├── test_redis.py

├── requirements.txt

├── README.md

└── output/

    ├── benchmark.csv

    ├── benchmark.json

    └── latency_comparison.png

---

## Installation

### Clone the repository

```bash
git clone <repository-url>
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate:

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Start Redis

```bash
docker run -d --name redis-benchmark -p 6379:6379 redis
```

---

## Run Benchmark

```bash
python benchmark.py
```

---

## Generate Chart

```bash
python plot.py
```

---

## Output

The project generates:

- benchmark.csv
- benchmark.json
- latency_comparison.png

inside the output folder.

---

## Sample Results

Dictionary Average Latency

0.0005 ms

Redis Average Latency

0.25 ms

---

## Conclusion

Python Dictionary provides the lowest retrieval latency because it operates within the same process memory.

Redis introduces network communication overhead but offers shared, scalable, in-memory caching that significantly improves performance compared to traditional databases.