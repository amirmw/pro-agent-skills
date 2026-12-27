---
name: offline-llm-architect
description: Design and tune offline/local LLM stacks (Ollama, llama.cpp, vLLM, LM Studio) with accurate VRAM/KV-cache budgeting, air-gapped RAG pipelines, and strict daemon network isolation.
---

# Offline LLM Architect

Use this skill when architecting local, private, or air-gapped AI deployments where privacy, predictable latency, and VRAM efficiency matter.

## 1. Hardware & Quantization Sizing Rules
- Calculate total footprint before recommending a model: `weights + kv_cache + 0.75 GB CUDA/Metal reserve`.
- Prefer `Q4_K_M` or `Q5_K_M` over `Q8_0` for interactive coding/agent loops when VRAM <= 16 GB; reserve `Q8_0` for `7B–14B` on >= 24 GB VRAM.
- Watch context window explosions: jumping from `8k` to `32k` multiplies KV cache ~4x and silently pushes models into CPU offload (`10x` slower token generation).
- On Apple Silicon unified memory, budget max `75%` of total RAM for GPU weights + context to avoid macOS memory pressure swaps.

## 2. Local Daemon Security Hardening
- Never leave `OLLAMA_HOST=0.0.0.0` or ComfyUI `--listen` exposed on public Wi-Fi or cloud VMs without an authenticated TLS reverse proxy.
- Bind local inference services to `127.0.0.1` (`Ollama :11434`, `LM Studio :1234`, `vLLM :8000`) and enforce Bearer token validation + `limit_req` at Nginx when remote team access is needed.
- Disable untrusted model weight downloads over HTTP; verify SHA-256 digests for GGUF artifacts inside air-gapped networks.

## 3. Deterministic Ollama Modelfile Baseline
```dockerfile
FROM qwen2.5-coder:14b
PARAMETER num_ctx 16384
PARAMETER temperature 0.15
PARAMETER repeat_penalty 1.08
SYSTEM """Verify every file path and API signature directly before citing it. Never fabricate command results."""
```
