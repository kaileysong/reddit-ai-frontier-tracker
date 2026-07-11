from __future__ import annotations

import re


TOPICS: dict[str, tuple[str, ...]] = {
    "model release": (
        "release",
        "checkpoint",
        "weights",
        "llama",
        "qwen",
        "mistral",
        "deepseek",
        "gemma",
    ),
    "quantization": ("quant", "gguf", "gptq", "awq", "exl2", "mlx"),
    "runtime": (
        "llama.cpp",
        "ollama",
        "vllm",
        "sglang",
        "transformers",
        "koboldcpp",
        "oobabooga",
    ),
    "hardware": (
        "vram",
        "gpu",
        "cpu",
        "cuda",
        "rocm",
        "apple silicon",
        "ram",
        "rtx",
    ),
    "deployment": (
        "deploy",
        "install",
        "docker",
        "windows",
        "linux",
        "server",
        "inference",
        "setup",
    ),
    "performance": (
        "benchmark",
        "tokens/s",
        "tok/s",
        "latency",
        "throughput",
        "context",
    ),
    "research": (
        "paper",
        "arxiv",
        "research",
        "benchmark",
        "scaling law",
        "reasoning",
        "alignment",
    ),
    "agents and coding": (
        "agent",
        "tool use",
        "mcp",
        "coding model",
        "code generation",
        "computer use",
    ),
    "generative media": (
        "diffusion",
        "image generation",
        "video generation",
        "text-to-video",
        "comfyui",
        "flux",
        "audio generation",
    ),
    "industry and policy": (
        "funding",
        "acquisition",
        "regulation",
        "policy",
        "copyright",
        "open source",
        "open weights",
    ),
}


def classify(text: str) -> list[str]:
    normalized = re.sub(r"\s+", " ", text.casefold())
    matches = [
        topic
        for topic, keywords in TOPICS.items()
        if any(keyword.casefold() in normalized for keyword in keywords)
    ]
    return matches or ["other"]
