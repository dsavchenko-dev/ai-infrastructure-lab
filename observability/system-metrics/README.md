# System Metrics Collector

Version: 0.1

## Objective

Collect local Linux system telemetry for performance
analysis and intermittent system freeze investigation.

## Architecture

    procfs / sysfs / sensors
              |
        Bash Collector
              |
       Timestamped Logs
              |
       Incident Analysis

## Data Sources

| Source | Metrics |
|---|---|
| /proc/stat | CPU counters |
| /proc/loadavg | System load |
| /proc/meminfo | Memory and swap |
| /proc/pressure | CPU, memory and I/O pressure |
| /sys/class/drm | GPU utilization and memory |
| /sys/class/power_supply | Battery and AC status |
| sensors | Hardware temperatures and power telemetry |

## Requirements

- Linux
- Bash
- Standard GNU utilities
- lm-sensors

Root privileges are not required for the collector
on the tested system.

## Usage

Check script syntax:

    bash -n collect.sh

Start collection with a two-second sleep interval:

    ./collect.sh 2

Monitor the latest log:

    tail -f "$(ls -t logs/metrics-*.log | head -n 1)"

Stop collection with Ctrl+C.

## CPU Performance Experiments

turbostat was used separately to measure CPU frequency,
utilization, IPC, interrupts, and package power.

Recorded results:

- cpu-ac-load.txt
- cpu-battery-load.txt

## Privacy

Continuous local telemetry logs are excluded from Git.
Controlled benchmark results are retained for analysis.

## Known Limitations

- No automatic log rotation.
- No automatic service startup.
- No structured metrics format.
- CPU utilization requires counter delta calculations.
- No integrated turbostat collection.
- Sampling interval includes command execution time.
- Collector overhead has not been measured.
- Final log entries may be lost during a hard system freeze.

## Future Improvements

- Structured metrics output
- CPU utilization calculation
- Log rotation and retention
- Prometheus integration
- Grafana dashboards
- Alerting and incident correlation
- Collector overhead assessment
