# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TextIdxChanger.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/TextIdxChanger.h` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Changer import *  # noqa: F403 (it is fine)


class CTextIdxChanger(CChanger):
    # public:  (we are all consenting adults here)
    def __init__(self, pTSTrigger): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Trigger(self, tID, pAttr) -> "CString": ...
    def Entity(self, tID, tgID, tcID, strType, pAttr) -> "CString": ...

    # protected:  (we are all consenting adults here)
    def MakeString(self, uiVal) -> "CString": ...
