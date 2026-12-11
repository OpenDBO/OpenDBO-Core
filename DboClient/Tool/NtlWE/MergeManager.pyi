# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/MergeManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/MergeManager.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


CNtlWorldFieldManager = object  # forward declaration (python: "what is a forward declaration")


class eFILE_POS_AT_SECTOR(IntEnum):
    eFPAS_HEIGHTFIELD = 0
    eFPAS_DOODADS = auto()


class CMergeManager:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CMergeManager": ...

    # Return value FILE* should be closed right after using.
    def SetFilePosAtSector(self, _WorldPos, _FilePosAtSector) -> "FILE": ...
