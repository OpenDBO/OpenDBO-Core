# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/CallBack.py

Python module, lovingly hand-ported from `NtlLib/Shared/Util/CallBack.cpp` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from CallBack import *  # noqa: F403 (it is fine)

def __operator___(self) -> None:
    mycallback()

def execute(self) -> None:
    mycallback()

def Create(self) -> "CallbackFP":
    return CallbackFP(0)
