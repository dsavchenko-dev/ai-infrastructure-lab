#!/usr/bin/env bash

# Lightweight Linux system metrics collector.

set -u
export LC_ALL=C

INTERVAL="${1:-2}"
BASE_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
LOG_DIR="$BASE_DIR/logs"

mkdir -p "$LOG_DIR"

LOG_FILE="$LOG_DIR/metrics-$(date +%Y%m%d-%H%M%S).log"

trap 'echo "Collector stopped."; exit 0' INT TERM

echo "Collecting metrics every ${INTERVAL}s"
echo "Log file: $LOG_FILE"

while true; do
    {
        echo "=== $(date --iso-8601=seconds) ==="

        echo "[CPU]"
        grep '^cpu ' /proc/stat
        cat /proc/loadavg

        echo "[MEMORY]"
        grep -E '^(MemTotal|MemAvailable|SwapTotal|SwapFree):' \
            /proc/meminfo

        echo "[PRESSURE]"
        grep -H . /proc/pressure/{cpu,memory,io}

        echo "[GPU]"
        grep -H . /sys/class/drm/card*/device/\
{gpu_busy_percent,mem_info_vram_used,mem_info_gtt_used,pp_dpm_sclk} \
            2>/dev/null || true

        echo "[POWER]"
        grep -H . /sys/class/power_supply/*/online \
            2>/dev/null || true

        grep -H . /sys/class/power_supply/BAT0/\
{status,capacity,voltage_now,energy_now} \
            2>/dev/null || true

        echo "[TEMPERATURE]"
        sensors

        echo
    } >> "$LOG_FILE" 2>&1

    sleep "$INTERVAL"
done
