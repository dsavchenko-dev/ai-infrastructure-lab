
#!/usr/bin/env python3

"""Benchmark LLM inference across CPU thread counts."""

import csv
import json
import statistics
import time
import urllib.request
import argparse
import os
from datetime import datetime

API_URL = "http://127.0.0.1:11434/api/generate"
THREAD_COUNTS = [1, 2, 4, 8, 16]
RUNS = 3
parser = argparse.ArgumentParser(
    description="Benchmark LLM CPU thread scaling"
)

parser.add_argument(
    "--model",
    default="qwen2.5:1.5b",
    help="Ollama model name",
)

parser.add_argument(
    "--threads",
    nargs="+",
    type=int,
    default=THREAD_COUNTS,
    help="CPU thread counts to benchmark",
)
parser.add_argument(
    "--runs",
    type=int,
    default=RUNS,
    help="Measured runs per thread count",
)

args = parser.parse_args()
if args.runs < 1 or any(t < 1 for t in args.threads):
    parser.error("Threads and runs must be positive")

THREAD_COUNTS = args.threads
RUNS = args.runs


MODEL = args.model

model_slug = MODEL.replace(":", "-").replace(".", "-").replace("/", "-")

RUN_ID = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
OUTPUT_FILE = f"thread-scaling-{model_slug}-{RUN_ID}.csv"
PROMPT = (
    "Explain how Linux containers use namespaces "
    "and cgroups. Write a detailed technical explanation."
)


def generate(threads):
    payload = {
        "model": MODEL,
        "prompt": PROMPT,
        "stream": False,
        "keep_alive": "10m",
        "options": {
            "temperature": 0,
            "seed": 42,
            "num_ctx": 4096,
            "num_thread": threads,
            "num_predict": 128,
        },
    }

    request = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    start = time.perf_counter()

    with urllib.request.urlopen(request, timeout=180) as response:
        result = json.load(response)

    duration = time.perf_counter() - start
    decode_duration = result["eval_duration"] / 1e9
    tokens = result["eval_count"]

    return {
        "threads": threads,
        "generated_tokens": tokens,
        "cached_tokens": result.get(
            "prompt_eval_cached_count", 0
        ),
        "load_seconds": result["load_duration"] / 1e9,
        "decode_seconds": decode_duration,
        "client_seconds": duration,
        "tokens_per_second": tokens / decode_duration,
    }


def save_result(result):
    """Persist a completed benchmark measurement."""
    with open(OUTPUT_FILE, "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=result.keys(), lineterminator="\n")
        if file.tell() == 0:
            writer.writeheader()
        writer.writerow(result)
        file.flush()
        os.fsync(file.fileno())


results = []

for threads in THREAD_COUNTS:
    print(f"\n=== CPU THREADS: {threads} ===", flush=True)

    print("Warm-up...", flush=True)
    generate(threads)

    rates = []

    for run in range(1, RUNS + 1):
        result = generate(threads)
        result["run"] = run
        save_result(result)
        results.append(result)

        rate = result["tokens_per_second"]
        rates.append(rate)

        print(
            f"Run {run}: "
            f"{rate:.2f} tokens/s | "
            f"{result['generated_tokens']} tokens | "
            f"{result['client_seconds']:.2f} s",
            flush=True,
        )

    print(
        f"Median: {statistics.median(rates):.2f} tokens/s",
        flush=True,
    )

    time.sleep(5)



print("\n=== SUMMARY ===")

for threads in THREAD_COUNTS:
    rates = [
        row["tokens_per_second"]
        for row in results
        if row["threads"] == threads
    ]

    print(
        f"{threads:2d} threads | "
        f"median: {statistics.median(rates):6.2f} tokens/s"
    )

print(f"\nResults saved to {OUTPUT_FILE}")
