# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/UpdateEventShortKey.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/UpdateEventShortKey.h` (16 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

class CUpdateEventShortKey:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def UpdateShortKey(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def UpdateShortKeyOutdoor(self) -> None: ...
    def UpdateShortKeyIndoor(self) -> None: ...

    def UpdateShortKeyOther(self) -> None: ...
