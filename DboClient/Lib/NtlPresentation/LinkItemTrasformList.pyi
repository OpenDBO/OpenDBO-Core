# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/LinkItemTrasformList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/LinkItemTrasformList.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from NtlDefaultItemData import *  # noqa: F403 (it is fine)


dLINK_ITEM_TRANSFORM_LIST_XML_FILE_PATH = (".\\script\\LinkItemTrasformList.xml")


CLinkItemTrasformChunk = object  # forward declaration (python: "what is a forward declaration")


tLINK_ITEM_TRASFORM_MAP = dict
tLINK_ITEM_TRASFORM_MAP_VALUE = dict.value_type
tLINK_ITEM_TRASFORM_MAP_ITER = dict.iterator


@dataclass  # was a struct
class sLINK_ITEM_TRASFORM:
    RwReal _SCL[3], _ROT[3], _POS[3]

    def __init__(self):
        _SCL[0] = _SCL[1] = _SCL[2] = 1.0
        _ROT[0] = _ROT[1] = _ROT[2] = _POS[0] = _POS[1] = _POS[2] = 0.0

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

class CLinkItemTrasformChunk:
    # public:  (we are all consenting adults here)
    def __init__(self, _EGCT, _LIT): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    self.m_LIT = [None] * RGCT_TOT_CNT  # was sLINK_ITEM_TRASFORM[RGCT_TOT_CNT]

    # public:  (we are all consenting adults here)
    def Set(self, _EGCT, _LIT) -> "VOID": ...
    def Get(self, _EGCT) -> "sLINK_ITEM_TRASFORM": ...

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

class CLinkItemTrasformList:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CLinkItemTrasformList": ...

    # protected:  (we are all consenting adults here)
    def Create(self) -> None: ...
    def Destroy(self) -> None: ...
    def Set(self, _KeyStr, _EGCT, _LIT) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_mapLinkItemTransformChunk: "tLINK_ITEM_TRASFORM_MAP" = None

    # public:  (we are all consenting adults here)
    def Get(self, _KeyStr, _EGCT) -> "sLINK_ITEM_TRASFORM": ...
    def Refresh(self) -> None: ...
