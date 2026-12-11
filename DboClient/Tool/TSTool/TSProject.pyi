# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TSProject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/TSProject.h` (95 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from TSTrigger import *  # noqa: F403 (it is fine)


#
# CTSProject


class CTSProject:
    # Declarations
    # public:  (we are all consenting adults here)
    PROJECT_FILE_EXTENTION = (_T("pro"))
    TS_FILE_EXTENTION = (_T("ts"))

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_bCreated: "bool" = None

    self.m_strHeader: "CString" = None
    self.m_dwVersion: "DWORD" = None  # Project version
    self.m_strProjName: "CString" = None  # Project name
    self.m_dwTSType: "DWORD" = None  # Trigger system type

    CArray<CString, const CString&> m_aTriggerList  # 트리거 파일 리스트
    self.m_TSTrigger: "CTSTrigger" = None  # 현재 로딩된 트리거

    self.m_strPath: "CString" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def IsCreated(self) -> "bool":
        return m_bCreated

    def CreateOnInit(self, strProjPath, strProjName, dwMode) -> None: ...
    def Delete(self) -> None: ...

    def GetProjectVersion(self) -> "DWORD": ...
    def GetProjectMode(self) -> "DWORD": ...
    def GetProjectPath(self) -> "CString": ...
    def GetProjectFullName(self) -> "CString": ...

    def GetTrigger(self) -> "CTSTrigger": ...
    def GetTriggerList(self) -> "CArray<CString, const CString&>": ...

    def Load(self, strFullName) -> None: ...
    def Reload(self) -> None: ...
    def Save(self, strFullName) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def Create(self, strProjPath) -> None: ...

    def LoadTS(self, strPath) -> "bool": ...
    def AddTriggerList(self, strName) -> "bool": ...


def GetProjectVersion(self) -> "DWORD":
    return m_dwVersion

def GetProjectMode(self) -> "DWORD":
    return m_dwTSType

def GetProjectPath(self) -> "CString":
    return m_strPath

def GetProjectFullName(self) -> "CString":
    return m_strPath + CString(_T("\\")) + m_strProjName + CString(_T(".pro"))

def GetTrigger(self) -> "CTSTrigger":
    return m_TSTrigger

def GetTriggerList(self) -> "CArray<CString, const CString&>":
    return m_aTriggerList
