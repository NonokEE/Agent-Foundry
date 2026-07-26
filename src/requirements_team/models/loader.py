"""Model loader for Agent Foundry.
Handles loading of model profiles and instantiating LangChain chat models.
"""

from __future__ import annotations

import os
from typing import Any, Dict

import yaml
from langchain_anthropic import ChatAnthropic
from langchain_openai import ChatOpenAI
from langchain_community.chat_models import ChatOllama
from pydantic import BaseModel

# ─────────────────────────────────────────────────────────────────────────────
# Schemas
# ─────────────────────────────────────────────────────────────────────────────

class ModelConfig(BaseModel):
    """Configuration for a single agent's model."""
    provider: str
    model: str
    temperature: float = 0.0
    max_tokens: int = 4096

# ─────────────────────────────────────────────────────────────────────────────
# Loader Logic
# ─────────────────────────────────────────────────────────────────────────────

def load_model_profiles() -> Dict[str, Dict[str, ModelConfig]]:
    """Loads the model profiles from config/model_profiles.yaml."""
    config_path = "config/model_profiles.yaml"
    with open(config_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    
    profiles = {}
    for profile_name, agents in data.items():
        profiles[profile_name] = {
            agent_name: ModelConfig(**cfg) 
            for agent_name, cfg in agents.items()
        }
    return profiles

def get_model_for_agent(agent_role: str):
    """
    Returns a LangChain chat model instance for the given agent role
    based on the active MODEL_PROFILE.
    """
    profiles = load_model_profiles()
    profile_name = os.getenv("MODEL_PROFILE", "default")
    
    if profile_name not in profiles:
        # Fallback to default if specified profile is missing
        profile_name = "default"
        
    config: ModelConfig = profiles[profile_name].get(agent_role)
    if not config:
        raise ValueError(f"No model configuration found for agent role: {agent_role}")

    # Map provider to LangChain class
    if config.provider == "openai":
        return ChatOpenAI(
            model=config.model, 
            temperature=config.temperature, 
            max_tokens=config.max_tokens
        )
    elif config.provider == "anthropic":
        return ChatAnthropic(
            model=config.model, 
            temperature=config.temperature, 
            max_tokens=config.max_tokens
        )
    elif config.provider == "ollama":
        return ChatOllama(
            model=config.model, 
            temperature=config.temperature,
            # Note: ChatOllama usually takes num_pred for max_tokens or via model options
        )
    else:
        raise NotImplementedError(f"Provider {config.provider} is not yet implemented.")
