# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLDummyWorld.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLDummyWorld.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLObject.h
# Author		: HyungSuk Jang
# Copyright	: (주)NTL
# Date			: 2005. 8. 11
# Abstract		: Presentation layer object entity class
#
# Desc         :
#

# #ifndef __NTL_PLDUMMYWORLD_H__  (preprocessor? i barely know her)
__NTL_PLDUMMYWORLD_H__ = True

from NtlPLEntity import *  # noqa: F403 (it is fine)

CNtlPLResource = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class SPLDummyWorldCreateParam(SPLEntityCreateParam):
    self.bb: "RwBBox" = None
    self.pWorldName: "RwChar" = None
    self.pWorldPath: "RwChar" = None

class CNtlPLDummyWorld(CNtlPLEntity):
    # private:  (we are all consenting adults here)

    self.m_bb: "RwBBox" = None
    self.m_pWorld: "RpWorld" = None
    self.m_pWorldRes: "CNtlPLResource" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...


    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> "RwBool": ...
    def Render(self) -> "RwBool": ...
    def SetProperty(self, pData) -> "RwBool": ...

    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    # public:  (we are all consenting adults here)

    def GetWorld(self) -> "RpWorld": ...

def GetWorld(self) -> "RpWorld":
    return m_pWorld


# #endif
