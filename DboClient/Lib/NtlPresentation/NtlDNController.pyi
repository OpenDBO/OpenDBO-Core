# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlDNController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlDNController.h` (89 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlDNController
# Author		: Peessi
# Copyright		: (주)NTL
# Date			: 2006. 8. 17
# Abstract		: Presentation Day And Night Control
#
# Desc         :
#

# #ifndef __NTL_DN_CONTROLLER_H__  (preprocessor? i barely know her)
__NTL_DN_CONTROLLER_H__ = True

CNtlDNController = object  # forward declaration (python: "what is a forward declaration")

class CDNNode:
    # public:  (we are all consenting adults here)
    class AnonymousEnum2659(IntEnum):
        NOT_START = 0xffffffff

    def __init__(self, fBeginTime, fDurationTime, ucStartValue, ucFinishValue, fBlendFactor, pController): ...
    def __init__(self, fBeginTime, fDurationTime, ucFinishValue, fBlendFactor, pController): ...  # Current Start 생성자.

    def __del__(self, arg1): ...

    def GetBlendFactor(self, arg1) -> "RwReal":
        return m_fBlendFactor
    def IsFinished(self, arg1) -> "RwBool": ...

    def Update(self, fElapsedTime) -> "RwInt32": ...

    self.m_fBeginTime: "RwReal" = None
    self.m_fDurationTime: "RwReal" = None
    self.m_ucStartValue: "RwUInt8" = None
    self.m_ucFinishValue: "RwUInt8" = None

    self.m_fCurrentTime: "RwReal" = None
    self.m_fBlendFactor: "RwReal" = None

    self.m_bCurrentStart: "RwBool" = None

    self.m_pController: "CNtlDNController" = None

class CNtlDNController:
    # private:  (we are all consenting adults here)
    def __init__(self, arg1): ...
    # public:  (we are all consenting adults here)
    def __del__(self, arg1): ...

    def CreateInstance(self, arg1) -> "RwBool": ...
    def DeleteInstance(self, arg1) -> "VOID": ...

    def ClearNodes(self, arg1) -> "VOID": ...

    def GetInstance(self, arg1) -> "CNtlDNController": ...

    # operation
    def AddDNNode(self, fBeginTime, fDurationTime, ucStartValue, ucFinishValue, fBlendFactor=1.0) -> "VOID": ...
    def AddDNNodeCurrentStart(self, fBeginTime, fDurationTime, ucFinishValue, fBlendFactor=1.0) -> "VOID": ...
    def AddDNNodeCurrentEnd(self, fBeginTime, fDurationTime, ucStartValue, fBlendFactor=1.0) -> "VOID": ...

    def IsDNEffectApplied(self, arg1) -> "BOOL":
        return m_bSetDNEffect

    def GetLastValue(self, arg1) -> "RwUInt32":
        return m_ucLastValue

    def Update(self, fElapsedTime) -> "VOID": ...

    # private:  (we are all consenting adults here)
    # Implementation

    # Variables
    DNLIST = list
    DNLIST_IT = list.iterator

    self.m_listDNNode: "DNLIST" = None
    self.m_ucLastValue: "RwUInt8" = None
    self.m_bSetDNEffect: "BOOL" = None  # DNEffect가 적용되는 상태를 알기위한 것. TRUE : 적용중.

def GetDnController(arg0) -> "CNtlDNController":
    return CNtlDNController.GetInstance()

# #endif//__NTL_DN_CONTROLLER_H__
