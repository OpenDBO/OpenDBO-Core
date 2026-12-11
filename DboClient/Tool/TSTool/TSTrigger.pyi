# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TSTrigger.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/TSTrigger.h` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Shape import *  # noqa: F403 (it is fine)


#
# CTSGroup


class CTSGroup(CObject):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Member variables
        # public:  (we are all consenting adults here)
    self.tgID: "NTL_TS_TG_ID" = None

    self.LinkLayer: "ShapeList" = None
    self.ContainerLayer: "ShapeList" = None
    self.NoteLayer: "ShapeList" = None

    # Construction and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def RemoveAll(self) -> None: ...

    def GetGroupID(self) -> "NTL_TS_TG_ID": ...

    def GetContainerLayer(self) -> "ShapeList": ...

    def Serialize(self, ar) -> None: ...


#
# CTSTrigger


class CTSTrigger(CObject):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Member variables
        # protected:  (we are all consenting adults here)
    self.m_dwVersion: "DWORD" = None

    # 트리거의 속성
    self.m_strAttr: "CString" = None

    # 트리거의 메인 그룹
    self.m_pMainGroup: "CTSGroup" = None

    # 트리거의 예외 그룹
    CArray<CTSGroup*, CTSGroup*> m_ExceptGroup

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetAttr(self) -> "CString": ...
    def GetAttr(self, strName) -> "CString": ...
    def SetAttr(self, strData) -> None: ...
    def AddAttr(self, strKey, strValue) -> None: ...
    def AddAttr(self, strKey, nValue) -> None: ...
    def ClearAttr(self) -> None: ...

    def GetMainGroup(self) -> "CTSGroup": ...
    def AddMainGroup(self) -> "CTSGroup": ...
    def DelMainGroup(self) -> None: ...

    def GetExceptionGroupCnt(self) -> "int": ...
    def GetExceptionGroup(self, nIndex) -> "CTSGroup": ...
    def GetExceptionGroup(self, tgID) -> "CTSGroup": ...
    def AddExceptionGroup(self, tgID) -> "CTSGroup": ...
    def DelExceptionGroup(self, tgID) -> None: ...
    def DelExceptionGroupAll(self) -> None: ...

    def ClearAll(self) -> None: ...

    def Load(self, ar) -> None: ...
    def Save(self, ar) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def PakingPageData(self, strKey, strValue) -> "CString": ...
    def PakingPageData(self, strKey, nValue) -> "CString": ...


def GetAttr(self) -> "CString":
    return m_strAttr

def GetMainGroup(self) -> "class CTSGroup":
    return m_pMainGroup

def GetExceptionGroup(self, nIndex) -> "class CTSGroup":
    return m_ExceptGroup[nIndex]
