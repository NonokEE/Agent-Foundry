"""Resolve model profiles from config/model_profiles.yaml into LangChain model instances.

Usage:
    from requirements_team.models.loader import load_model
    llm = load_model(role="interview")
"""

from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path
from typing import Literal

import yaml
from langchain_core.language_models import BaseChatModel

AgentRole = Literal["interview", "research", "planning"]


@lru_cache(maxsize=None)
def _load_profiles() -> dict:
    profile_path = Path(__file__).parents[4] / "config" / "model_profiles.yaml"
    with profile_path.open() as f:
        return yaml.safe_load(f)


def load_model(role: AgentRole, profile: str | None = None) -> BaseChatModel:
    """Return a chat model instance for the given role and profile.

    Args:
        role:    One of 'interview', 'research', 'planning'.
        profile: Profile name from model_profiles.yaml.
                 Defaults to the MODEL_PROFILE env var, then 'default'.
    """
    profile = profile or os.getenv("MODEL_PROFILE", "default")
    profiles = _load_profiles()

    if profile not in profiles:
        raise ValueError(f"Unknown model profile: '{profile}'. Available: {list(profiles)}")
    if role not in profiles[profile]:
        raise ValueError(f"Role '{role}' not found in profile '{profile}'.")

    cfg = profiles[profile][role]
    provider = cfg["provider"]
    model = cfg["model"]
    temperature = cfg.get("temperature", 0.3)
    max_tokens = cfg.get("max_tokens", 4096)

    if provider == "openai":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(model=model, temperature=temperature, max_tokens=max_tokens)

    if provider == "anthropic":
        from langchain_anthropic import ChatAnthropic
        return ChatAnthropic(model=model, temperature=temperature, max_tokens=max_tokens)

    if provider == "ollama":
        from langchain_community.chat_models import ChatOllama
        base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        return ChatOllama(model=model, temperature=temperature, base_url=base_url)

    raise ValueError(f"Unsupported provider: '{provider}'")
