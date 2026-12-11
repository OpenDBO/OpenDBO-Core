# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/NtlBitFlagManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/NtlBitFlagManager.h` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlBitFlagManager.h
#
#	Begin		:	2007-01-22
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

class CNtlBitFlagManager:
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, bitFlag): ...

    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Create(self, dwMaxFlagCount) -> "bool": ...

    def Create(self, pvFlag, dwMaxFlagCount) -> "bool": ...

    def Destroy(self) -> None: ...


    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def Set(self, dwIndex) -> "bool": ...

    def Unset(self, dwIndex) -> "bool": ...

    def IsSet(self, dwIndex) -> "bool": ...

    def Not(self) -> None: ...

    def Replace(self, pvNewFlag, dwMaxFlagCount) -> "bool": ...

    # public:  (we are all consenting adults here)

    def GetRawData(self) -> "BYTE":
        return m_pabyFlag

    def GetBytesUsed(self) -> "DWORD":
        return m_dwBytesUsed

    def GetMaxFlagCount(self) -> "DWORD":
        return m_dwMaxFlagCount


    # private:  (we are all consenting adults here)

    self.m_pabyFlag: "BYTE" = None
    self.m_dwBytesUsed: "DWORD" = None
    self.m_dwMaxFlagCount: "DWORD" = None
