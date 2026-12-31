
#!/usr/bin/env python3

"""Measure local LLM inference performance."""

import json
import time
import urllib.request


API_URL = "http://127.0.0.1:11434/api/generate"

payload = {
    "model": "qwen2.5:1.5b",
    "prompt": "Explain what a Docker container is in three short sentences.",
    "stream": False,
    "keep_alive": "10m",
    "options": {
        "temperature": 0,
        "num_ctx": 4096,
        "num_thread": 8,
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

with urllib.request.urlopen(request, timeout=120) as response:
    result = json.load(response)

client_duration = time.perf_counter() - start


def seconds(nanoseconds):
    return nanoseconds / 1_000_000_000


def throughput(tokens, duration):
    return tokens / seconds(duration) if duration > 0 else 0.0


prompt_tokens = result.get("prompt_eval_count", 0)
cached_tokens = result.get("prompt_eval_cached_count", 0)
generated_tokens = result.get("eval_count", 0)

prompt_duration = result.get("prompt_eval_duration", 0)
eval_duration = result.get("eval_duration", 0)

prompt_rate = throughput(
    max(0, prompt_tokens - cached_tokens),
    prompt_duration,
)

generation_rate = throughput(
    generated_tokens,
    eval_duration,
)

print("\n=== MODEL RESPONSE ===")
print(result["response"])

print("\n=== INFERENCE METRICS ===")
print(f"Model:             {result['model']}")
print(f"CPU threads:       {payload['options']['num_thread']}")
print(f"Context size:      {payload['options']['num_ctx']}")
print(f"Prompt tokens:     {prompt_tokens}")
print(f"Cached tokens:     {cached_tokens}")
print(f"Generated tokens:  {generated_tokens}")

print(f"Load duration:     {seconds(result['load_duration']):.3f} s")
print(f"Prompt duration:   {seconds(prompt_duration):.3f} s")
print(f"Decode duration:   {seconds(eval_duration):.3f} s")
print(f"Server duration:   {seconds(result['total_duration']):.3f} s")
print(f"Client duration:   {client_duration:.3f} s")

print(f"Prompt throughput: {prompt_rate:.2f} tokens/s")
print(f"Decode throughput: {generation_rate:.2f} tokens/s")
