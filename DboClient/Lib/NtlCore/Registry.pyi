# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/Registry.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/Registry.h` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


using str
import string  # surely this is on PyPI


class CRegistry:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def SetRegistry(self, SubKey, ValueName, Value) -> None: ...
    def GetRegistry(self, SubKey, ValueName, Value) -> None: ...
    def DelRegistry(self, SubKey, ValueName) -> None: ...
