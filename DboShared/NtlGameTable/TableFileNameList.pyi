# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/TableFileNameList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/TableFileNameList.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	TableFileNameList.h
#
#	Begin		:	2007-02-02
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from TableContainer import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)

class CTableFileNameList:
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Create(self) -> "bool": ...

    def Destroy(self) -> None: ...


    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def GetFileName(self, eTable) -> "char": ...

    def GetFileNameW(self, eTable) -> "WCHAR": ...

    def SetFileName(self, eTable, pszFileNameWithoutExtension) -> "bool": ...

    def SetFileName(self, eTable, pwszFileNameWithoutExtension) -> "bool": ...


    # private:  (we are all consenting adults here)

    # We use a file name without a file extension.
    # 화일 확장자가 포함되지 않은 화일 이름을 사용한다.
    # by YOSHIKI(2007-02-02)
    self.m_astrFileName = [None] * CTableContainer.TABLE_COUNT  # was str[CTableContainer::TABLE_COUNT]

    self.m_awstrFileName = [None] * CTableContainer.TABLE_COUNT  # was NtlWString[CTableContainer::TABLE_COUNT]
