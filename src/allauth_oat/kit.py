"""What is particular to Oat UI."""

from collections.abc import Callable
from typing import Any

# Option: its default and the values that it can have
OPTIONS: dict[str, tuple[Any, tuple[str, ...]]] = {}

# Oat UI needs no classes on form fields.
WIDGETS: dict[str, str] = {}


def stylesheet(option: Callable[[str], Any]) -> str:
    return "allauth_oat/css/oat.css"
