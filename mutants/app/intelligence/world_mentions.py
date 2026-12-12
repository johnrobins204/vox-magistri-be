"""Deterministic world-mention detection for post-reply mining (SPEC-0019, REQ-0028).

Pure and stdlib-only (PAT-ARCH-012 rule 4): no store, HTTP, model client or logging. The
worker passes known entities (all statuses) and the caller stop list; the detector returns
which known entities the text names and which capitalised phrases are proposed as new
world entities. Rules are in SPEC-0019 WP-3.
"""

import re
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass

_PRONOUNS = tuple(
    "I me my mine we us our ours you your yours he him his she her hers it its they them "
    "their theirs this that these those who whom whose what which someone something anyone "
    "everyone nothing everything".split()
)
_OPENERS = tuple(
    "A An The And But Or Nor So Yet Then As When While Where If Because There Here Behind "
    "Before After Beneath Above Below Under Over Inside Outside Near Across From With Without "
    "In On At By For To Of Into Through Along Around Suddenly Meanwhile Still Now Make See "
    "Take Look No Yes Not Also Only Just All Each Every Some Both Oh".split()
)
_WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
_GODS = ("God", "Gods")
_ABILITIES = ("Strength", "Dexterity", "Constitution", "Intelligence", "Wisdom", "Charisma")
_SKILLS = (
    "Acrobatics Arcana Athletics Deception History Insight Intimidation Investigation "
    "Medicine Nature Perception Performance Persuasion Religion Stealth Survival".split()
)
_CONDITIONS = (
    "Blinded Charmed Deafened Exhausted Frightened Grappled Incapacitated Invisible "
    "Paralyzed Petrified Poisoned Prone Restrained Stunned Unconscious".split()
)

BUILTIN_STOP_WORDS: tuple[str, ...] = (
    *_PRONOUNS,
    *_OPENERS,
    *_WEEKDAYS,
    *_GODS,
    *_ABILITIES,
    *_SKILLS,
    *_CONDITIONS,
)
BUILTIN_STOP_PHRASES: tuple[str, ...] = (
    "Player's Handbook",
    "Dungeon Master",
    "Monster Manual",
    "Animal Handling",
    "Sleight of Hand",
)
TITLE_WORDS: tuple[str, ...] = (
    "Lord",
    "Lady",
    "Sir",
    "Captain",
    "King",
    "Queen",
    "Master",
    "Mistress",
    "Elder",
    "Brother",
    "Sister",
)

_TITLES = frozenset(t.casefold() for t in TITLE_WORDS)
_TOKEN = re.compile(r"[a-z0-9]+")
_WORD = re.compile(r"[A-Za-z]+(?:['’-][A-Za-z]+)*(?:(?<=s)['’](?=\s[A-Z]))?")
_POSSESSIVE = re.compile(r"['’][sS]\Z")
_SENTENCE_BREAK = re.compile(r'[.!?]["\'“”‘’]*(?=\s|\Z)|\n')
_SENTENCE_MARKS = " \t\"'“”‘’*_`#>"
_MAX_RUN_WORDS = 4
_MIN_SINGLE_CHARS = 3
_MAX_SNIPPET = 160

_CAP = "cap"
_CONN = "conn"
_OTHER = "other"
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


@dataclass(frozen=True)
class Candidate:
    name: str
    kind: str
    snippet: str
    context: str
    count: int


@dataclass(frozen=True)
class Detection:
    matched_ids: tuple[str, ...]
    candidates: tuple[Candidate, ...]


@dataclass
class _Tally:
    name: str
    first: int
    count: int = 0
    single: bool = True
    plain: bool = False  # a single-word occurrence that is not sentence-initial
mutants_x__tokens__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__tokens__mutmut)
def _tokens(text: str) -> tuple[str, ...]:
    return tuple(_TOKEN.findall(text.casefold()))


def x__tokens__mutmut_orig(text: str) -> tuple[str, ...]:
    return tuple(_TOKEN.findall(text.casefold()))


def x__tokens__mutmut_1(text: str) -> tuple[str, ...]:
    return tuple(None)


def x__tokens__mutmut_2(text: str) -> tuple[str, ...]:
    return tuple(_TOKEN.findall(None))

mutants_x__tokens__mutmut['_mutmut_orig'] = x__tokens__mutmut_orig # type: ignore # mutmut generated
mutants_x__tokens__mutmut['x__tokens__mutmut_1'] = x__tokens__mutmut_1 # type: ignore # mutmut generated
mutants_x__tokens__mutmut['x__tokens__mutmut_2'] = x__tokens__mutmut_2 # type: ignore # mutmut generated
mutants_x__head__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__head__mutmut)
def _head(word: str) -> str:
    tokens = _tokens(word)
    return tokens[0] if tokens else ""


def x__head__mutmut_orig(word: str) -> str:
    tokens = _tokens(word)
    return tokens[0] if tokens else ""


def x__head__mutmut_1(word: str) -> str:
    tokens = None
    return tokens[0] if tokens else ""


def x__head__mutmut_2(word: str) -> str:
    tokens = _tokens(None)
    return tokens[0] if tokens else ""


def x__head__mutmut_3(word: str) -> str:
    tokens = _tokens(word)
    return tokens[0] if (tokens) and False else ""


def x__head__mutmut_4(word: str) -> str:
    tokens = _tokens(word)
    return tokens[0] if (tokens) or True else ""


def x__head__mutmut_5(word: str) -> str:
    tokens = _tokens(word)
    return tokens[1] if tokens else ""


def x__head__mutmut_6(word: str) -> str:
    tokens = _tokens(word)
    return tokens[0] if tokens else "XXXX"

mutants_x__head__mutmut['_mutmut_orig'] = x__head__mutmut_orig # type: ignore # mutmut generated
mutants_x__head__mutmut['x__head__mutmut_1'] = x__head__mutmut_1 # type: ignore # mutmut generated
mutants_x__head__mutmut['x__head__mutmut_2'] = x__head__mutmut_2 # type: ignore # mutmut generated
mutants_x__head__mutmut['x__head__mutmut_3'] = x__head__mutmut_3 # type: ignore # mutmut generated
mutants_x__head__mutmut['x__head__mutmut_4'] = x__head__mutmut_4 # type: ignore # mutmut generated
mutants_x__head__mutmut['x__head__mutmut_5'] = x__head__mutmut_5 # type: ignore # mutmut generated
mutants_x__head__mutmut['x__head__mutmut_6'] = x__head__mutmut_6 # type: ignore # mutmut generated
mutants_x__contains__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__contains__mutmut)
def _contains(seq: tuple[str, ...], sub: tuple[str, ...]) -> bool:
    n = len(sub)
    return any(seq[i : i + n] == sub for i in range(len(seq) - n + 1))


def x__contains__mutmut_orig(seq: tuple[str, ...], sub: tuple[str, ...]) -> bool:
    n = len(sub)
    return any(seq[i : i + n] == sub for i in range(len(seq) - n + 1))


def x__contains__mutmut_1(seq: tuple[str, ...], sub: tuple[str, ...]) -> bool:
    n = None
    return any(seq[i : i + n] == sub for i in range(len(seq) - n + 1))


def x__contains__mutmut_2(seq: tuple[str, ...], sub: tuple[str, ...]) -> bool:
    n = len(sub)
    return any(None)


def x__contains__mutmut_3(seq: tuple[str, ...], sub: tuple[str, ...]) -> bool:
    n = len(sub)
    return any(seq[i : i - n] == sub for i in range(len(seq) - n + 1))


def x__contains__mutmut_4(seq: tuple[str, ...], sub: tuple[str, ...]) -> bool:
    n = len(sub)
    return any(seq[i : i + n] != sub for i in range(len(seq) - n + 1))


def x__contains__mutmut_5(seq: tuple[str, ...], sub: tuple[str, ...]) -> bool:
    n = len(sub)
    return any(seq[i : i + n] == sub for i in range(None))


def x__contains__mutmut_6(seq: tuple[str, ...], sub: tuple[str, ...]) -> bool:
    n = len(sub)
    return any(seq[i : i + n] == sub for i in range(len(seq) - n - 1))


def x__contains__mutmut_7(seq: tuple[str, ...], sub: tuple[str, ...]) -> bool:
    n = len(sub)
    return any(seq[i : i + n] == sub for i in range(len(seq) + n + 1))


def x__contains__mutmut_8(seq: tuple[str, ...], sub: tuple[str, ...]) -> bool:
    n = len(sub)
    return any(seq[i : i + n] == sub for i in range(len(seq) - n + 2))

mutants_x__contains__mutmut['_mutmut_orig'] = x__contains__mutmut_orig # type: ignore # mutmut generated
mutants_x__contains__mutmut['x__contains__mutmut_1'] = x__contains__mutmut_1 # type: ignore # mutmut generated
mutants_x__contains__mutmut['x__contains__mutmut_2'] = x__contains__mutmut_2 # type: ignore # mutmut generated
mutants_x__contains__mutmut['x__contains__mutmut_3'] = x__contains__mutmut_3 # type: ignore # mutmut generated
mutants_x__contains__mutmut['x__contains__mutmut_4'] = x__contains__mutmut_4 # type: ignore # mutmut generated
mutants_x__contains__mutmut['x__contains__mutmut_5'] = x__contains__mutmut_5 # type: ignore # mutmut generated
mutants_x__contains__mutmut['x__contains__mutmut_6'] = x__contains__mutmut_6 # type: ignore # mutmut generated
mutants_x__contains__mutmut['x__contains__mutmut_7'] = x__contains__mutmut_7 # type: ignore # mutmut generated
mutants_x__contains__mutmut['x__contains__mutmut_8'] = x__contains__mutmut_8 # type: ignore # mutmut generated
mutants_x__first_index__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__first_index__mutmut)
def _first_index(stream: tuple[str, ...], needle: tuple[str, ...]) -> int:
    n = len(needle)
    for i in range(len(stream) - n + 1):
        if stream[i : i + n] == needle:
            return i
    return -1


def x__first_index__mutmut_orig(stream: tuple[str, ...], needle: tuple[str, ...]) -> int:
    n = len(needle)
    for i in range(len(stream) - n + 1):
        if stream[i : i + n] == needle:
            return i
    return -1


def x__first_index__mutmut_1(stream: tuple[str, ...], needle: tuple[str, ...]) -> int:
    n = None
    for i in range(len(stream) - n + 1):
        if stream[i : i + n] == needle:
            return i
    return -1


def x__first_index__mutmut_2(stream: tuple[str, ...], needle: tuple[str, ...]) -> int:
    n = len(needle)
    for i in range(None):
        if stream[i : i + n] == needle:
            return i
    return -1


def x__first_index__mutmut_3(stream: tuple[str, ...], needle: tuple[str, ...]) -> int:
    n = len(needle)
    for i in range(len(stream) - n - 1):
        if stream[i : i + n] == needle:
            return i
    return -1


def x__first_index__mutmut_4(stream: tuple[str, ...], needle: tuple[str, ...]) -> int:
    n = len(needle)
    for i in range(len(stream) + n + 1):
        if stream[i : i + n] == needle:
            return i
    return -1


def x__first_index__mutmut_5(stream: tuple[str, ...], needle: tuple[str, ...]) -> int:
    n = len(needle)
    for i in range(len(stream) - n + 2):
        if stream[i : i + n] == needle:
            return i
    return -1


def x__first_index__mutmut_6(stream: tuple[str, ...], needle: tuple[str, ...]) -> int:
    n = len(needle)
    for i in range(len(stream) - n + 1):
        if stream[i : i - n] == needle:
            return i
    return -1


def x__first_index__mutmut_7(stream: tuple[str, ...], needle: tuple[str, ...]) -> int:
    n = len(needle)
    for i in range(len(stream) - n + 1):
        if stream[i : i + n] != needle:
            return i
    return -1


def x__first_index__mutmut_8(stream: tuple[str, ...], needle: tuple[str, ...]) -> int:
    n = len(needle)
    for i in range(len(stream) - n + 1):
        if stream[i : i + n] == needle:
            return i
    return +1


def x__first_index__mutmut_9(stream: tuple[str, ...], needle: tuple[str, ...]) -> int:
    n = len(needle)
    for i in range(len(stream) - n + 1):
        if stream[i : i + n] == needle:
            return i
    return -2

mutants_x__first_index__mutmut['_mutmut_orig'] = x__first_index__mutmut_orig # type: ignore # mutmut generated
mutants_x__first_index__mutmut['x__first_index__mutmut_1'] = x__first_index__mutmut_1 # type: ignore # mutmut generated
mutants_x__first_index__mutmut['x__first_index__mutmut_2'] = x__first_index__mutmut_2 # type: ignore # mutmut generated
mutants_x__first_index__mutmut['x__first_index__mutmut_3'] = x__first_index__mutmut_3 # type: ignore # mutmut generated
mutants_x__first_index__mutmut['x__first_index__mutmut_4'] = x__first_index__mutmut_4 # type: ignore # mutmut generated
mutants_x__first_index__mutmut['x__first_index__mutmut_5'] = x__first_index__mutmut_5 # type: ignore # mutmut generated
mutants_x__first_index__mutmut['x__first_index__mutmut_6'] = x__first_index__mutmut_6 # type: ignore # mutmut generated
mutants_x__first_index__mutmut['x__first_index__mutmut_7'] = x__first_index__mutmut_7 # type: ignore # mutmut generated
mutants_x__first_index__mutmut['x__first_index__mutmut_8'] = x__first_index__mutmut_8 # type: ignore # mutmut generated
mutants_x__first_index__mutmut['x__first_index__mutmut_9'] = x__first_index__mutmut_9 # type: ignore # mutmut generated
mutants_x__word_kind__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__word_kind__mutmut)
def _word_kind(word: str) -> str:
    if word in ("of", "the"):
        return _CONN
    if word[0].isupper() and any(c.islower() for c in word):
        return _CAP
    return _OTHER


def x__word_kind__mutmut_orig(word: str) -> str:
    if word in ("of", "the"):
        return _CONN
    if word[0].isupper() and any(c.islower() for c in word):
        return _CAP
    return _OTHER


def x__word_kind__mutmut_1(word: str) -> str:
    if word not in ("of", "the"):
        return _CONN
    if word[0].isupper() and any(c.islower() for c in word):
        return _CAP
    return _OTHER


def x__word_kind__mutmut_2(word: str) -> str:
    if word in ("XXofXX", "the"):
        return _CONN
    if word[0].isupper() and any(c.islower() for c in word):
        return _CAP
    return _OTHER


def x__word_kind__mutmut_3(word: str) -> str:
    if word in ("OF", "the"):
        return _CONN
    if word[0].isupper() and any(c.islower() for c in word):
        return _CAP
    return _OTHER


def x__word_kind__mutmut_4(word: str) -> str:
    if word in ("of", "XXtheXX"):
        return _CONN
    if word[0].isupper() and any(c.islower() for c in word):
        return _CAP
    return _OTHER


def x__word_kind__mutmut_5(word: str) -> str:
    if word in ("of", "THE"):
        return _CONN
    if word[0].isupper() and any(c.islower() for c in word):
        return _CAP
    return _OTHER


def x__word_kind__mutmut_6(word: str) -> str:
    if word in ("of", "the"):
        return _CONN
    if word[0].isupper() or any(c.islower() for c in word):
        return _CAP
    return _OTHER


def x__word_kind__mutmut_7(word: str) -> str:
    if word in ("of", "the"):
        return _CONN
    if word[1].isupper() and any(c.islower() for c in word):
        return _CAP
    return _OTHER


def x__word_kind__mutmut_8(word: str) -> str:
    if word in ("of", "the"):
        return _CONN
    if word[0].isupper() and any(None):
        return _CAP
    return _OTHER

mutants_x__word_kind__mutmut['_mutmut_orig'] = x__word_kind__mutmut_orig # type: ignore # mutmut generated
mutants_x__word_kind__mutmut['x__word_kind__mutmut_1'] = x__word_kind__mutmut_1 # type: ignore # mutmut generated
mutants_x__word_kind__mutmut['x__word_kind__mutmut_2'] = x__word_kind__mutmut_2 # type: ignore # mutmut generated
mutants_x__word_kind__mutmut['x__word_kind__mutmut_3'] = x__word_kind__mutmut_3 # type: ignore # mutmut generated
mutants_x__word_kind__mutmut['x__word_kind__mutmut_4'] = x__word_kind__mutmut_4 # type: ignore # mutmut generated
mutants_x__word_kind__mutmut['x__word_kind__mutmut_5'] = x__word_kind__mutmut_5 # type: ignore # mutmut generated
mutants_x__word_kind__mutmut['x__word_kind__mutmut_6'] = x__word_kind__mutmut_6 # type: ignore # mutmut generated
mutants_x__word_kind__mutmut['x__word_kind__mutmut_7'] = x__word_kind__mutmut_7 # type: ignore # mutmut generated
mutants_x__word_kind__mutmut['x__word_kind__mutmut_8'] = x__word_kind__mutmut_8 # type: ignore # mutmut generated
mutants_x__adjacent__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__adjacent__mutmut)
def _adjacent(text: str, left: tuple, right: tuple) -> bool:
    return text[left[2] : right[1]] == " "


def x__adjacent__mutmut_orig(text: str, left: tuple, right: tuple) -> bool:
    return text[left[2] : right[1]] == " "


def x__adjacent__mutmut_1(text: str, left: tuple, right: tuple) -> bool:
    return text[left[3] : right[1]] == " "


def x__adjacent__mutmut_2(text: str, left: tuple, right: tuple) -> bool:
    return text[left[2] : right[2]] == " "


def x__adjacent__mutmut_3(text: str, left: tuple, right: tuple) -> bool:
    return text[left[2] : right[1]] != " "


def x__adjacent__mutmut_4(text: str, left: tuple, right: tuple) -> bool:
    return text[left[2] : right[1]] == "XX XX"

mutants_x__adjacent__mutmut['_mutmut_orig'] = x__adjacent__mutmut_orig # type: ignore # mutmut generated
mutants_x__adjacent__mutmut['x__adjacent__mutmut_1'] = x__adjacent__mutmut_1 # type: ignore # mutmut generated
mutants_x__adjacent__mutmut['x__adjacent__mutmut_2'] = x__adjacent__mutmut_2 # type: ignore # mutmut generated
mutants_x__adjacent__mutmut['x__adjacent__mutmut_3'] = x__adjacent__mutmut_3 # type: ignore # mutmut generated
mutants_x__adjacent__mutmut['x__adjacent__mutmut_4'] = x__adjacent__mutmut_4 # type: ignore # mutmut generated
mutants_x__runs__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__runs__mutmut)
def _runs(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_orig(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_1(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = None
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_2(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(None)) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_3(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(None)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_4(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = None
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_5(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = None
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_6(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 1
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_7(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i <= len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_8(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][4] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_9(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] == _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_10(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i = 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_11(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i -= 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_12(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 2
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_13(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            break
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_14(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = None
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_15(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = None
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_16(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i - 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_17(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 2
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_18(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while False:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_19(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = None
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_20(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN or _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_21(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) or items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_22(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k <= len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_23(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][4] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_24(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] != _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_25(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(None, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_26(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, None, items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_27(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], None)
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_28(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_29(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_30(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], )
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_31(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k + 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_32(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 2], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_33(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k = 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_34(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k -= 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_35(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 2
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_36(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP or _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_37(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) or items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_38(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k <= len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_39(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][4] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_40(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] != _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_41(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(None, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_42(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, None, items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_43(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], None):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_44(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_45(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_46(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], ):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_47(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k + 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_48(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 2], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_49(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(None)
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_50(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k - 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_51(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 2])
                j = k + 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_52(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = None
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_53(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k - 1
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_54(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 2
            else:
                break
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_55(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                return
        runs.append(members)
        i = j
    return runs


def x__runs__mutmut_56(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(None)
        i = j
    return runs


def x__runs__mutmut_57(text: str) -> list[list[tuple]]:
    """Maximal runs of capitalised words joined by single spaces (lowercase of/the allowed)."""
    items = [(m.group(), m.start(), m.end(), _word_kind(m.group())) for m in _WORD.finditer(text)]
    runs: list[list[tuple]] = []
    i = 0
    while i < len(items):
        if items[i][3] != _CAP:
            i += 1
            continue
        members = [items[i]]
        j = i + 1
        while True:
            k = j
            while (
                k < len(items) and items[k][3] == _CONN and _adjacent(text, items[k - 1], items[k])
            ):
                k += 1
            if k < len(items) and items[k][3] == _CAP and _adjacent(text, items[k - 1], items[k]):
                members.extend(items[j : k + 1])
                j = k + 1
            else:
                break
        runs.append(members)
        i = None
    return runs

mutants_x__runs__mutmut['_mutmut_orig'] = x__runs__mutmut_orig # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_1'] = x__runs__mutmut_1 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_2'] = x__runs__mutmut_2 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_3'] = x__runs__mutmut_3 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_4'] = x__runs__mutmut_4 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_5'] = x__runs__mutmut_5 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_6'] = x__runs__mutmut_6 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_7'] = x__runs__mutmut_7 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_8'] = x__runs__mutmut_8 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_9'] = x__runs__mutmut_9 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_10'] = x__runs__mutmut_10 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_11'] = x__runs__mutmut_11 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_12'] = x__runs__mutmut_12 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_13'] = x__runs__mutmut_13 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_14'] = x__runs__mutmut_14 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_15'] = x__runs__mutmut_15 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_16'] = x__runs__mutmut_16 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_17'] = x__runs__mutmut_17 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_18'] = x__runs__mutmut_18 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_19'] = x__runs__mutmut_19 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_20'] = x__runs__mutmut_20 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_21'] = x__runs__mutmut_21 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_22'] = x__runs__mutmut_22 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_23'] = x__runs__mutmut_23 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_24'] = x__runs__mutmut_24 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_25'] = x__runs__mutmut_25 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_26'] = x__runs__mutmut_26 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_27'] = x__runs__mutmut_27 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_28'] = x__runs__mutmut_28 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_29'] = x__runs__mutmut_29 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_30'] = x__runs__mutmut_30 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_31'] = x__runs__mutmut_31 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_32'] = x__runs__mutmut_32 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_33'] = x__runs__mutmut_33 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_34'] = x__runs__mutmut_34 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_35'] = x__runs__mutmut_35 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_36'] = x__runs__mutmut_36 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_37'] = x__runs__mutmut_37 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_38'] = x__runs__mutmut_38 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_39'] = x__runs__mutmut_39 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_40'] = x__runs__mutmut_40 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_41'] = x__runs__mutmut_41 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_42'] = x__runs__mutmut_42 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_43'] = x__runs__mutmut_43 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_44'] = x__runs__mutmut_44 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_45'] = x__runs__mutmut_45 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_46'] = x__runs__mutmut_46 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_47'] = x__runs__mutmut_47 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_48'] = x__runs__mutmut_48 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_49'] = x__runs__mutmut_49 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_50'] = x__runs__mutmut_50 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_51'] = x__runs__mutmut_51 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_52'] = x__runs__mutmut_52 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_53'] = x__runs__mutmut_53 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_54'] = x__runs__mutmut_54 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_55'] = x__runs__mutmut_55 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_56'] = x__runs__mutmut_56 # type: ignore # mutmut generated
mutants_x__runs__mutmut['x__runs__mutmut_57'] = x__runs__mutmut_57 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__sentence_start__mutmut)
def _sentence_start(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 1] in _SENTENCE_MARKS:
        i -= 1
    if i == 0 or text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_orig(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 1] in _SENTENCE_MARKS:
        i -= 1
    if i == 0 or text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_1(text: str, pos: int) -> bool:
    i = None
    while i > 0 and text[i - 1] in _SENTENCE_MARKS:
        i -= 1
    if i == 0 or text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_2(text: str, pos: int) -> bool:
    i = pos
    while i > 0 or text[i - 1] in _SENTENCE_MARKS:
        i -= 1
    if i == 0 or text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_3(text: str, pos: int) -> bool:
    i = pos
    while i >= 0 and text[i - 1] in _SENTENCE_MARKS:
        i -= 1
    if i == 0 or text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_4(text: str, pos: int) -> bool:
    i = pos
    while i > 1 and text[i - 1] in _SENTENCE_MARKS:
        i -= 1
    if i == 0 or text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_5(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i + 1] in _SENTENCE_MARKS:
        i -= 1
    if i == 0 or text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_6(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 2] in _SENTENCE_MARKS:
        i -= 1
    if i == 0 or text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_7(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 1] not in _SENTENCE_MARKS:
        i -= 1
    if i == 0 or text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_8(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 1] in _SENTENCE_MARKS:
        i = 1
    if i == 0 or text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_9(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 1] in _SENTENCE_MARKS:
        i += 1
    if i == 0 or text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_10(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 1] in _SENTENCE_MARKS:
        i -= 2
    if i == 0 or text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_11(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 1] in _SENTENCE_MARKS:
        i -= 1
    if i == 0 and text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_12(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 1] in _SENTENCE_MARKS:
        i -= 1
    if i != 0 or text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_13(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 1] in _SENTENCE_MARKS:
        i -= 1
    if i == 1 or text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_14(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 1] in _SENTENCE_MARKS:
        i -= 1
    if i == 0 or text[i + 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_15(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 1] in _SENTENCE_MARKS:
        i -= 1
    if i == 0 or text[i - 2] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_16(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 1] in _SENTENCE_MARKS:
        i -= 1
    if i == 0 or text[i - 1] not in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_17(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 1] in _SENTENCE_MARKS:
        i -= 1
    if i == 0 or text[i - 1] in "XX.!?\nXX":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_18(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 1] in _SENTENCE_MARKS:
        i -= 1
    if i == 0 or text[i - 1] in ".!?\n":
        return False
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_19(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 1] in _SENTENCE_MARKS:
        i -= 1
    if i == 0 or text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" or any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_20(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 1] in _SENTENCE_MARKS:
        i -= 1
    if i == 0 or text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i + 1] in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_21(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 1] in _SENTENCE_MARKS:
        i -= 1
    if i == 0 or text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 2] in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_22(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 1] in _SENTENCE_MARKS:
        i -= 1
    if i == 0 or text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] not in ",:" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_23(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 1] in _SENTENCE_MARKS:
        i -= 1
    if i == 0 or text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in "XX,:XX" and any(c in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_24(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 1] in _SENTENCE_MARKS:
        i -= 1
    if i == 0 or text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(None)


def x__sentence_start__mutmut_25(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 1] in _SENTENCE_MARKS:
        i -= 1
    if i == 0 or text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(c not in "\"“‘'" for c in text[i:pos])


def x__sentence_start__mutmut_26(text: str, pos: int) -> bool:
    i = pos
    while i > 0 and text[i - 1] in _SENTENCE_MARKS:
        i -= 1
    if i == 0 or text[i - 1] in ".!?\n":
        return True
    # An opening quote right after a comma or colon starts a spoken sentence; a bare
    # comma or colon (`The inn, Marta said`) does not.
    return text[i - 1] in ",:" and any(c in "XX\"“‘'XX" for c in text[i:pos])

mutants_x__sentence_start__mutmut['_mutmut_orig'] = x__sentence_start__mutmut_orig # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_1'] = x__sentence_start__mutmut_1 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_2'] = x__sentence_start__mutmut_2 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_3'] = x__sentence_start__mutmut_3 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_4'] = x__sentence_start__mutmut_4 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_5'] = x__sentence_start__mutmut_5 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_6'] = x__sentence_start__mutmut_6 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_7'] = x__sentence_start__mutmut_7 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_8'] = x__sentence_start__mutmut_8 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_9'] = x__sentence_start__mutmut_9 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_10'] = x__sentence_start__mutmut_10 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_11'] = x__sentence_start__mutmut_11 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_12'] = x__sentence_start__mutmut_12 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_13'] = x__sentence_start__mutmut_13 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_14'] = x__sentence_start__mutmut_14 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_15'] = x__sentence_start__mutmut_15 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_16'] = x__sentence_start__mutmut_16 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_17'] = x__sentence_start__mutmut_17 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_18'] = x__sentence_start__mutmut_18 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_19'] = x__sentence_start__mutmut_19 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_20'] = x__sentence_start__mutmut_20 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_21'] = x__sentence_start__mutmut_21 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_22'] = x__sentence_start__mutmut_22 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_23'] = x__sentence_start__mutmut_23 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_24'] = x__sentence_start__mutmut_24 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_25'] = x__sentence_start__mutmut_25 # type: ignore # mutmut generated
mutants_x__sentence_start__mutmut['x__sentence_start__mutmut_26'] = x__sentence_start__mutmut_26 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__sentence_window__mutmut)
def _sentence_window(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_orig(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_1(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = None
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_2(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [1]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_3(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(None)
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_4(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(None))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_5(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[+1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_6(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-2] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_7(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] == len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_8(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(None)

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_9(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = None
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_10(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(None, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_11(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, None, strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_12(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=None) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_13(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_14(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_15(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], ) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_16(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[2:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_17(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=True) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_18(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start <= end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_19(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = None
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_20(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        None,
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_21(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        None,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_22(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_23(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_24(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(None) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_25(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start < pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_26(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos <= end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_27(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if (sentences) and False else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_28(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if (sentences) or True else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_29(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) + 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_30(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 2 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_31(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 1,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_32(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = None
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_33(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(None, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_34(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, None) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_35(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_36(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, ) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_37(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(1, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_38(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index + before) : mention_index + after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_39(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after - 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_40(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index - after + 1]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_41(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 2]
    return " ".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_42(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        None
    )


def x__sentence_window__mutmut_43(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return "XX XX".join(
        " ".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_44(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        " ".join(None) for start, end in window if text[start:end].strip()
    )


def x__sentence_window__mutmut_45(text: str, pos: int, *, before: int, after: int) -> str:
    boundaries = [0]
    boundaries.extend(brk.end() for brk in _SENTENCE_BREAK.finditer(text))
    if boundaries[-1] != len(text):
        boundaries.append(len(text))

    sentences = [
        (start, end) for start, end in zip(boundaries, boundaries[1:], strict=False) if start < end
    ]
    mention_index = next(
        (i for i, (start, end) in enumerate(sentences) if start <= pos < end),
        len(sentences) - 1 if sentences else 0,
    )
    window = sentences[max(0, mention_index - before) : mention_index + after + 1]
    return " ".join(
        "XX XX".join(text[start:end].split()) for start, end in window if text[start:end].strip()
    )

mutants_x__sentence_window__mutmut['_mutmut_orig'] = x__sentence_window__mutmut_orig # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_1'] = x__sentence_window__mutmut_1 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_2'] = x__sentence_window__mutmut_2 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_3'] = x__sentence_window__mutmut_3 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_4'] = x__sentence_window__mutmut_4 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_5'] = x__sentence_window__mutmut_5 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_6'] = x__sentence_window__mutmut_6 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_7'] = x__sentence_window__mutmut_7 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_8'] = x__sentence_window__mutmut_8 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_9'] = x__sentence_window__mutmut_9 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_10'] = x__sentence_window__mutmut_10 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_11'] = x__sentence_window__mutmut_11 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_12'] = x__sentence_window__mutmut_12 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_13'] = x__sentence_window__mutmut_13 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_14'] = x__sentence_window__mutmut_14 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_15'] = x__sentence_window__mutmut_15 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_16'] = x__sentence_window__mutmut_16 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_17'] = x__sentence_window__mutmut_17 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_18'] = x__sentence_window__mutmut_18 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_19'] = x__sentence_window__mutmut_19 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_20'] = x__sentence_window__mutmut_20 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_21'] = x__sentence_window__mutmut_21 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_22'] = x__sentence_window__mutmut_22 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_23'] = x__sentence_window__mutmut_23 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_24'] = x__sentence_window__mutmut_24 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_25'] = x__sentence_window__mutmut_25 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_26'] = x__sentence_window__mutmut_26 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_27'] = x__sentence_window__mutmut_27 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_28'] = x__sentence_window__mutmut_28 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_29'] = x__sentence_window__mutmut_29 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_30'] = x__sentence_window__mutmut_30 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_31'] = x__sentence_window__mutmut_31 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_32'] = x__sentence_window__mutmut_32 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_33'] = x__sentence_window__mutmut_33 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_34'] = x__sentence_window__mutmut_34 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_35'] = x__sentence_window__mutmut_35 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_36'] = x__sentence_window__mutmut_36 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_37'] = x__sentence_window__mutmut_37 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_38'] = x__sentence_window__mutmut_38 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_39'] = x__sentence_window__mutmut_39 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_40'] = x__sentence_window__mutmut_40 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_41'] = x__sentence_window__mutmut_41 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_42'] = x__sentence_window__mutmut_42 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_43'] = x__sentence_window__mutmut_43 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_44'] = x__sentence_window__mutmut_44 # type: ignore # mutmut generated
mutants_x__sentence_window__mutmut['x__sentence_window__mutmut_45'] = x__sentence_window__mutmut_45 # type: ignore # mutmut generated
mutants_x__snippet__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__snippet__mutmut)
def _snippet(text: str, pos: int) -> str:
    snippet = _sentence_window(text, pos, before=0, after=0)
    if len(snippet) > _MAX_SNIPPET:
        snippet = snippet[: _MAX_SNIPPET - 1].rstrip() + "…"
    return snippet


def x__snippet__mutmut_orig(text: str, pos: int) -> str:
    snippet = _sentence_window(text, pos, before=0, after=0)
    if len(snippet) > _MAX_SNIPPET:
        snippet = snippet[: _MAX_SNIPPET - 1].rstrip() + "…"
    return snippet


def x__snippet__mutmut_1(text: str, pos: int) -> str:
    snippet = None
    if len(snippet) > _MAX_SNIPPET:
        snippet = snippet[: _MAX_SNIPPET - 1].rstrip() + "…"
    return snippet


def x__snippet__mutmut_2(text: str, pos: int) -> str:
    snippet = _sentence_window(None, pos, before=0, after=0)
    if len(snippet) > _MAX_SNIPPET:
        snippet = snippet[: _MAX_SNIPPET - 1].rstrip() + "…"
    return snippet


def x__snippet__mutmut_3(text: str, pos: int) -> str:
    snippet = _sentence_window(text, None, before=0, after=0)
    if len(snippet) > _MAX_SNIPPET:
        snippet = snippet[: _MAX_SNIPPET - 1].rstrip() + "…"
    return snippet


def x__snippet__mutmut_4(text: str, pos: int) -> str:
    snippet = _sentence_window(text, pos, before=None, after=0)
    if len(snippet) > _MAX_SNIPPET:
        snippet = snippet[: _MAX_SNIPPET - 1].rstrip() + "…"
    return snippet


def x__snippet__mutmut_5(text: str, pos: int) -> str:
    snippet = _sentence_window(text, pos, before=0, after=None)
    if len(snippet) > _MAX_SNIPPET:
        snippet = snippet[: _MAX_SNIPPET - 1].rstrip() + "…"
    return snippet


def x__snippet__mutmut_6(text: str, pos: int) -> str:
    snippet = _sentence_window(pos, before=0, after=0)
    if len(snippet) > _MAX_SNIPPET:
        snippet = snippet[: _MAX_SNIPPET - 1].rstrip() + "…"
    return snippet


def x__snippet__mutmut_7(text: str, pos: int) -> str:
    snippet = _sentence_window(text, before=0, after=0)
    if len(snippet) > _MAX_SNIPPET:
        snippet = snippet[: _MAX_SNIPPET - 1].rstrip() + "…"
    return snippet


def x__snippet__mutmut_8(text: str, pos: int) -> str:
    snippet = _sentence_window(text, pos, after=0)
    if len(snippet) > _MAX_SNIPPET:
        snippet = snippet[: _MAX_SNIPPET - 1].rstrip() + "…"
    return snippet


def x__snippet__mutmut_9(text: str, pos: int) -> str:
    snippet = _sentence_window(text, pos, before=0, )
    if len(snippet) > _MAX_SNIPPET:
        snippet = snippet[: _MAX_SNIPPET - 1].rstrip() + "…"
    return snippet


def x__snippet__mutmut_10(text: str, pos: int) -> str:
    snippet = _sentence_window(text, pos, before=1, after=0)
    if len(snippet) > _MAX_SNIPPET:
        snippet = snippet[: _MAX_SNIPPET - 1].rstrip() + "…"
    return snippet


def x__snippet__mutmut_11(text: str, pos: int) -> str:
    snippet = _sentence_window(text, pos, before=0, after=1)
    if len(snippet) > _MAX_SNIPPET:
        snippet = snippet[: _MAX_SNIPPET - 1].rstrip() + "…"
    return snippet


def x__snippet__mutmut_12(text: str, pos: int) -> str:
    snippet = _sentence_window(text, pos, before=0, after=0)
    if len(snippet) >= _MAX_SNIPPET:
        snippet = snippet[: _MAX_SNIPPET - 1].rstrip() + "…"
    return snippet


def x__snippet__mutmut_13(text: str, pos: int) -> str:
    snippet = _sentence_window(text, pos, before=0, after=0)
    if len(snippet) > _MAX_SNIPPET:
        snippet = None
    return snippet


def x__snippet__mutmut_14(text: str, pos: int) -> str:
    snippet = _sentence_window(text, pos, before=0, after=0)
    if len(snippet) > _MAX_SNIPPET:
        snippet = snippet[: _MAX_SNIPPET - 1].rstrip() - "…"
    return snippet


def x__snippet__mutmut_15(text: str, pos: int) -> str:
    snippet = _sentence_window(text, pos, before=0, after=0)
    if len(snippet) > _MAX_SNIPPET:
        snippet = snippet[: _MAX_SNIPPET - 1].lstrip() + "…"
    return snippet


def x__snippet__mutmut_16(text: str, pos: int) -> str:
    snippet = _sentence_window(text, pos, before=0, after=0)
    if len(snippet) > _MAX_SNIPPET:
        snippet = snippet[: _MAX_SNIPPET + 1].rstrip() + "…"
    return snippet


def x__snippet__mutmut_17(text: str, pos: int) -> str:
    snippet = _sentence_window(text, pos, before=0, after=0)
    if len(snippet) > _MAX_SNIPPET:
        snippet = snippet[: _MAX_SNIPPET - 2].rstrip() + "…"
    return snippet


def x__snippet__mutmut_18(text: str, pos: int) -> str:
    snippet = _sentence_window(text, pos, before=0, after=0)
    if len(snippet) > _MAX_SNIPPET:
        snippet = snippet[: _MAX_SNIPPET - 1].rstrip() + "XX…XX"
    return snippet

mutants_x__snippet__mutmut['_mutmut_orig'] = x__snippet__mutmut_orig # type: ignore # mutmut generated
mutants_x__snippet__mutmut['x__snippet__mutmut_1'] = x__snippet__mutmut_1 # type: ignore # mutmut generated
mutants_x__snippet__mutmut['x__snippet__mutmut_2'] = x__snippet__mutmut_2 # type: ignore # mutmut generated
mutants_x__snippet__mutmut['x__snippet__mutmut_3'] = x__snippet__mutmut_3 # type: ignore # mutmut generated
mutants_x__snippet__mutmut['x__snippet__mutmut_4'] = x__snippet__mutmut_4 # type: ignore # mutmut generated
mutants_x__snippet__mutmut['x__snippet__mutmut_5'] = x__snippet__mutmut_5 # type: ignore # mutmut generated
mutants_x__snippet__mutmut['x__snippet__mutmut_6'] = x__snippet__mutmut_6 # type: ignore # mutmut generated
mutants_x__snippet__mutmut['x__snippet__mutmut_7'] = x__snippet__mutmut_7 # type: ignore # mutmut generated
mutants_x__snippet__mutmut['x__snippet__mutmut_8'] = x__snippet__mutmut_8 # type: ignore # mutmut generated
mutants_x__snippet__mutmut['x__snippet__mutmut_9'] = x__snippet__mutmut_9 # type: ignore # mutmut generated
mutants_x__snippet__mutmut['x__snippet__mutmut_10'] = x__snippet__mutmut_10 # type: ignore # mutmut generated
mutants_x__snippet__mutmut['x__snippet__mutmut_11'] = x__snippet__mutmut_11 # type: ignore # mutmut generated
mutants_x__snippet__mutmut['x__snippet__mutmut_12'] = x__snippet__mutmut_12 # type: ignore # mutmut generated
mutants_x__snippet__mutmut['x__snippet__mutmut_13'] = x__snippet__mutmut_13 # type: ignore # mutmut generated
mutants_x__snippet__mutmut['x__snippet__mutmut_14'] = x__snippet__mutmut_14 # type: ignore # mutmut generated
mutants_x__snippet__mutmut['x__snippet__mutmut_15'] = x__snippet__mutmut_15 # type: ignore # mutmut generated
mutants_x__snippet__mutmut['x__snippet__mutmut_16'] = x__snippet__mutmut_16 # type: ignore # mutmut generated
mutants_x__snippet__mutmut['x__snippet__mutmut_17'] = x__snippet__mutmut_17 # type: ignore # mutmut generated
mutants_x__snippet__mutmut['x__snippet__mutmut_18'] = x__snippet__mutmut_18 # type: ignore # mutmut generated


_MAX_CONTEXT = 1000
mutants_x__context__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__context__mutmut)
def _context(text: str, pos: int) -> str:
    """Contiguous before/mention/after sentence window, using the snippet sentence model."""
    context = _sentence_window(text, pos, before=1, after=1)
    if len(context) > _MAX_CONTEXT:
        context = context[: _MAX_CONTEXT - 1].rstrip() + "…"
    return context


def x__context__mutmut_orig(text: str, pos: int) -> str:
    """Contiguous before/mention/after sentence window, using the snippet sentence model."""
    context = _sentence_window(text, pos, before=1, after=1)
    if len(context) > _MAX_CONTEXT:
        context = context[: _MAX_CONTEXT - 1].rstrip() + "…"
    return context


def x__context__mutmut_1(text: str, pos: int) -> str:
    """Contiguous before/mention/after sentence window, using the snippet sentence model."""
    context = None
    if len(context) > _MAX_CONTEXT:
        context = context[: _MAX_CONTEXT - 1].rstrip() + "…"
    return context


def x__context__mutmut_2(text: str, pos: int) -> str:
    """Contiguous before/mention/after sentence window, using the snippet sentence model."""
    context = _sentence_window(None, pos, before=1, after=1)
    if len(context) > _MAX_CONTEXT:
        context = context[: _MAX_CONTEXT - 1].rstrip() + "…"
    return context


def x__context__mutmut_3(text: str, pos: int) -> str:
    """Contiguous before/mention/after sentence window, using the snippet sentence model."""
    context = _sentence_window(text, None, before=1, after=1)
    if len(context) > _MAX_CONTEXT:
        context = context[: _MAX_CONTEXT - 1].rstrip() + "…"
    return context


def x__context__mutmut_4(text: str, pos: int) -> str:
    """Contiguous before/mention/after sentence window, using the snippet sentence model."""
    context = _sentence_window(text, pos, before=None, after=1)
    if len(context) > _MAX_CONTEXT:
        context = context[: _MAX_CONTEXT - 1].rstrip() + "…"
    return context


def x__context__mutmut_5(text: str, pos: int) -> str:
    """Contiguous before/mention/after sentence window, using the snippet sentence model."""
    context = _sentence_window(text, pos, before=1, after=None)
    if len(context) > _MAX_CONTEXT:
        context = context[: _MAX_CONTEXT - 1].rstrip() + "…"
    return context


def x__context__mutmut_6(text: str, pos: int) -> str:
    """Contiguous before/mention/after sentence window, using the snippet sentence model."""
    context = _sentence_window(pos, before=1, after=1)
    if len(context) > _MAX_CONTEXT:
        context = context[: _MAX_CONTEXT - 1].rstrip() + "…"
    return context


def x__context__mutmut_7(text: str, pos: int) -> str:
    """Contiguous before/mention/after sentence window, using the snippet sentence model."""
    context = _sentence_window(text, before=1, after=1)
    if len(context) > _MAX_CONTEXT:
        context = context[: _MAX_CONTEXT - 1].rstrip() + "…"
    return context


def x__context__mutmut_8(text: str, pos: int) -> str:
    """Contiguous before/mention/after sentence window, using the snippet sentence model."""
    context = _sentence_window(text, pos, after=1)
    if len(context) > _MAX_CONTEXT:
        context = context[: _MAX_CONTEXT - 1].rstrip() + "…"
    return context


def x__context__mutmut_9(text: str, pos: int) -> str:
    """Contiguous before/mention/after sentence window, using the snippet sentence model."""
    context = _sentence_window(text, pos, before=1, )
    if len(context) > _MAX_CONTEXT:
        context = context[: _MAX_CONTEXT - 1].rstrip() + "…"
    return context


def x__context__mutmut_10(text: str, pos: int) -> str:
    """Contiguous before/mention/after sentence window, using the snippet sentence model."""
    context = _sentence_window(text, pos, before=2, after=1)
    if len(context) > _MAX_CONTEXT:
        context = context[: _MAX_CONTEXT - 1].rstrip() + "…"
    return context


def x__context__mutmut_11(text: str, pos: int) -> str:
    """Contiguous before/mention/after sentence window, using the snippet sentence model."""
    context = _sentence_window(text, pos, before=1, after=2)
    if len(context) > _MAX_CONTEXT:
        context = context[: _MAX_CONTEXT - 1].rstrip() + "…"
    return context


def x__context__mutmut_12(text: str, pos: int) -> str:
    """Contiguous before/mention/after sentence window, using the snippet sentence model."""
    context = _sentence_window(text, pos, before=1, after=1)
    if len(context) >= _MAX_CONTEXT:
        context = context[: _MAX_CONTEXT - 1].rstrip() + "…"
    return context


def x__context__mutmut_13(text: str, pos: int) -> str:
    """Contiguous before/mention/after sentence window, using the snippet sentence model."""
    context = _sentence_window(text, pos, before=1, after=1)
    if len(context) > _MAX_CONTEXT:
        context = None
    return context


def x__context__mutmut_14(text: str, pos: int) -> str:
    """Contiguous before/mention/after sentence window, using the snippet sentence model."""
    context = _sentence_window(text, pos, before=1, after=1)
    if len(context) > _MAX_CONTEXT:
        context = context[: _MAX_CONTEXT - 1].rstrip() - "…"
    return context


def x__context__mutmut_15(text: str, pos: int) -> str:
    """Contiguous before/mention/after sentence window, using the snippet sentence model."""
    context = _sentence_window(text, pos, before=1, after=1)
    if len(context) > _MAX_CONTEXT:
        context = context[: _MAX_CONTEXT - 1].lstrip() + "…"
    return context


def x__context__mutmut_16(text: str, pos: int) -> str:
    """Contiguous before/mention/after sentence window, using the snippet sentence model."""
    context = _sentence_window(text, pos, before=1, after=1)
    if len(context) > _MAX_CONTEXT:
        context = context[: _MAX_CONTEXT + 1].rstrip() + "…"
    return context


def x__context__mutmut_17(text: str, pos: int) -> str:
    """Contiguous before/mention/after sentence window, using the snippet sentence model."""
    context = _sentence_window(text, pos, before=1, after=1)
    if len(context) > _MAX_CONTEXT:
        context = context[: _MAX_CONTEXT - 2].rstrip() + "…"
    return context


def x__context__mutmut_18(text: str, pos: int) -> str:
    """Contiguous before/mention/after sentence window, using the snippet sentence model."""
    context = _sentence_window(text, pos, before=1, after=1)
    if len(context) > _MAX_CONTEXT:
        context = context[: _MAX_CONTEXT - 1].rstrip() + "XX…XX"
    return context

mutants_x__context__mutmut['_mutmut_orig'] = x__context__mutmut_orig # type: ignore # mutmut generated
mutants_x__context__mutmut['x__context__mutmut_1'] = x__context__mutmut_1 # type: ignore # mutmut generated
mutants_x__context__mutmut['x__context__mutmut_2'] = x__context__mutmut_2 # type: ignore # mutmut generated
mutants_x__context__mutmut['x__context__mutmut_3'] = x__context__mutmut_3 # type: ignore # mutmut generated
mutants_x__context__mutmut['x__context__mutmut_4'] = x__context__mutmut_4 # type: ignore # mutmut generated
mutants_x__context__mutmut['x__context__mutmut_5'] = x__context__mutmut_5 # type: ignore # mutmut generated
mutants_x__context__mutmut['x__context__mutmut_6'] = x__context__mutmut_6 # type: ignore # mutmut generated
mutants_x__context__mutmut['x__context__mutmut_7'] = x__context__mutmut_7 # type: ignore # mutmut generated
mutants_x__context__mutmut['x__context__mutmut_8'] = x__context__mutmut_8 # type: ignore # mutmut generated
mutants_x__context__mutmut['x__context__mutmut_9'] = x__context__mutmut_9 # type: ignore # mutmut generated
mutants_x__context__mutmut['x__context__mutmut_10'] = x__context__mutmut_10 # type: ignore # mutmut generated
mutants_x__context__mutmut['x__context__mutmut_11'] = x__context__mutmut_11 # type: ignore # mutmut generated
mutants_x__context__mutmut['x__context__mutmut_12'] = x__context__mutmut_12 # type: ignore # mutmut generated
mutants_x__context__mutmut['x__context__mutmut_13'] = x__context__mutmut_13 # type: ignore # mutmut generated
mutants_x__context__mutmut['x__context__mutmut_14'] = x__context__mutmut_14 # type: ignore # mutmut generated
mutants_x__context__mutmut['x__context__mutmut_15'] = x__context__mutmut_15 # type: ignore # mutmut generated
mutants_x__context__mutmut['x__context__mutmut_16'] = x__context__mutmut_16 # type: ignore # mutmut generated
mutants_x__context__mutmut['x__context__mutmut_17'] = x__context__mutmut_17 # type: ignore # mutmut generated
mutants_x__context__mutmut['x__context__mutmut_18'] = x__context__mutmut_18 # type: ignore # mutmut generated
mutants_x__known_labels__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__known_labels__mutmut)
def _known_labels(item: Mapping) -> list[tuple[str, ...]]:
    labels = [item["name"], *(item.get("aliases") or ())]
    return [tokens for tokens in (_tokens(label) for label in labels) if tokens]


def x__known_labels__mutmut_orig(item: Mapping) -> list[tuple[str, ...]]:
    labels = [item["name"], *(item.get("aliases") or ())]
    return [tokens for tokens in (_tokens(label) for label in labels) if tokens]


def x__known_labels__mutmut_1(item: Mapping) -> list[tuple[str, ...]]:
    labels = None
    return [tokens for tokens in (_tokens(label) for label in labels) if tokens]


def x__known_labels__mutmut_2(item: Mapping) -> list[tuple[str, ...]]:
    labels = [item["XXnameXX"], *(item.get("aliases") or ())]
    return [tokens for tokens in (_tokens(label) for label in labels) if tokens]


def x__known_labels__mutmut_3(item: Mapping) -> list[tuple[str, ...]]:
    labels = [item["NAME"], *(item.get("aliases") or ())]
    return [tokens for tokens in (_tokens(label) for label in labels) if tokens]


def x__known_labels__mutmut_4(item: Mapping) -> list[tuple[str, ...]]:
    labels = [item["name"], *(item.get("aliases") and ())]
    return [tokens for tokens in (_tokens(label) for label in labels) if tokens]


def x__known_labels__mutmut_5(item: Mapping) -> list[tuple[str, ...]]:
    labels = [item["name"], *(item.get(None) or ())]
    return [tokens for tokens in (_tokens(label) for label in labels) if tokens]


def x__known_labels__mutmut_6(item: Mapping) -> list[tuple[str, ...]]:
    labels = [item["name"], *(item.get("XXaliasesXX") or ())]
    return [tokens for tokens in (_tokens(label) for label in labels) if tokens]


def x__known_labels__mutmut_7(item: Mapping) -> list[tuple[str, ...]]:
    labels = [item["name"], *(item.get("ALIASES") or ())]
    return [tokens for tokens in (_tokens(label) for label in labels) if tokens]


def x__known_labels__mutmut_8(item: Mapping) -> list[tuple[str, ...]]:
    labels = [item["name"], *(item.get("aliases") or ())]
    return [tokens for tokens in (_tokens(None) for label in labels) if tokens]

mutants_x__known_labels__mutmut['_mutmut_orig'] = x__known_labels__mutmut_orig # type: ignore # mutmut generated
mutants_x__known_labels__mutmut['x__known_labels__mutmut_1'] = x__known_labels__mutmut_1 # type: ignore # mutmut generated
mutants_x__known_labels__mutmut['x__known_labels__mutmut_2'] = x__known_labels__mutmut_2 # type: ignore # mutmut generated
mutants_x__known_labels__mutmut['x__known_labels__mutmut_3'] = x__known_labels__mutmut_3 # type: ignore # mutmut generated
mutants_x__known_labels__mutmut['x__known_labels__mutmut_4'] = x__known_labels__mutmut_4 # type: ignore # mutmut generated
mutants_x__known_labels__mutmut['x__known_labels__mutmut_5'] = x__known_labels__mutmut_5 # type: ignore # mutmut generated
mutants_x__known_labels__mutmut['x__known_labels__mutmut_6'] = x__known_labels__mutmut_6 # type: ignore # mutmut generated
mutants_x__known_labels__mutmut['x__known_labels__mutmut_7'] = x__known_labels__mutmut_7 # type: ignore # mutmut generated
mutants_x__known_labels__mutmut['x__known_labels__mutmut_8'] = x__known_labels__mutmut_8 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_detect_mentions__mutmut)
def detect_mentions(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_orig(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_1(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 4,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_2(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = None
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_3(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(None) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_4(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = None
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_5(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[1] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_6(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) != 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_7(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 2}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_8(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = None

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_9(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["XXidXX"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_10(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["ID"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_11(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(None)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_12(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = None
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_13(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(None)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_14(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = None
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_15(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = None
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_16(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(None, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_17(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, None) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_18(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_19(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, ) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_20(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i > 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_21(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 1]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_22(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append(None)
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_23(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(None), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_24(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=None)
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_25(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: None)
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_26(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[1])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_27(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = None

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_28(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(None)

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_29(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(None))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_30(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = None
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_31(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(None)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_32(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(None)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_33(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = None
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_34(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(None):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_35(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) >= _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_36(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            break
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_37(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = None
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_38(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[1][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_39(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][2]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_40(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = None
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_41(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[1] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_42(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = None
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_43(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[+1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_44(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-2] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_45(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub(None, words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_46(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", None)
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_47(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub(words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_48(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", )
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_49(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("XXXX", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_50(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[+1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_51(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-2])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_52(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words or (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_53(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP and _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_54(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(None) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_55(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[1]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_56(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) == _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_57(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(None) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_58(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[1]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_59(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) not in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_60(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(None)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_61(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(1)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_62(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_63(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            break
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_64(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = None
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_65(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(None)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_66(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = "XX XX".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_67(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = None
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_68(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(None)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_69(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens and any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_70(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_71(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(None):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_72(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(None, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_73(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, None) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_74(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_75(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, ) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_76(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            break
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_77(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = None
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_78(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) != 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_79(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 2
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_80(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = None
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_81(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(None)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_82(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is not None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_83(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = None
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_84(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=None, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_85(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=None)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_86(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_87(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, )
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_88(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count = 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_89(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count -= 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_90(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 2
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_91(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = None
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_92(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single or single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_93(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single or not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_94(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_95(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(None, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_96(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, None):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_97(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_98(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, ):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_99(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = None

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_100(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = False

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_101(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = None
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_102(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_103(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = None
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_104(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single or (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_105(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain and any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_106(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS and not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_107(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) <= _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_108(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_109(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(None)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_110(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(None, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_111(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, None) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_112(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_113(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, ) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_114(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            break
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_115(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(None)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_116(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=None)

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_117(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: None)

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_118(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (+tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_119(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = None
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_120(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(None, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_121(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, None)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_122(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_123(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, )]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_124(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 1)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_125(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = None
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_126(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            None
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_127(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=None,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_128(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind=None,
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_129(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=None,
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_130(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=None,
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_131(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=None,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_132(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_133(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_134(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_135(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_136(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_137(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if (tokens[0] in _TITLES) and False else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_138(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if (tokens[0] in _TITLES) or True else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_139(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="XXnpcXX" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_140(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="NPC" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_141(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[1] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_142(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] not in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_143(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "XXotherXX",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_144(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "OTHER",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_145(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(None, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_146(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, None),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_147(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_148(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, ),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_149(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(None, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_150(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, None),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_151(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_152(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, ),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(candidates))


def x_detect_mentions__mutmut_153(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=None, candidates=tuple(candidates))


def x_detect_mentions__mutmut_154(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=None)


def x_detect_mentions__mutmut_155(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(candidates=tuple(candidates))


def x_detect_mentions__mutmut_156(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, )


def x_detect_mentions__mutmut_157(
    text: str,
    known: Sequence[Mapping],
    stoplist: Iterable[str] = (),
    max_candidates: int = 3,
) -> Detection:
    """Known entities named in `text` and up to `max_candidates` new capitalised phrases."""
    stop_phrases = {
        tokens
        for tokens in (_tokens(s) for s in (*BUILTIN_STOP_WORDS, *BUILTIN_STOP_PHRASES, *stoplist))
        if tokens
    }
    stop_heads = {phrase[0] for phrase in stop_phrases if len(phrase) == 1}
    known_labels = [(item["id"], _known_labels(item)) for item in known]

    stream = _tokens(text)
    hits: list[tuple[int, str]] = []
    for entity_id, labels in known_labels:
        firsts = [i for i in (_first_index(stream, lab) for lab in labels) if i >= 0]
        if firsts:
            hits.append((min(firsts), entity_id))
    hits.sort(key=lambda hit: hit[0])
    matched = tuple(dict.fromkeys(entity_id for _, entity_id in hits))

    excluded = set(stop_phrases)
    for _, labels in known_labels:
        excluded.update(labels)

    tallies: dict[tuple[str, ...], _Tally] = {}
    for members in _runs(text):
        if len(members) > _MAX_RUN_WORDS:
            continue
        start = members[0][1]
        words = [member[0] for member in members]
        words[-1] = _POSSESSIVE.sub("", words[-1])
        while words and (_word_kind(words[0]) != _CAP or _head(words[0]) in stop_heads):
            words.pop(0)
        if not words:
            continue
        name = " ".join(words)
        tokens = _tokens(name)
        if not tokens or any(_contains(phrase, tokens) for phrase in excluded):
            continue
        single = len(words) == 1
        tally = tallies.get(tokens)
        if tally is None:
            tally = tallies[tokens] = _Tally(name=name, first=start)
        tally.count += 1
        tally.single = tally.single and single
        if single and not _sentence_start(text, start):
            tally.plain = True

    multi = [tokens for tokens, tally in tallies.items() if not tally.single]
    accepted: list[tuple[str, ...]] = []
    for tokens, tally in tallies.items():
        if tally.single and (
            len(tally.name) < _MIN_SINGLE_CHARS
            or not tally.plain
            or any(_contains(other, tokens) for other in multi)
        ):
            continue
        accepted.append(tokens)
    accepted.sort(key=lambda t: (-tallies[t].count, tallies[t].first))

    candidates: list[Candidate] = []
    for tokens in accepted[: max(max_candidates, 0)]:
        tally = tallies[tokens]
        candidates.append(
            Candidate(
                name=tally.name,
                kind="npc" if tokens[0] in _TITLES else "other",
                snippet=_snippet(text, tally.first),
                context=_context(text, tally.first),
                count=tally.count,
            )
        )
    return Detection(matched_ids=matched, candidates=tuple(None))

mutants_x_detect_mentions__mutmut['_mutmut_orig'] = x_detect_mentions__mutmut_orig # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_1'] = x_detect_mentions__mutmut_1 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_2'] = x_detect_mentions__mutmut_2 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_3'] = x_detect_mentions__mutmut_3 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_4'] = x_detect_mentions__mutmut_4 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_5'] = x_detect_mentions__mutmut_5 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_6'] = x_detect_mentions__mutmut_6 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_7'] = x_detect_mentions__mutmut_7 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_8'] = x_detect_mentions__mutmut_8 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_9'] = x_detect_mentions__mutmut_9 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_10'] = x_detect_mentions__mutmut_10 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_11'] = x_detect_mentions__mutmut_11 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_12'] = x_detect_mentions__mutmut_12 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_13'] = x_detect_mentions__mutmut_13 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_14'] = x_detect_mentions__mutmut_14 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_15'] = x_detect_mentions__mutmut_15 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_16'] = x_detect_mentions__mutmut_16 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_17'] = x_detect_mentions__mutmut_17 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_18'] = x_detect_mentions__mutmut_18 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_19'] = x_detect_mentions__mutmut_19 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_20'] = x_detect_mentions__mutmut_20 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_21'] = x_detect_mentions__mutmut_21 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_22'] = x_detect_mentions__mutmut_22 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_23'] = x_detect_mentions__mutmut_23 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_24'] = x_detect_mentions__mutmut_24 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_25'] = x_detect_mentions__mutmut_25 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_26'] = x_detect_mentions__mutmut_26 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_27'] = x_detect_mentions__mutmut_27 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_28'] = x_detect_mentions__mutmut_28 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_29'] = x_detect_mentions__mutmut_29 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_30'] = x_detect_mentions__mutmut_30 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_31'] = x_detect_mentions__mutmut_31 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_32'] = x_detect_mentions__mutmut_32 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_33'] = x_detect_mentions__mutmut_33 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_34'] = x_detect_mentions__mutmut_34 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_35'] = x_detect_mentions__mutmut_35 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_36'] = x_detect_mentions__mutmut_36 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_37'] = x_detect_mentions__mutmut_37 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_38'] = x_detect_mentions__mutmut_38 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_39'] = x_detect_mentions__mutmut_39 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_40'] = x_detect_mentions__mutmut_40 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_41'] = x_detect_mentions__mutmut_41 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_42'] = x_detect_mentions__mutmut_42 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_43'] = x_detect_mentions__mutmut_43 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_44'] = x_detect_mentions__mutmut_44 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_45'] = x_detect_mentions__mutmut_45 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_46'] = x_detect_mentions__mutmut_46 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_47'] = x_detect_mentions__mutmut_47 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_48'] = x_detect_mentions__mutmut_48 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_49'] = x_detect_mentions__mutmut_49 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_50'] = x_detect_mentions__mutmut_50 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_51'] = x_detect_mentions__mutmut_51 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_52'] = x_detect_mentions__mutmut_52 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_53'] = x_detect_mentions__mutmut_53 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_54'] = x_detect_mentions__mutmut_54 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_55'] = x_detect_mentions__mutmut_55 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_56'] = x_detect_mentions__mutmut_56 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_57'] = x_detect_mentions__mutmut_57 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_58'] = x_detect_mentions__mutmut_58 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_59'] = x_detect_mentions__mutmut_59 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_60'] = x_detect_mentions__mutmut_60 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_61'] = x_detect_mentions__mutmut_61 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_62'] = x_detect_mentions__mutmut_62 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_63'] = x_detect_mentions__mutmut_63 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_64'] = x_detect_mentions__mutmut_64 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_65'] = x_detect_mentions__mutmut_65 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_66'] = x_detect_mentions__mutmut_66 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_67'] = x_detect_mentions__mutmut_67 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_68'] = x_detect_mentions__mutmut_68 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_69'] = x_detect_mentions__mutmut_69 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_70'] = x_detect_mentions__mutmut_70 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_71'] = x_detect_mentions__mutmut_71 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_72'] = x_detect_mentions__mutmut_72 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_73'] = x_detect_mentions__mutmut_73 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_74'] = x_detect_mentions__mutmut_74 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_75'] = x_detect_mentions__mutmut_75 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_76'] = x_detect_mentions__mutmut_76 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_77'] = x_detect_mentions__mutmut_77 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_78'] = x_detect_mentions__mutmut_78 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_79'] = x_detect_mentions__mutmut_79 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_80'] = x_detect_mentions__mutmut_80 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_81'] = x_detect_mentions__mutmut_81 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_82'] = x_detect_mentions__mutmut_82 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_83'] = x_detect_mentions__mutmut_83 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_84'] = x_detect_mentions__mutmut_84 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_85'] = x_detect_mentions__mutmut_85 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_86'] = x_detect_mentions__mutmut_86 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_87'] = x_detect_mentions__mutmut_87 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_88'] = x_detect_mentions__mutmut_88 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_89'] = x_detect_mentions__mutmut_89 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_90'] = x_detect_mentions__mutmut_90 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_91'] = x_detect_mentions__mutmut_91 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_92'] = x_detect_mentions__mutmut_92 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_93'] = x_detect_mentions__mutmut_93 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_94'] = x_detect_mentions__mutmut_94 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_95'] = x_detect_mentions__mutmut_95 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_96'] = x_detect_mentions__mutmut_96 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_97'] = x_detect_mentions__mutmut_97 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_98'] = x_detect_mentions__mutmut_98 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_99'] = x_detect_mentions__mutmut_99 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_100'] = x_detect_mentions__mutmut_100 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_101'] = x_detect_mentions__mutmut_101 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_102'] = x_detect_mentions__mutmut_102 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_103'] = x_detect_mentions__mutmut_103 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_104'] = x_detect_mentions__mutmut_104 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_105'] = x_detect_mentions__mutmut_105 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_106'] = x_detect_mentions__mutmut_106 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_107'] = x_detect_mentions__mutmut_107 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_108'] = x_detect_mentions__mutmut_108 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_109'] = x_detect_mentions__mutmut_109 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_110'] = x_detect_mentions__mutmut_110 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_111'] = x_detect_mentions__mutmut_111 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_112'] = x_detect_mentions__mutmut_112 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_113'] = x_detect_mentions__mutmut_113 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_114'] = x_detect_mentions__mutmut_114 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_115'] = x_detect_mentions__mutmut_115 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_116'] = x_detect_mentions__mutmut_116 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_117'] = x_detect_mentions__mutmut_117 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_118'] = x_detect_mentions__mutmut_118 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_119'] = x_detect_mentions__mutmut_119 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_120'] = x_detect_mentions__mutmut_120 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_121'] = x_detect_mentions__mutmut_121 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_122'] = x_detect_mentions__mutmut_122 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_123'] = x_detect_mentions__mutmut_123 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_124'] = x_detect_mentions__mutmut_124 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_125'] = x_detect_mentions__mutmut_125 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_126'] = x_detect_mentions__mutmut_126 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_127'] = x_detect_mentions__mutmut_127 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_128'] = x_detect_mentions__mutmut_128 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_129'] = x_detect_mentions__mutmut_129 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_130'] = x_detect_mentions__mutmut_130 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_131'] = x_detect_mentions__mutmut_131 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_132'] = x_detect_mentions__mutmut_132 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_133'] = x_detect_mentions__mutmut_133 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_134'] = x_detect_mentions__mutmut_134 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_135'] = x_detect_mentions__mutmut_135 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_136'] = x_detect_mentions__mutmut_136 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_137'] = x_detect_mentions__mutmut_137 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_138'] = x_detect_mentions__mutmut_138 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_139'] = x_detect_mentions__mutmut_139 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_140'] = x_detect_mentions__mutmut_140 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_141'] = x_detect_mentions__mutmut_141 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_142'] = x_detect_mentions__mutmut_142 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_143'] = x_detect_mentions__mutmut_143 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_144'] = x_detect_mentions__mutmut_144 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_145'] = x_detect_mentions__mutmut_145 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_146'] = x_detect_mentions__mutmut_146 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_147'] = x_detect_mentions__mutmut_147 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_148'] = x_detect_mentions__mutmut_148 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_149'] = x_detect_mentions__mutmut_149 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_150'] = x_detect_mentions__mutmut_150 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_151'] = x_detect_mentions__mutmut_151 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_152'] = x_detect_mentions__mutmut_152 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_153'] = x_detect_mentions__mutmut_153 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_154'] = x_detect_mentions__mutmut_154 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_155'] = x_detect_mentions__mutmut_155 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_156'] = x_detect_mentions__mutmut_156 # type: ignore # mutmut generated
mutants_x_detect_mentions__mutmut['x_detect_mentions__mutmut_157'] = x_detect_mentions__mutmut_157 # type: ignore # mutmut generated
