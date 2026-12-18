#!/usr/bin/env python3
"""Zero-dependency stdlib LLM & embedding client for OpenAgentOS.

Supports:
  - ollama    (local, default: http://localhost:11434)
  - gemini    (requires GEMINI_API_KEY)
  - openai    (requires OPENAI_API_KEY)
  - anthropic (requires ANTHROPIC_API_KEY)
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from typing import Any


DEFAULT_MODELS: dict[str, str] = {
    "ollama": "llama3.2",
    "gemini": "gemini-2.5-flash",
    "openai": "gpt-4o-mini",
    "anthropic": "claude-3-5-sonnet-latest",
}


def detect_provider(preferred: str | None = None) -> str:
    if preferred:
        return preferred.lower()
    if os.environ.get("GEMINI_API_KEY"):
        return "gemini"
    if os.environ.get("OPENAI_API_KEY"):
        return "openai"
    if os.environ.get("ANTHROPIC_API_KEY"):
        return "anthropic"
    return "ollama"


def _post_json(url: str, payload: dict[str, Any], headers: dict[str, str] | None = None, timeout: int = 60) -> dict[str, Any]:
    body = json.dumps(payload).encode("utf-8")
    req_headers = {"Content-Type": "application/json", **(headers or {})}
    req = urllib.request.Request(url, data=body, headers=req_headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        err_body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code} from {url}: {err_body[:300]}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Connection failed to {url}: {exc.reason}") from exc


def generate_text(prompt: str, provider: str | None = None, model: str | None = None, timeout: int = 60) -> str:
    prov = detect_provider(provider)
    mdl = model or DEFAULT_MODELS.get(prov, "llama3.2")

    if prov == "ollama":
        base = os.environ.get("OLLAMA_HOST", "http://localhost:11434").rstrip("/")
        data = _post_json(f"{base}/api/generate", {"model": mdl, "prompt": prompt, "stream": False}, timeout=timeout)
        return str(data.get("response", "")).strip()

    if prov == "gemini":
        key = os.environ.get("GEMINI_API_KEY", "")
        if not key:
            raise RuntimeError("GEMINI_API_KEY is not set.")
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{mdl}:generateContent?key={key}"
        data = _post_json(url, {"contents": [{"parts": [{"text": prompt}]}]}, timeout=timeout)
        candidates = data.get("candidates") or []
        parts = ((candidates[0].get("content") or {}).get("parts") or []) if candidates else []
        return str(parts[0].get("text", "")).strip() if parts else ""

    if prov == "openai":
        key = os.environ.get("OPENAI_API_KEY", "")
        if not key:
            raise RuntimeError("OPENAI_API_KEY is not set.")
        data = _post_json(
            "https://api.openai.com/v1/chat/completions",
            {"model": mdl, "messages": [{"role": "user", "content": prompt}]},
            headers={"Authorization": f"Bearer {key}"},
            timeout=timeout,
        )
        choices = data.get("choices") or []
        return str(((choices[0].get("message") or {}).get("content", ""))).strip() if choices else ""

    if prov == "anthropic":
        key = os.environ.get("ANTHROPIC_API_KEY", "")
        if not key:
            raise RuntimeError("ANTHROPIC_API_KEY is not set.")
        data = _post_json(
            "https://api.anthropic.com/v1/messages",
            {"model": mdl, "max_tokens": 2048, "messages": [{"role": "user", "content": prompt}]},
            headers={"x-api-key": key, "anthropic-version": "2023-06-01"},
            timeout=timeout,
        )
        content = data.get("content") or []
        return str(content[0].get("text", "")).strip() if content else ""

    raise ValueError(f"Unsupported provider: {prov}")


def ollama_embed(text: str, model: str = "nomic-embed-text", timeout: int = 15) -> list[float] | None:
    """Return an embedding vector from local Ollama, or None if unreachable."""
    base = os.environ.get("OLLAMA_HOST", "http://localhost:11434").rstrip("/")
    try:
        data = _post_json(f"{base}/api/embeddings", {"model": model, "prompt": text[:4000]}, timeout=timeout)
        emb = data.get("embedding")
        return [float(x) for x in emb] if isinstance(emb, list) and emb else None
    except Exception:
        return None
