# Memory Bandwidth Benchmark

## Objective

Measure effective memory bandwidth and evaluate
the impact of thread count, CPU affinity, and power source.

## Benchmark Tool

STREAM version 5.10.

Original author: John D. McCalpin.

Project website:
https://www.cs.virginia.edu/stream/

Source mirror used for this experiment:
https://github.com/jeffhammond/STREAM

The third-party source code and compiled executable
are not included in this repository.

## Requirements

- GCC
- OpenMP support
- curl
- taskset

## Build

Download the benchmark source:

    curl -fL https://raw.githubusercontent.com/jeffhammond/STREAM/master/stream.c -o stream.c

Compile:

    gcc -O3 -march=native -fopenmp \
        -DSTREAM_ARRAY_SIZE=20000000 \
        -DNTIMES=20 \
        stream.c -o stream

The source URL is not pinned to a specific commit.
Future experiments should record the exact source revision.

## Benchmark Configuration

- Array size: 20,000,000 elements
- Total array memory: 457.8 MiB
- Iterations: 20
- Compiler optimization: O3
- Native CPU instruction optimization
- OpenMP parallel execution

## Thread Scaling Test

    for threads in 1 2 4 8 16; do
        echo "=== THREADS: $threads ==="
        OMP_NUM_THREADS=$threads ./stream
    done | tee results.txt

## CPU Affinity Test

    for cpus in 0,1 0,2 0,2,4,6 0,2,4,6,8,10,12,14 0-15; do
        threads=$(taskset -c "$cpus" nproc)
        echo "=== CPUs: $cpus | Threads: $threads ==="
        taskset -c "$cpus" env \
            OMP_NUM_THREADS="$threads" \
            OMP_PLACES=threads \
            OMP_PROC_BIND=true \
            ./stream
        sleep 5
    done

CPU identifiers are specific to the tested system.
Verify CPU topology before reproducing affinity tests.

## Results

- results.txt: initial thread scaling benchmark
- results-affinity.txt: AC affinity benchmark
- results-affinity-battery.txt: battery affinity benchmark

## Findings

- Two threads achieved the highest measured bandwidth.
- Higher thread counts reduced effective bandwidth.
- SMT and physical-core affinity were investigated.
- Power source affected performance and timing variability.
- All recorded STREAM validation checks passed.

The exact cause of reduced bandwidth at higher thread
counts remains unconfirmed.

STREAM results represent algorithmic memory bandwidth
and should not be interpreted as direct LLM throughput.
