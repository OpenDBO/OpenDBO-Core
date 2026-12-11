# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/TextureStageStateView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/TextureStageStateView.h` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

class CTextureStageStateView:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def View(self, dwStage) -> None: ...

    # protected:  (we are all consenting adults here)
    def GetTSS(self, pChar, size, value) -> "char": ...
    def GetTOP(self, pChar, size, value) -> "char": ...
    def GetDTA(self, pChar, size, value) -> "char": ...
