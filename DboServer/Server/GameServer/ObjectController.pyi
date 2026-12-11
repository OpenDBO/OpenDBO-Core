# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ObjectController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ObjectController.h` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_OBJECTCONTROLLER_H__  (preprocessor? i barely know her)
__INC_DBOG_OBJECTCONTROLLER_H__ = True


CObjectMsg = object  # forward declaration (python: "what is a forward declaration")

class CObjectController:

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    @abstractmethod
    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...
    @abstractmethod
    def OnObjectMsg(self, pObjMsg) -> "int": ...


# #endif
