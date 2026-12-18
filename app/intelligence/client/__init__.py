"""Intelligence client package: contract, private-loop runtime, and Ollama adapter."""

from app.intelligence.client.contracts import IntelligenceClient, IntelligenceError
from app.intelligence.client.ollama import OllamaClient
from app.intelligence.client.options import ChatRequestOptions, ModelOptions

__all__ = [
    "ChatRequestOptions",
    "IntelligenceClient",
    "IntelligenceError",
    "ModelOptions",
    "OllamaClient",
]
