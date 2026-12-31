# LLM Inference Benchmarks

## Objective

Evaluate local CPU-based LLM inference, model loading,
prompt processing, token generation, and CPU thread scaling.

## Environment

- CPU: AMD Ryzen 7 7730U (8 cores, 16 threads)
- RAM: 16 GB DDR4-3200 dual-channel
- Runtime: Ollama 0.40.26
- Inference engine: llama.cpp
- CPU backend: libggml-cpu-haswell.so
- Deployment: Docker
- Quantization: Q4_K_M
- Runtime context: 4096 tokens

## Models

| Model | Model ID | Download size |
|---|---|---:|
| Qwen 2.5 1.5B | 65ec06548149 | 986 MB |
| Qwen 2.5 3B | 357c53fb659c | 1.9 GB |
| Qwen 2.5 7B | 845dbda0ea48 | 4.7 GB |

## CPU Thread Scaling

Median generation throughput in tokens per second.

| Threads | 1.5B (AC) | 3B (AC) | 7B (Battery) |
|---:|---:|---:|---:|
| 1 | 16.38 | 7.73 | 2.53 |
| 2 | 25.18 | 11.64 | 3.96 |
| 4 | 33.43 | 16.00 | 7.125* |
| 8 | 31.03 | 15.97 | N/A |
| 16 | 16.58 | 10.69 | N/A |

* Partial result based on two completed measurements.

## Findings

- Four threads provided the highest measured median
  throughput for the 1.5B and 3B models.
- Increasing thread count does not guarantee higher throughput.
- Memory bandwidth is a likely inference bottleneck,
  but actual memory traffic was not measured.
- Warm inference reduces model loading overhead.
- Prompt caching affects prompt processing measurements.

## Usage

Run the basic HTTP API benchmark:

    python3 benchmark.py

Run the complete CPU thread scaling benchmark:

    python3 thread_scaling.py --model qwen2.5:1.5b

Run a short controlled benchmark:

    python3 thread_scaling.py \
        --model qwen2.5:1.5b \
        --threads 4 \
        --runs 1

## Benchmark Reliability

The original benchmark stored measurements in memory
and wrote the CSV only after completing all tests.

Following an unexpected system freeze, the benchmark
was improved with:

- Unique timestamped output filenames.
- Incremental CSV writes.
- Python buffer flushing.
- File synchronization using os.fsync().
- Configurable model, thread counts, and run counts.

An isolated CSV persistence test passed.

## Recovery Validation

A short inference test completed successfully after reboot.

- Model: Qwen 2.5 1.5B
- CPU threads: 4
- Power source: battery
- Power profile: balanced
- Generated tokens: 128
- Cached prompt tokens: 45
- Model loading time: approximately 1 ms
- Generation throughput: 29.79 tokens/s
- Client latency: 4.35 seconds

The measurement was successfully persisted to CSV.

## Limitations

- The 7B benchmark was interrupted by a system freeze.
- The root cause of the freeze remains unknown.
- AC and battery results are not directly comparable.
- CPU temperature and frequency were not controlled.
- Recovery validation used only one measured run.
- GPU inference has not been validated.
- Hardware-level crash durability has not been tested.

## Partial Benchmark Log Recovery

The interrupted 7B benchmark log contained 101 trailing
NUL bytes. These bytes were removed without modifying
the eight completed measurements.

- Original file size: 602 bytes.
- Recovered file size: 501 bytes.
- Completed measurements preserved: 8.
- Missing measurements were not reconstructed.
