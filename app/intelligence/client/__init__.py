"""Intelligence client package: contract, private-loop runtime, and Ollama adapter."""

from app.intelligence.client.contracts import IntelligenceClient, IntelligenceError
from app.intelligence.client.ollama import OllamaClient

__all__ = ["IntelligenceClient", "IntelligenceError", "OllamaClient"]
