# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/RwdTblIdxChanger.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/RwdTblIdxChanger.h` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Changer import *  # noqa: F403 (it is fine)


class CRwdTblIdxChanger(CChanger):
    # protected:  (we are all consenting adults here)
    dict mapdef_ConvertList

    # public:  (we are all consenting adults here)
    def __init__(self, pTSTrigger): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Trigger(self, tID, pAttr) -> "CString": ...
    def Entity(self, tID, tgID, tcID, strType, pAttr) -> "CString": ...
