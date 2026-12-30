# LAB-001: Hardware and Environment Assessment

Assessment date: 2026-12-30

## Objective

Evaluate the available hardware for local AI infrastructure,
LLM inference, containerized workloads, and performance
engineering without additional hardware investment.

## Hardware Inventory

| Component | Specification |
|---|---|
| Laptop | HP Pavilion 15-eh3xxx |
| CPU | AMD Ryzen 7 7730U |
| Architecture | x86_64 |
| Physical cores | 8 |
| Logical CPUs | 16 |
| CPU instructions | AVX, AVX2, FMA |
| Maximum CPU frequency | 4.55 GHz |
| L3 cache | 16 MiB |
| RAM | 16 GB DDR4-3200 |
| Memory configuration | 2 x 8 GB, dual channel |
| GPU | AMD Radeon integrated graphics |
| Dedicated GPU memory | 512 MiB reserved |
| Storage | 512 GB NVMe SSD |
| Available disk space | Approximately 307 GiB |
| BIOS | F.04 |
| Virtualization | AMD-V, KVM available |

## Software Environment

- Ubuntu 26.04.1 LTS
- Linux kernel 7.0.0-48-generic
- Docker 29.1.3 (client verified)
- GCC 15.2.0
- GNU Make 4.4.1
- AMD P-State EPP CPU driver
- Performance power profile
- No active swap or zram

## Memory Bandwidth Assessment

The theoretical dual-channel DDR4-3200 bandwidth is 51.2 GB/s.

STREAM was used to measure effective memory bandwidth
across different thread counts and CPU affinity configurations.

### Initial Benchmark

| Threads | Copy MB/s | Scale MB/s | Add MB/s | Triad MB/s |
|---|---:|---:|---:|---:|
| 1 | 29952 | 15284 | 17942 | 18518 |
| 2 | 32787 | 18107 | 20144 | 20181 |
| 4 | 29779 | 16497 | 18309 | 18373 |
| 8 | 26898 | 14881 | 16483 | 16571 |
| 16 | 13331 | 13404 | 15164 | 15205 |

The highest bandwidth was observed with two threads.

Increasing the thread count did not improve memory bandwidth.
The exact cause of this scaling behavior remains unconfirmed.

The power source during the initial benchmark was not recorded.

## AC/DC Performance Assessment

STREAM and turbostat were used to compare CPU behavior
under memory-intensive workloads.

| Metric | Battery | AC |
|---|---:|---:|
| Typical sustained package power | 13 W | 29.7 W |
| Typical active CPU frequency | 3.0 GHz | 4.2 GHz |
| Average STREAM Copy best rate | 11661 MB/s | 12804 MB/s |
| Average STREAM Triad best rate | 13693 MB/s | 14993 MB/s |

AC operation increased measured CPU power and frequency
substantially, while memory bandwidth improved by approximately
9-10 percent in this experiment.

This behavior is consistent with a memory-bound workload.

Different power limits are suspected, but the specific
firmware or thermal mechanism has not been verified.

## System Reliability Investigation

Intermittent system freezes have been reported during
battery-powered operation.

Initial diagnostics included:

- Kernel journal inspection
- CPU frequency and power profile inspection
- Battery telemetry
- GPU power management inspection
- Pressure Stall Information (PSI)
- CPU and memory performance monitoring

No root cause has been established.

A lightweight Bash metrics collector was implemented
to capture telemetry during normal system operation.

## Infrastructure Constraints

- Limited physical memory for large language models.
- No discrete GPU or NVIDIA CUDA support.
- Integrated GPU shares system memory.
- No active swap configuration.
- Battery operation may reduce sustained CPU performance.
- GPU inference backend compatibility remains unverified.

## Architecture Decisions

1. Start with CPU-based LLM inference.
2. Use small quantized models before larger models.
3. Benchmark actual inference performance.
4. Prefer lightweight services and incremental deployment.
5. Introduce container orchestration after basic services work.
6. Evaluate GPU acceleration separately.
7. Avoid unnecessary hardware and software dependencies.

## Recommended Initial Model Sizes

| Model size | Estimated Q4 weight memory |
|---|---:|
| 1B | 0.8 GiB |
| 3B | 2 GiB |
| 7B | 4.5 GiB |
| 8B | 5 GiB |
| 14B | 9 GiB |

These are approximate weight memory estimates.
Actual runtime memory also includes context, KV cache,
runtime buffers, and other overhead.

## Limitations

- Benchmark conditions were not fully controlled.
- AC/DC experiments were short-duration measurements.
- CPU temperature was not recorded simultaneously
  with turbostat load tests.
- STREAM bandwidth is not equivalent to LLM inference throughput.
- Hardware power telemetry accuracy was not independently verified.
- System freeze investigation remains open.

## Related Documentation

- [Memory Bandwidth Benchmark](../benchmarks/memory-bandwidth/README.md)
- [System Metrics Collector](../observability/system-metrics/README.md)

## Conclusion

The available hardware is suitable for a CPU-first AI
infrastructure lab using small quantized language models,
lightweight services, and incremental deployment.

Further decisions will be based on measured inference
performance and resource utilization.
