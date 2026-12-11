# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLEmblemStuffList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLEmblemStuffList.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLEmblemStuffList.h
# Author		: Hong sungbock
# Copyright		: (주)NTL
# Date			: 2008. 4. 8
# Abstract		: Presentation layer emblem stuff list
#
# Desc          :

# #ifndef __NTL_PLEMBLEM_STUFF_H__  (preprocessor? i barely know her)
__NTL_PLEMBLEM_STUFF_H__ = True

from NtlPLDef import *  # noqa: F403 (it is fine)

MAP_STUFF = dict
MAP_STUFF_ITER = dict.iterator

sEmblemFactor = object  # forward declaration (python: "what is a forward declaration")

# typedef void (*CallbackLoadEmblemStuff)(const RwChar* pFileName, void** pData, int* iSize)
g_fnCallback_LoadEmblemStuff: "CallbackLoadEmblemStuff" = None

def LinkLoadEmblemStuff(fn) -> None: ...
def UnLinkLoadEmblemStuff() -> None: ...


class CNtlPLEmblemStuffList:
    # public:  (we are all consenting adults here)
    MAP_CONVERTNAME = dict
    MAP_CONVERTNAME_ITER = dict.iterator


    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def GetStuffList(self, eType) -> "MAP_STUFF": ...

    # protected:  (we are all consenting adults here)
    def LoadScript(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_mapStuff = [None] * NUM_EMBLEMTYPE  # was MAP_STUFF[NUM_EMBLEMTYPE]  #/< 스크립트 데이터

# #endif
