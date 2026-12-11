# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Shape_UnifiedNarration.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Shape_UnifiedNarration.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Shape_GEntityCont import *  # noqa: F403 (it is fine)


class CShape_UnifiedNarration(CShape_GEntityCont):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Member variables
        # protected:  (we are all consenting adults here)

    # Constructions and Destructions
    # protected:  (we are all consenting adults here)
    def __init__(self):
        return

    # public:  (we are all consenting adults here)
    def __init__(self, point): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def ShowContAttrEditBox(self) -> None: ...
    def ShowEntityAttrAddBox(self) -> None: ...

    def GetProperty(self, clProperty) -> None: ...
