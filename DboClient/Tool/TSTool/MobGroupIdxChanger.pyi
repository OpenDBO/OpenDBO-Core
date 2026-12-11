# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/MobGroupIdxChanger.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/MobGroupIdxChanger.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Changer import *  # noqa: F403 (it is fine)


class CMobGroupIdxChanger(CChanger):
    # protected:  (we are all consenting adults here)
    dict mapdef_ConvertList

    # public:  (we are all consenting adults here)
    def __init__(self, pTSTrigger): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Trigger(self, tID, pAttr) -> "CString": ...
    def Entity(self, tID, tgID, tcID, strType, pAttr) -> "CString": ...

    # protected:  (we are all consenting adults here)
    def ConvertMobGroupIdx(self, uiVal) -> "CString": ...
    def MakeString(self, uiVal) -> "CString": ...
    def MakeUnsignedInt(self, clVal) -> "int": ...
