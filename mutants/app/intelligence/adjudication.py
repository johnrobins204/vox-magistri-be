from __future__ import annotations

import copy
import math
import re
from typing import Any, TypeVar

from pydantic import BaseModel, ValidationError

from app.schemas.adjudication import (
    AdjudicationContractError,
    AdjudicationOutcome,
    AdjudicationState,
    NarratorOutcome,
    parse_adjudication_json,
)

_ContractModel = TypeVar("_ContractModel", bound=BaseModel)
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x__parse_fenced_json__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__parse_fenced_json__mutmut)
def _parse_fenced_json(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        text,
        re.DOTALL,
    )
    payload = match.group(1) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_orig(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        text,
        re.DOTALL,
    )
    payload = match.group(1) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_1(text: str, model: type[_ContractModel]) -> _ContractModel:
    if isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        text,
        re.DOTALL,
    )
    payload = match.group(1) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_2(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError(None)
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        text,
        re.DOTALL,
    )
    payload = match.group(1) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_3(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("XXcontract text must be a stringXX")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        text,
        re.DOTALL,
    )
    payload = match.group(1) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_4(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("CONTRACT TEXT MUST BE A STRING")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        text,
        re.DOTALL,
    )
    payload = match.group(1) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_5(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is not AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        text,
        re.DOTALL,
    )
    payload = match.group(1) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_6(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(None)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        text,
        re.DOTALL,
    )
    payload = match.group(1) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_7(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = None
    payload = match.group(1) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_8(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        None,
        text,
        re.DOTALL,
    )
    payload = match.group(1) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_9(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        None,
        re.DOTALL,
    )
    payload = match.group(1) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_10(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        text,
        None,
    )
    payload = match.group(1) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_11(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        text,
        re.DOTALL,
    )
    payload = match.group(1) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_12(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        re.DOTALL,
    )
    payload = match.group(1) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_13(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        text,
        )
    payload = match.group(1) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_14(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"XX[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*XX",
        text,
        re.DOTALL,
    )
    payload = match.group(1) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_15(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:JSON)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        text,
        re.DOTALL,
    )
    payload = match.group(1) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_16(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        text,
        re.DOTALL,
    )
    payload = None
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_17(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        text,
        re.DOTALL,
    )
    payload = match.group(1) if (match) and False else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_18(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        text,
        re.DOTALL,
    )
    payload = match.group(1) if (match) or True else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_19(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        text,
        re.DOTALL,
    )
    payload = match.group(None) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_20(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        text,
        re.DOTALL,
    )
    payload = match.group(2) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_21(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        text,
        re.DOTALL,
    )
    payload = match.group(1) if match else text.strip()
    try:
        return model.model_validate_json(None)
    except ValidationError as exc:
        raise AdjudicationContractError("contract validation failed") from exc


def x__parse_fenced_json__mutmut_22(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        text,
        re.DOTALL,
    )
    payload = match.group(1) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError(None) from exc


def x__parse_fenced_json__mutmut_23(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        text,
        re.DOTALL,
    )
    payload = match.group(1) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("XXcontract validation failedXX") from exc


def x__parse_fenced_json__mutmut_24(text: str, model: type[_ContractModel]) -> _ContractModel:
    if not isinstance(text, str):
        raise AdjudicationContractError("contract text must be a string")
    if model is AdjudicationOutcome:
        return parse_adjudication_json(text)
    match = re.fullmatch(
        r"[ \t\r\n]*```(?:json)?[ \t]*\r?\n(.*?)\r?\n```[ \t\r\n]*",
        text,
        re.DOTALL,
    )
    payload = match.group(1) if match else text.strip()
    try:
        return model.model_validate_json(payload)
    except ValidationError as exc:
        raise AdjudicationContractError("CONTRACT VALIDATION FAILED") from exc

mutants_x__parse_fenced_json__mutmut['_mutmut_orig'] = x__parse_fenced_json__mutmut_orig # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_1'] = x__parse_fenced_json__mutmut_1 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_2'] = x__parse_fenced_json__mutmut_2 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_3'] = x__parse_fenced_json__mutmut_3 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_4'] = x__parse_fenced_json__mutmut_4 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_5'] = x__parse_fenced_json__mutmut_5 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_6'] = x__parse_fenced_json__mutmut_6 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_7'] = x__parse_fenced_json__mutmut_7 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_8'] = x__parse_fenced_json__mutmut_8 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_9'] = x__parse_fenced_json__mutmut_9 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_10'] = x__parse_fenced_json__mutmut_10 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_11'] = x__parse_fenced_json__mutmut_11 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_12'] = x__parse_fenced_json__mutmut_12 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_13'] = x__parse_fenced_json__mutmut_13 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_14'] = x__parse_fenced_json__mutmut_14 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_15'] = x__parse_fenced_json__mutmut_15 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_16'] = x__parse_fenced_json__mutmut_16 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_17'] = x__parse_fenced_json__mutmut_17 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_18'] = x__parse_fenced_json__mutmut_18 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_19'] = x__parse_fenced_json__mutmut_19 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_20'] = x__parse_fenced_json__mutmut_20 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_21'] = x__parse_fenced_json__mutmut_21 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_22'] = x__parse_fenced_json__mutmut_22 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_23'] = x__parse_fenced_json__mutmut_23 # type: ignore # mutmut generated
mutants_x__parse_fenced_json__mutmut['x__parse_fenced_json__mutmut_24'] = x__parse_fenced_json__mutmut_24 # type: ignore # mutmut generated
mutants_x_parse_adjudicator_output__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_parse_adjudicator_output__mutmut)
def parse_adjudicator_output(text: str) -> AdjudicationOutcome:
    return _parse_fenced_json(text, AdjudicationOutcome)


def x_parse_adjudicator_output__mutmut_orig(text: str) -> AdjudicationOutcome:
    return _parse_fenced_json(text, AdjudicationOutcome)


def x_parse_adjudicator_output__mutmut_1(text: str) -> AdjudicationOutcome:
    return _parse_fenced_json(None, AdjudicationOutcome)


def x_parse_adjudicator_output__mutmut_2(text: str) -> AdjudicationOutcome:
    return _parse_fenced_json(text, None)


def x_parse_adjudicator_output__mutmut_3(text: str) -> AdjudicationOutcome:
    return _parse_fenced_json(AdjudicationOutcome)


def x_parse_adjudicator_output__mutmut_4(text: str) -> AdjudicationOutcome:
    return _parse_fenced_json(text, )

mutants_x_parse_adjudicator_output__mutmut['_mutmut_orig'] = x_parse_adjudicator_output__mutmut_orig # type: ignore # mutmut generated
mutants_x_parse_adjudicator_output__mutmut['x_parse_adjudicator_output__mutmut_1'] = x_parse_adjudicator_output__mutmut_1 # type: ignore # mutmut generated
mutants_x_parse_adjudicator_output__mutmut['x_parse_adjudicator_output__mutmut_2'] = x_parse_adjudicator_output__mutmut_2 # type: ignore # mutmut generated
mutants_x_parse_adjudicator_output__mutmut['x_parse_adjudicator_output__mutmut_3'] = x_parse_adjudicator_output__mutmut_3 # type: ignore # mutmut generated
mutants_x_parse_adjudicator_output__mutmut['x_parse_adjudicator_output__mutmut_4'] = x_parse_adjudicator_output__mutmut_4 # type: ignore # mutmut generated
mutants_x_parse_narrator_output__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_parse_narrator_output__mutmut)
def parse_narrator_output(text: str) -> NarratorOutcome:
    return _parse_fenced_json(text, NarratorOutcome)


def x_parse_narrator_output__mutmut_orig(text: str) -> NarratorOutcome:
    return _parse_fenced_json(text, NarratorOutcome)


def x_parse_narrator_output__mutmut_1(text: str) -> NarratorOutcome:
    return _parse_fenced_json(None, NarratorOutcome)


def x_parse_narrator_output__mutmut_2(text: str) -> NarratorOutcome:
    return _parse_fenced_json(text, None)


def x_parse_narrator_output__mutmut_3(text: str) -> NarratorOutcome:
    return _parse_fenced_json(NarratorOutcome)


def x_parse_narrator_output__mutmut_4(text: str) -> NarratorOutcome:
    return _parse_fenced_json(text, )

mutants_x_parse_narrator_output__mutmut['_mutmut_orig'] = x_parse_narrator_output__mutmut_orig # type: ignore # mutmut generated
mutants_x_parse_narrator_output__mutmut['x_parse_narrator_output__mutmut_1'] = x_parse_narrator_output__mutmut_1 # type: ignore # mutmut generated
mutants_x_parse_narrator_output__mutmut['x_parse_narrator_output__mutmut_2'] = x_parse_narrator_output__mutmut_2 # type: ignore # mutmut generated
mutants_x_parse_narrator_output__mutmut['x_parse_narrator_output__mutmut_3'] = x_parse_narrator_output__mutmut_3 # type: ignore # mutmut generated
mutants_x_parse_narrator_output__mutmut['x_parse_narrator_output__mutmut_4'] = x_parse_narrator_output__mutmut_4 # type: ignore # mutmut generated
mutants_x__reject_non_json__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__reject_non_json__mutmut)
def _reject_non_json(value: Any, location: str = "state") -> None:
    if value is None or isinstance(value, str | bool):
        return
    if isinstance(value, int) and not isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(value):
            return
        raise ValueError(f"{location} contains a non-JSON number")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _reject_non_json(item, f"{location}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{location} contains a non-string key")
            _reject_non_json(item, f"{location}.{key}")
        return
    raise ValueError(f"{location} contains a non-JSON value")


def x__reject_non_json__mutmut_orig(value: Any, location: str = "state") -> None:
    if value is None or isinstance(value, str | bool):
        return
    if isinstance(value, int) and not isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(value):
            return
        raise ValueError(f"{location} contains a non-JSON number")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _reject_non_json(item, f"{location}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{location} contains a non-string key")
            _reject_non_json(item, f"{location}.{key}")
        return
    raise ValueError(f"{location} contains a non-JSON value")


def x__reject_non_json__mutmut_1(value: Any, location: str = "XXstateXX") -> None:
    if value is None or isinstance(value, str | bool):
        return
    if isinstance(value, int) and not isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(value):
            return
        raise ValueError(f"{location} contains a non-JSON number")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _reject_non_json(item, f"{location}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{location} contains a non-string key")
            _reject_non_json(item, f"{location}.{key}")
        return
    raise ValueError(f"{location} contains a non-JSON value")


def x__reject_non_json__mutmut_2(value: Any, location: str = "STATE") -> None:
    if value is None or isinstance(value, str | bool):
        return
    if isinstance(value, int) and not isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(value):
            return
        raise ValueError(f"{location} contains a non-JSON number")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _reject_non_json(item, f"{location}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{location} contains a non-string key")
            _reject_non_json(item, f"{location}.{key}")
        return
    raise ValueError(f"{location} contains a non-JSON value")


def x__reject_non_json__mutmut_3(value: Any, location: str = "state") -> None:
    if value is None and isinstance(value, str | bool):
        return
    if isinstance(value, int) and not isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(value):
            return
        raise ValueError(f"{location} contains a non-JSON number")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _reject_non_json(item, f"{location}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{location} contains a non-string key")
            _reject_non_json(item, f"{location}.{key}")
        return
    raise ValueError(f"{location} contains a non-JSON value")


def x__reject_non_json__mutmut_4(value: Any, location: str = "state") -> None:
    if value is not None or isinstance(value, str | bool):
        return
    if isinstance(value, int) and not isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(value):
            return
        raise ValueError(f"{location} contains a non-JSON number")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _reject_non_json(item, f"{location}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{location} contains a non-string key")
            _reject_non_json(item, f"{location}.{key}")
        return
    raise ValueError(f"{location} contains a non-JSON value")


def x__reject_non_json__mutmut_5(value: Any, location: str = "state") -> None:
    if value is None or isinstance(value, str | bool):
        return
    if isinstance(value, int) or not isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(value):
            return
        raise ValueError(f"{location} contains a non-JSON number")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _reject_non_json(item, f"{location}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{location} contains a non-string key")
            _reject_non_json(item, f"{location}.{key}")
        return
    raise ValueError(f"{location} contains a non-JSON value")


def x__reject_non_json__mutmut_6(value: Any, location: str = "state") -> None:
    if value is None or isinstance(value, str | bool):
        return
    if isinstance(value, int) and isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(value):
            return
        raise ValueError(f"{location} contains a non-JSON number")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _reject_non_json(item, f"{location}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{location} contains a non-string key")
            _reject_non_json(item, f"{location}.{key}")
        return
    raise ValueError(f"{location} contains a non-JSON value")


def x__reject_non_json__mutmut_7(value: Any, location: str = "state") -> None:
    if value is None or isinstance(value, str | bool):
        return
    if isinstance(value, int) and not isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(None):
            return
        raise ValueError(f"{location} contains a non-JSON number")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _reject_non_json(item, f"{location}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{location} contains a non-string key")
            _reject_non_json(item, f"{location}.{key}")
        return
    raise ValueError(f"{location} contains a non-JSON value")


def x__reject_non_json__mutmut_8(value: Any, location: str = "state") -> None:
    if value is None or isinstance(value, str | bool):
        return
    if isinstance(value, int) and not isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(value):
            return
        raise ValueError(None)
    if isinstance(value, list):
        for index, item in enumerate(value):
            _reject_non_json(item, f"{location}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{location} contains a non-string key")
            _reject_non_json(item, f"{location}.{key}")
        return
    raise ValueError(f"{location} contains a non-JSON value")


def x__reject_non_json__mutmut_9(value: Any, location: str = "state") -> None:
    if value is None or isinstance(value, str | bool):
        return
    if isinstance(value, int) and not isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(value):
            return
        raise ValueError(f"{location} contains a non-JSON number")
    if isinstance(value, list):
        for index, item in enumerate(None):
            _reject_non_json(item, f"{location}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{location} contains a non-string key")
            _reject_non_json(item, f"{location}.{key}")
        return
    raise ValueError(f"{location} contains a non-JSON value")


def x__reject_non_json__mutmut_10(value: Any, location: str = "state") -> None:
    if value is None or isinstance(value, str | bool):
        return
    if isinstance(value, int) and not isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(value):
            return
        raise ValueError(f"{location} contains a non-JSON number")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _reject_non_json(None, f"{location}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{location} contains a non-string key")
            _reject_non_json(item, f"{location}.{key}")
        return
    raise ValueError(f"{location} contains a non-JSON value")


def x__reject_non_json__mutmut_11(value: Any, location: str = "state") -> None:
    if value is None or isinstance(value, str | bool):
        return
    if isinstance(value, int) and not isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(value):
            return
        raise ValueError(f"{location} contains a non-JSON number")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _reject_non_json(item, None)
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{location} contains a non-string key")
            _reject_non_json(item, f"{location}.{key}")
        return
    raise ValueError(f"{location} contains a non-JSON value")


def x__reject_non_json__mutmut_12(value: Any, location: str = "state") -> None:
    if value is None or isinstance(value, str | bool):
        return
    if isinstance(value, int) and not isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(value):
            return
        raise ValueError(f"{location} contains a non-JSON number")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _reject_non_json(f"{location}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{location} contains a non-string key")
            _reject_non_json(item, f"{location}.{key}")
        return
    raise ValueError(f"{location} contains a non-JSON value")


def x__reject_non_json__mutmut_13(value: Any, location: str = "state") -> None:
    if value is None or isinstance(value, str | bool):
        return
    if isinstance(value, int) and not isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(value):
            return
        raise ValueError(f"{location} contains a non-JSON number")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _reject_non_json(item, )
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{location} contains a non-string key")
            _reject_non_json(item, f"{location}.{key}")
        return
    raise ValueError(f"{location} contains a non-JSON value")


def x__reject_non_json__mutmut_14(value: Any, location: str = "state") -> None:
    if value is None or isinstance(value, str | bool):
        return
    if isinstance(value, int) and not isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(value):
            return
        raise ValueError(f"{location} contains a non-JSON number")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _reject_non_json(item, f"{location}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if isinstance(key, str):
                raise ValueError(f"{location} contains a non-string key")
            _reject_non_json(item, f"{location}.{key}")
        return
    raise ValueError(f"{location} contains a non-JSON value")


def x__reject_non_json__mutmut_15(value: Any, location: str = "state") -> None:
    if value is None or isinstance(value, str | bool):
        return
    if isinstance(value, int) and not isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(value):
            return
        raise ValueError(f"{location} contains a non-JSON number")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _reject_non_json(item, f"{location}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(None)
            _reject_non_json(item, f"{location}.{key}")
        return
    raise ValueError(f"{location} contains a non-JSON value")


def x__reject_non_json__mutmut_16(value: Any, location: str = "state") -> None:
    if value is None or isinstance(value, str | bool):
        return
    if isinstance(value, int) and not isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(value):
            return
        raise ValueError(f"{location} contains a non-JSON number")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _reject_non_json(item, f"{location}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{location} contains a non-string key")
            _reject_non_json(None, f"{location}.{key}")
        return
    raise ValueError(f"{location} contains a non-JSON value")


def x__reject_non_json__mutmut_17(value: Any, location: str = "state") -> None:
    if value is None or isinstance(value, str | bool):
        return
    if isinstance(value, int) and not isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(value):
            return
        raise ValueError(f"{location} contains a non-JSON number")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _reject_non_json(item, f"{location}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{location} contains a non-string key")
            _reject_non_json(item, None)
        return
    raise ValueError(f"{location} contains a non-JSON value")


def x__reject_non_json__mutmut_18(value: Any, location: str = "state") -> None:
    if value is None or isinstance(value, str | bool):
        return
    if isinstance(value, int) and not isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(value):
            return
        raise ValueError(f"{location} contains a non-JSON number")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _reject_non_json(item, f"{location}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{location} contains a non-string key")
            _reject_non_json(f"{location}.{key}")
        return
    raise ValueError(f"{location} contains a non-JSON value")


def x__reject_non_json__mutmut_19(value: Any, location: str = "state") -> None:
    if value is None or isinstance(value, str | bool):
        return
    if isinstance(value, int) and not isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(value):
            return
        raise ValueError(f"{location} contains a non-JSON number")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _reject_non_json(item, f"{location}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{location} contains a non-string key")
            _reject_non_json(item, )
        return
    raise ValueError(f"{location} contains a non-JSON value")


def x__reject_non_json__mutmut_20(value: Any, location: str = "state") -> None:
    if value is None or isinstance(value, str | bool):
        return
    if isinstance(value, int) and not isinstance(value, bool):
        return
    if isinstance(value, float):
        if math.isfinite(value):
            return
        raise ValueError(f"{location} contains a non-JSON number")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _reject_non_json(item, f"{location}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{location} contains a non-string key")
            _reject_non_json(item, f"{location}.{key}")
        return
    raise ValueError(None)

mutants_x__reject_non_json__mutmut['_mutmut_orig'] = x__reject_non_json__mutmut_orig # type: ignore # mutmut generated
mutants_x__reject_non_json__mutmut['x__reject_non_json__mutmut_1'] = x__reject_non_json__mutmut_1 # type: ignore # mutmut generated
mutants_x__reject_non_json__mutmut['x__reject_non_json__mutmut_2'] = x__reject_non_json__mutmut_2 # type: ignore # mutmut generated
mutants_x__reject_non_json__mutmut['x__reject_non_json__mutmut_3'] = x__reject_non_json__mutmut_3 # type: ignore # mutmut generated
mutants_x__reject_non_json__mutmut['x__reject_non_json__mutmut_4'] = x__reject_non_json__mutmut_4 # type: ignore # mutmut generated
mutants_x__reject_non_json__mutmut['x__reject_non_json__mutmut_5'] = x__reject_non_json__mutmut_5 # type: ignore # mutmut generated
mutants_x__reject_non_json__mutmut['x__reject_non_json__mutmut_6'] = x__reject_non_json__mutmut_6 # type: ignore # mutmut generated
mutants_x__reject_non_json__mutmut['x__reject_non_json__mutmut_7'] = x__reject_non_json__mutmut_7 # type: ignore # mutmut generated
mutants_x__reject_non_json__mutmut['x__reject_non_json__mutmut_8'] = x__reject_non_json__mutmut_8 # type: ignore # mutmut generated
mutants_x__reject_non_json__mutmut['x__reject_non_json__mutmut_9'] = x__reject_non_json__mutmut_9 # type: ignore # mutmut generated
mutants_x__reject_non_json__mutmut['x__reject_non_json__mutmut_10'] = x__reject_non_json__mutmut_10 # type: ignore # mutmut generated
mutants_x__reject_non_json__mutmut['x__reject_non_json__mutmut_11'] = x__reject_non_json__mutmut_11 # type: ignore # mutmut generated
mutants_x__reject_non_json__mutmut['x__reject_non_json__mutmut_12'] = x__reject_non_json__mutmut_12 # type: ignore # mutmut generated
mutants_x__reject_non_json__mutmut['x__reject_non_json__mutmut_13'] = x__reject_non_json__mutmut_13 # type: ignore # mutmut generated
mutants_x__reject_non_json__mutmut['x__reject_non_json__mutmut_14'] = x__reject_non_json__mutmut_14 # type: ignore # mutmut generated
mutants_x__reject_non_json__mutmut['x__reject_non_json__mutmut_15'] = x__reject_non_json__mutmut_15 # type: ignore # mutmut generated
mutants_x__reject_non_json__mutmut['x__reject_non_json__mutmut_16'] = x__reject_non_json__mutmut_16 # type: ignore # mutmut generated
mutants_x__reject_non_json__mutmut['x__reject_non_json__mutmut_17'] = x__reject_non_json__mutmut_17 # type: ignore # mutmut generated
mutants_x__reject_non_json__mutmut['x__reject_non_json__mutmut_18'] = x__reject_non_json__mutmut_18 # type: ignore # mutmut generated
mutants_x__reject_non_json__mutmut['x__reject_non_json__mutmut_19'] = x__reject_non_json__mutmut_19 # type: ignore # mutmut generated
mutants_x__reject_non_json__mutmut['x__reject_non_json__mutmut_20'] = x__reject_non_json__mutmut_20 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_assemble_adjudication_state__mutmut)
def assemble_adjudication_state(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_orig(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_1(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is not None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_2(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = None
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_3(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = None
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_4(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = "XXXX"
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_5(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = None
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_6(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError(None)

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_7(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("XXprompt must be a stringXX")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_8(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("PROMPT MUST BE A STRING")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_9(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is not None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_10(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = None
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_11(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = None
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_12(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(None)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_13(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.copy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_14(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError(None)

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_15(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("XXcommitted_turn must be a dictionaryXX")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_16(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("COMMITTED_TURN MUST BE A DICTIONARY")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_17(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is not None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_18(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = None
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_19(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = None
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_20(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(None)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_21(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.copy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_22(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError(None)

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_23(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("XXaction_evidence must be a listXX")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_24(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("ACTION_EVIDENCE MUST BE A LIST")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_25(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = None
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_26(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if (encounter is None) and False else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_27(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if (encounter is None) or True else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_28(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is not None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_29(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(None)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_30(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.copy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_31(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = None
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_32(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if (character is None) and False else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_33(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if (character is None) or True else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_34(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is not None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_35(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(None)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_36(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.copy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_37(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = None

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_38(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if (player_intent is None) and False else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_39(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if (player_intent is None) or True else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_40(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is not None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_41(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(None)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_42(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.copy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_43(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("XXpromptXX", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_44(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("PROMPT", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_45(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("XXplayer_intentXX", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_46(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("PLAYER_INTENT", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_47(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("XXcommitted_turnXX", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_48(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("COMMITTED_TURN", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_49(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("XXaction_evidenceXX", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_50(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("ACTION_EVIDENCE", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_51(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("XXencounterXX", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_52(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("ENCOUNTER", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_53(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("XXcharacterXX", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_54(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("CHARACTER", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_55(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(None, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_56(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, None)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_57(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_58(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, )

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_59(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_60(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError(None)
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_61(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("XXencounter must be a dictionary or NoneXX")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_62(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or none")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_63(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("ENCOUNTER MUST BE A DICTIONARY OR NONE")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_64(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_65(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError(None)
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_66(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("XXcharacter must be a dictionary or NoneXX")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_67(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or none")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_68(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("CHARACTER MUST BE A DICTIONARY OR NONE")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_69(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) >= 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_70(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 21:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_71(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError(None)
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_72(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("XXaction_evidence exceeds 20 entriesXX")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_73(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("ACTION_EVIDENCE EXCEEDS 20 ENTRIES")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_74(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(None):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_75(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_76(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError(None)

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_77(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("XXaction_evidence entries must be dictionariesXX")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_78(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("ACTION_EVIDENCE ENTRIES MUST BE DICTIONARIES")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_79(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=None,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_80(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=None,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_81(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=None,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_82(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=None,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_83(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=None,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_84(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=None,
    )


def x_assemble_adjudication_state__mutmut_85(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_86(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_87(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_88(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        encounter=encounter_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_89(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        character=character_copy,
    )


def x_assemble_adjudication_state__mutmut_90(
    prompt: str | dict[str, Any],
    committed_turn: dict[str, Any] | None = None,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
    *,
    player_intent: Any = None,
) -> AdjudicationState:
    if isinstance(prompt, dict):
        if player_intent is None:
            player_intent = prompt
        prompt_text = ""
    elif isinstance(prompt, str):
        prompt_text = prompt
    else:
        raise ValueError("prompt must be a string")

    if committed_turn is None:
        committed_copy: dict[str, Any] = {}
    elif isinstance(committed_turn, dict):
        committed_copy = copy.deepcopy(committed_turn)
    else:
        raise ValueError("committed_turn must be a dictionary")

    if action_evidence is None:
        evidence_copy: list[dict[str, Any]] = []
    elif isinstance(action_evidence, list):
        evidence_copy = copy.deepcopy(action_evidence)
    else:
        raise ValueError("action_evidence must be a list")

    encounter_copy = {} if encounter is None else copy.deepcopy(encounter)
    character_copy = {} if character is None else copy.deepcopy(character)
    intent_copy = {} if player_intent is None else copy.deepcopy(player_intent)

    for name, value in (
        ("prompt", prompt_text),
        ("player_intent", intent_copy),
        ("committed_turn", committed_copy),
        ("action_evidence", evidence_copy),
        ("encounter", encounter_copy),
        ("character", character_copy),
    ):
        _reject_non_json(value, name)

    if not isinstance(encounter_copy, dict):
        raise ValueError("encounter must be a dictionary or None")
    if not isinstance(character_copy, dict):
        raise ValueError("character must be a dictionary or None")
    if len(evidence_copy) > 20:
        raise ValueError("action_evidence exceeds 20 entries")
    if any(not isinstance(item, dict) for item in evidence_copy):
        raise ValueError("action_evidence entries must be dictionaries")

    return AdjudicationState(
        prompt=prompt_text,
        player_intent=intent_copy,
        committed_turn=committed_copy,
        action_evidence=evidence_copy,
        encounter=encounter_copy,
        )

mutants_x_assemble_adjudication_state__mutmut['_mutmut_orig'] = x_assemble_adjudication_state__mutmut_orig # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_1'] = x_assemble_adjudication_state__mutmut_1 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_2'] = x_assemble_adjudication_state__mutmut_2 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_3'] = x_assemble_adjudication_state__mutmut_3 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_4'] = x_assemble_adjudication_state__mutmut_4 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_5'] = x_assemble_adjudication_state__mutmut_5 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_6'] = x_assemble_adjudication_state__mutmut_6 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_7'] = x_assemble_adjudication_state__mutmut_7 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_8'] = x_assemble_adjudication_state__mutmut_8 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_9'] = x_assemble_adjudication_state__mutmut_9 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_10'] = x_assemble_adjudication_state__mutmut_10 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_11'] = x_assemble_adjudication_state__mutmut_11 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_12'] = x_assemble_adjudication_state__mutmut_12 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_13'] = x_assemble_adjudication_state__mutmut_13 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_14'] = x_assemble_adjudication_state__mutmut_14 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_15'] = x_assemble_adjudication_state__mutmut_15 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_16'] = x_assemble_adjudication_state__mutmut_16 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_17'] = x_assemble_adjudication_state__mutmut_17 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_18'] = x_assemble_adjudication_state__mutmut_18 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_19'] = x_assemble_adjudication_state__mutmut_19 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_20'] = x_assemble_adjudication_state__mutmut_20 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_21'] = x_assemble_adjudication_state__mutmut_21 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_22'] = x_assemble_adjudication_state__mutmut_22 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_23'] = x_assemble_adjudication_state__mutmut_23 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_24'] = x_assemble_adjudication_state__mutmut_24 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_25'] = x_assemble_adjudication_state__mutmut_25 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_26'] = x_assemble_adjudication_state__mutmut_26 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_27'] = x_assemble_adjudication_state__mutmut_27 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_28'] = x_assemble_adjudication_state__mutmut_28 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_29'] = x_assemble_adjudication_state__mutmut_29 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_30'] = x_assemble_adjudication_state__mutmut_30 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_31'] = x_assemble_adjudication_state__mutmut_31 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_32'] = x_assemble_adjudication_state__mutmut_32 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_33'] = x_assemble_adjudication_state__mutmut_33 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_34'] = x_assemble_adjudication_state__mutmut_34 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_35'] = x_assemble_adjudication_state__mutmut_35 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_36'] = x_assemble_adjudication_state__mutmut_36 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_37'] = x_assemble_adjudication_state__mutmut_37 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_38'] = x_assemble_adjudication_state__mutmut_38 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_39'] = x_assemble_adjudication_state__mutmut_39 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_40'] = x_assemble_adjudication_state__mutmut_40 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_41'] = x_assemble_adjudication_state__mutmut_41 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_42'] = x_assemble_adjudication_state__mutmut_42 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_43'] = x_assemble_adjudication_state__mutmut_43 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_44'] = x_assemble_adjudication_state__mutmut_44 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_45'] = x_assemble_adjudication_state__mutmut_45 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_46'] = x_assemble_adjudication_state__mutmut_46 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_47'] = x_assemble_adjudication_state__mutmut_47 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_48'] = x_assemble_adjudication_state__mutmut_48 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_49'] = x_assemble_adjudication_state__mutmut_49 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_50'] = x_assemble_adjudication_state__mutmut_50 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_51'] = x_assemble_adjudication_state__mutmut_51 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_52'] = x_assemble_adjudication_state__mutmut_52 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_53'] = x_assemble_adjudication_state__mutmut_53 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_54'] = x_assemble_adjudication_state__mutmut_54 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_55'] = x_assemble_adjudication_state__mutmut_55 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_56'] = x_assemble_adjudication_state__mutmut_56 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_57'] = x_assemble_adjudication_state__mutmut_57 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_58'] = x_assemble_adjudication_state__mutmut_58 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_59'] = x_assemble_adjudication_state__mutmut_59 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_60'] = x_assemble_adjudication_state__mutmut_60 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_61'] = x_assemble_adjudication_state__mutmut_61 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_62'] = x_assemble_adjudication_state__mutmut_62 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_63'] = x_assemble_adjudication_state__mutmut_63 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_64'] = x_assemble_adjudication_state__mutmut_64 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_65'] = x_assemble_adjudication_state__mutmut_65 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_66'] = x_assemble_adjudication_state__mutmut_66 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_67'] = x_assemble_adjudication_state__mutmut_67 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_68'] = x_assemble_adjudication_state__mutmut_68 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_69'] = x_assemble_adjudication_state__mutmut_69 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_70'] = x_assemble_adjudication_state__mutmut_70 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_71'] = x_assemble_adjudication_state__mutmut_71 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_72'] = x_assemble_adjudication_state__mutmut_72 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_73'] = x_assemble_adjudication_state__mutmut_73 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_74'] = x_assemble_adjudication_state__mutmut_74 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_75'] = x_assemble_adjudication_state__mutmut_75 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_76'] = x_assemble_adjudication_state__mutmut_76 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_77'] = x_assemble_adjudication_state__mutmut_77 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_78'] = x_assemble_adjudication_state__mutmut_78 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_79'] = x_assemble_adjudication_state__mutmut_79 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_80'] = x_assemble_adjudication_state__mutmut_80 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_81'] = x_assemble_adjudication_state__mutmut_81 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_82'] = x_assemble_adjudication_state__mutmut_82 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_83'] = x_assemble_adjudication_state__mutmut_83 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_84'] = x_assemble_adjudication_state__mutmut_84 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_85'] = x_assemble_adjudication_state__mutmut_85 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_86'] = x_assemble_adjudication_state__mutmut_86 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_87'] = x_assemble_adjudication_state__mutmut_87 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_88'] = x_assemble_adjudication_state__mutmut_88 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_89'] = x_assemble_adjudication_state__mutmut_89 # type: ignore # mutmut generated
mutants_x_assemble_adjudication_state__mutmut['x_assemble_adjudication_state__mutmut_90'] = x_assemble_adjudication_state__mutmut_90 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_assemble_last_turn_adjudication_state__mutmut)
def assemble_last_turn_adjudication_state(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_orig(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_1(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = None
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_2(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if (isinstance(committed_turn, dict)) and False else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_3(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if (isinstance(committed_turn, dict)) or True else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_4(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(None) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_5(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.copy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_6(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is not None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_7(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = None
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_8(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if (isinstance(turn.get("turn"), dict)) and False else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_9(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if (isinstance(turn.get("turn"), dict)) or True else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_10(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get(None) if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_11(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("XXturnXX") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_12(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("TURN") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_13(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = None
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_14(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get(None)
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_15(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("XXoutcomesXX")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_16(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("OUTCOMES")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_17(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = None
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_18(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if (isinstance(raw, list)) and False else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_19(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if (isinstance(raw, list)) or True else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_20(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(None) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_21(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = None
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_22(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "XXNarrate the latest committed turn.XX"
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_23(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_24(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "NARRATE THE LATEST COMMITTED TURN."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_25(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        None,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_26(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=None,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_27(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=None,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_28(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=None,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_29(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=None,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_30(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent=None,
    )


def x_assemble_last_turn_adjudication_state__mutmut_31(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_32(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_33(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_34(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        character=character,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_35(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        player_intent={"explicit": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_36(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        )


def x_assemble_last_turn_adjudication_state__mutmut_37(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"XXexplicitXX": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_38(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"EXPLICIT": "narrate-last-turn"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_39(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "XXnarrate-last-turnXX"},
    )


def x_assemble_last_turn_adjudication_state__mutmut_40(
    committed_turn: dict[str, Any],
    *,
    action_evidence: list[dict[str, Any]] | None = None,
    encounter: dict[str, Any] | None = None,
    character: dict[str, Any] | None = None,
) -> AdjudicationState:
    """Copy committed evidence for read-only explicit last-turn narration."""
    turn = copy.deepcopy(committed_turn) if isinstance(committed_turn, dict) else {}
    if action_evidence is None:
        turn_payload = turn.get("turn") if isinstance(turn.get("turn"), dict) else {}
        raw = turn_payload.get("outcomes")
        action_evidence = list(raw) if isinstance(raw, list) else []
    prompt = "Narrate the latest committed turn."
    return assemble_adjudication_state(
        prompt,
        committed_turn=turn,
        action_evidence=action_evidence,
        encounter=encounter,
        character=character,
        player_intent={"explicit": "NARRATE-LAST-TURN"},
    )

mutants_x_assemble_last_turn_adjudication_state__mutmut['_mutmut_orig'] = x_assemble_last_turn_adjudication_state__mutmut_orig # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_1'] = x_assemble_last_turn_adjudication_state__mutmut_1 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_2'] = x_assemble_last_turn_adjudication_state__mutmut_2 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_3'] = x_assemble_last_turn_adjudication_state__mutmut_3 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_4'] = x_assemble_last_turn_adjudication_state__mutmut_4 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_5'] = x_assemble_last_turn_adjudication_state__mutmut_5 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_6'] = x_assemble_last_turn_adjudication_state__mutmut_6 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_7'] = x_assemble_last_turn_adjudication_state__mutmut_7 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_8'] = x_assemble_last_turn_adjudication_state__mutmut_8 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_9'] = x_assemble_last_turn_adjudication_state__mutmut_9 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_10'] = x_assemble_last_turn_adjudication_state__mutmut_10 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_11'] = x_assemble_last_turn_adjudication_state__mutmut_11 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_12'] = x_assemble_last_turn_adjudication_state__mutmut_12 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_13'] = x_assemble_last_turn_adjudication_state__mutmut_13 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_14'] = x_assemble_last_turn_adjudication_state__mutmut_14 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_15'] = x_assemble_last_turn_adjudication_state__mutmut_15 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_16'] = x_assemble_last_turn_adjudication_state__mutmut_16 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_17'] = x_assemble_last_turn_adjudication_state__mutmut_17 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_18'] = x_assemble_last_turn_adjudication_state__mutmut_18 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_19'] = x_assemble_last_turn_adjudication_state__mutmut_19 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_20'] = x_assemble_last_turn_adjudication_state__mutmut_20 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_21'] = x_assemble_last_turn_adjudication_state__mutmut_21 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_22'] = x_assemble_last_turn_adjudication_state__mutmut_22 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_23'] = x_assemble_last_turn_adjudication_state__mutmut_23 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_24'] = x_assemble_last_turn_adjudication_state__mutmut_24 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_25'] = x_assemble_last_turn_adjudication_state__mutmut_25 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_26'] = x_assemble_last_turn_adjudication_state__mutmut_26 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_27'] = x_assemble_last_turn_adjudication_state__mutmut_27 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_28'] = x_assemble_last_turn_adjudication_state__mutmut_28 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_29'] = x_assemble_last_turn_adjudication_state__mutmut_29 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_30'] = x_assemble_last_turn_adjudication_state__mutmut_30 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_31'] = x_assemble_last_turn_adjudication_state__mutmut_31 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_32'] = x_assemble_last_turn_adjudication_state__mutmut_32 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_33'] = x_assemble_last_turn_adjudication_state__mutmut_33 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_34'] = x_assemble_last_turn_adjudication_state__mutmut_34 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_35'] = x_assemble_last_turn_adjudication_state__mutmut_35 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_36'] = x_assemble_last_turn_adjudication_state__mutmut_36 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_37'] = x_assemble_last_turn_adjudication_state__mutmut_37 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_38'] = x_assemble_last_turn_adjudication_state__mutmut_38 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_39'] = x_assemble_last_turn_adjudication_state__mutmut_39 # type: ignore # mutmut generated
mutants_x_assemble_last_turn_adjudication_state__mutmut['x_assemble_last_turn_adjudication_state__mutmut_40'] = x_assemble_last_turn_adjudication_state__mutmut_40 # type: ignore # mutmut generated


__all__ = [
    "AdjudicationContractError",
    "assemble_adjudication_state",
    "assemble_last_turn_adjudication_state",
    "parse_adjudicator_output",
    "parse_narrator_output",
]
