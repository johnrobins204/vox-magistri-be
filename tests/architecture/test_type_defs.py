from inspect import signature
from typing import get_type_hints

from app.services.inference_service import OllamaInferenceService
from app.type_defs import InferenceService


def test_inference_service_protocol_exposes_generate():
    from typing import Any

    from app.type_defs import InferenceRole

    hints = get_type_hints(InferenceService.generate)

    assert list(signature(InferenceService.generate).parameters) == [
        "self",
        "prompt",
        "role",
        "request_options",
    ]
    assert hints == {
        "prompt": str,
        "role": InferenceRole,
        "request_options": Any | None,
        "return": str,
    }
    assert callable(OllamaInferenceService.generate)
