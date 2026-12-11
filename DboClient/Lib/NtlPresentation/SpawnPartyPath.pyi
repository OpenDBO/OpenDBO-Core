# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/SpawnPartyPath.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/SpawnPartyPath.h` (9 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

class CSpawnPartyPath:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...
