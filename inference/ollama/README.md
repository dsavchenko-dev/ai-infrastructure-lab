# Ollama CPU Inference Service

## Architecture

HTTP Client -> Ollama -> llama.cpp -> GGML -> CPU/RAM

## Deployment

Create the persistent model volume:

    sudo docker volume create ollama-models

Deploy the pinned container image:

    sudo docker run -d \
        --name ollama \
        --publish 127.0.0.1:11434:11434 \
        --volume ollama-models:/root/.ollama \
        --env OLLAMA_NUM_PARALLEL=1 \
        --env OLLAMA_MAX_LOADED_MODELS=1 \
        --env OLLAMA_NO_CLOUD=true \
        ollama/ollama@sha256:668c3d617fb5909328accbb74eb435e2fde5573a6b8227636c6d90fa0abf52b5

## Model Management

    sudo docker exec ollama ollama pull qwen2.5:1.5b
    sudo docker exec ollama ollama pull qwen2.5:3b
    sudo docker exec ollama ollama pull qwen2.5:7b

## Health Check

    curl -fsS http://127.0.0.1:11434/api/version

## Runtime Inspection

    sudo docker exec ollama ollama list
    sudo docker exec ollama ollama ps
    sudo docker stats --no-stream ollama

## Service Lifecycle

    sudo docker start ollama
    sudo docker stop ollama
    sudo docker logs --tail 50 ollama

## Design Decisions

- CPU-first inference deployment.
- Immutable container image reference.
- Persistent Docker volume for model storage.
- Localhost-only API exposure.
- Ollama cloud features disabled.
- One loaded model and one parallel request.

## Limitations

- No GPU acceleration configured.
- No automatic container restart policy.
- No explicit CPU or memory resource limits.
- No external API authentication layer.
- Cloud features disabled does not imply network isolation.
- Model licenses must be reviewed before commercial use.
