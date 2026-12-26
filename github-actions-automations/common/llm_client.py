"""Unified LLM client supporting GitHub Models, OpenAI, Anthropic, and offline fallback."""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Optional


@dataclass
class LLMResponse:
    content: str
    provider: str
    model: str
    used_fallback: bool = False


def call_llm(
    system_prompt: str,
    user_prompt: str,
    model: Optional[str] = None,
    temperature: float = 0.2,
    max_tokens: int = 800,
) -> LLMResponse:
    """Call the best available LLM provider, or return a fallback signal if none is configured.

    Priority:
    1. GitHub Models (GITHUB_TOKEN with `models: read` permission in GitHub Actions)
    2. OpenAI API (OPENAI_API_KEY)
    3. Anthropic API (ANTHROPIC_API_KEY)
    4. Offline deterministic mode (used_fallback=True)
    """
    gh_token = os.getenv("GITHUB_TOKEN") or os.getenv("GH_MODELS_TOKEN")
    if gh_token and os.getenv("USE_GITHUB_MODELS", "true").lower() == "true":
        chosen_model = model or os.getenv("GITHUB_MODEL", "openai/gpt-4.1-mini")
        try:
            content = _call_openai_compatible(
                url="https://models.github.ai/inference/chat/completions",
                api_key=gh_token,
                model=chosen_model,
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                temperature=temperature,
                max_tokens=max_tokens,
            )
            return LLMResponse(content=content, provider="github-models", model=chosen_model)
        except Exception:
            pass

    openai_key = os.getenv("OPENAI_API_KEY")
    if openai_key:
        chosen_model = model or os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
        try:
            content = _call_openai_compatible(
                url="https://api.openai.com/v1/chat/completions",
                api_key=openai_key,
                model=chosen_model,
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                temperature=temperature,
                max_tokens=max_tokens,
            )
            return LLMResponse(content=content, provider="openai", model=chosen_model)
        except Exception:
            pass

    anthropic_key = os.getenv("ANTHROPIC_API_KEY")
    if anthropic_key:
        chosen_model = model or os.getenv("ANTHROPIC_MODEL", "claude-sonnet-4-5")
        try:
            content = _call_anthropic(
                api_key=anthropic_key,
                model=chosen_model,
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                temperature=temperature,
                max_tokens=max_tokens,
            )
            return LLMResponse(content=content, provider="anthropic", model=chosen_model)
        except Exception:
            pass

    return LLMResponse(
        content="",
        provider="deterministic-offline",
        model="rule-based-v1",
        used_fallback=True,
    )


def _call_openai_compatible(
    url: str,
    api_key: str,
    model: str,
    system_prompt: str,
    user_prompt: str,
    temperature: float,
    max_tokens: int,
) -> str:
    payload = {
        "model": model,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        return data["choices"][0]["message"]["content"].strip()


def _call_anthropic(
    api_key: str,
    model: str,
    system_prompt: str,
    user_prompt: str,
    temperature: float,
    max_tokens: int,
) -> str:
    payload = {
        "model": model,
        "max_tokens": max_tokens,
        "temperature": temperature,
        "system": system_prompt,
        "messages": [{"role": "user", "content": user_prompt}],
    }
    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        return data["content"][0]["text"].strip()
