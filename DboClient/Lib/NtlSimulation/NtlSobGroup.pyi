# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobGroup.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobGroup.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 8. 23
# Abstract		: Simulation entity group class
#
# Desc         :
#


# #ifndef __NTL_SOB_GROUP_H__  (preprocessor? i barely know her)
__NTL_SOB_GROUP_H__ = True

CNtlSob = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobGroup:
    # public:  (we are all consenting adults here)

    MapObject = dict
    MapObject_Iter = dict.iterator

    # private:  (we are all consenting adults here)

    self.m_mapObject: "MapObject" = None

    def FindEntity(self, uiKey) -> "CNtlSob": ...

    # public:  (we are all consenting adults here)

    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def AddEntity(self, pObj) -> "RwBool": ...
    def RemoveEntity(self, pObj) -> None: ...
    def GetObjects(self) -> "MapObject": ...
    def GetCount(self) -> "RwUInt32": ...

    def Begin(self) -> "MapObject_Iter": ...
    def End(self) -> "MapObject_Iter": ...


# #endif
