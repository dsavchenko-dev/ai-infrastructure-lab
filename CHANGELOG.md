# Changelog

## 2026-12-27

### Added

- Initial project structure.
- Project documentation.
- Preliminary engineering roadmap.

## 2026-12-30

### Added

- Hardware and software environment assessment.
- STREAM memory bandwidth benchmarks.
- CPU thread scaling and affinity experiments.
- AC/DC performance comparison using turbostat.
- Initial system reliability investigation.
- Lightweight Bash system metrics collector.
- Technical documentation and benchmark results.

### Changed

- Defined a CPU-first AI infrastructure architecture.
- Updated Git ignore rules for local benchmark artifacts
  and continuous telemetry logs.
- Completed LAB-000 and LAB-001.

### Known Issues

- Intermittent battery-powered system freezes remain
  under investigation.
- GPU inference compatibility remains unverified.

## 2026-12-31

### Added

- Containerized Ollama inference service with a pinned image.
- Persistent Docker volume for LLM model storage.
- Qwen 2.5 1.5B, 3B, and 7B models.
- CPU inference backend investigation.
- Cold and warm inference experiments.
- HTTP API benchmark using Python.
- CPU thread scaling benchmarks.
- Configurable benchmark CLI parameters.
- Incremental CSV persistence with fsync.
- Systemd user service for continuous system monitoring.
- Automatic metrics log rotation.
- Inference deployment and benchmark documentation.

### Validated

- Local CPU inference through llama.cpp and GGML.
- Incremental CSV persistence.
- Systemd service startup and restart.
- Metrics log rotation and retention.
- Inference recovery after an unexpected system freeze.

### Changed

- Switched the host power profile to balanced.
- Improved benchmark reliability and reproducibility.
- Completed LAB-002: Local LLM Inference.

### Known Issues

- The 7B thread scaling benchmark remains incomplete.
- Battery-related system freezes remain unresolved.
- GPU inference acceleration remains unverified.
- Hardware-level crash durability has not been tested.
