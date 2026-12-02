from inspect import signature
from typing import get_type_hints

from app.services.inference_service import OllamaInferenceService
from app.type_defs import InferenceService


def test_inference_service_protocol_exposes_generate():
    hints = get_type_hints(InferenceService.generate)

    assert list(signature(InferenceService.generate).parameters) == ["self", "prompt"]
    assert hints == {"prompt": str, "return": str}
    assert callable(OllamaInferenceService.generate)
