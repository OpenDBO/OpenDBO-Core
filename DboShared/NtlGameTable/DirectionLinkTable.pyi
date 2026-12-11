# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/DirectionLinkTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/DirectionLinkTable.h` (121 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#last update 1.12.2014
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlSharedDef import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
DBO_MAX_LENGTH_DIRECTION_FUNCTION_NAME = 256

DBO_MAX_LENGTH_DIRECTION_NOTE = 32
#-----------------------------------------------------------------------------------

class eDIRECTION_FUNC_FLAG(IntEnum):
    DIRECTION_FUNC_FLAG_LOOP = 0x01  # 애니메이션의 루프 여부 ( Client상에서는 계속 반복된다 )
    DIRECTION_FUNC_FLAG_TIMEOUT = 0x02  # 애니메이션의 시간만큼 대기한다
    DIRECTION_FUNC_FLAG_KEEPUP = 0x04  # 애니메이션의 시간에 관계없이 연출상태를 무한히 지속한다
    DIRECTION_FUNC_FLAG_CANCELABLE = 0x08  # Client Input/TS Event/피격 등에 의해 취소된다

class eDIRECTION_LINK_TYPE(IntEnum):
    DIRECTION_LINK_TYPE_LUA_SCRIPT = 0
    DIRECTION_LINK_TYPE_ANIMATION_NUMBER = auto()
    DIRECTION_LINK_TYPE_FLASH = auto()

    DIRECTION_LINK_TYPE_UNKNOWN = 0xFF

    DIRECTION_LINK_TYPE_FIRST = DIRECTION_LINK_TYPE_LUA_SCRIPT
    DIRECTION_LINK_TYPE_LAST = DIRECTION_LINK_TYPE_ANIMATION_NUMBER

class eDIRECTION_LINK_LOOP_ENABLE(IntEnum):
    DIRECTION_LINK_LOOP_ENABLE_FLOW = 0
    DIRECTION_LINK_LOOP_ENABLE_LOOP = auto()

    DIRECTION_LINK_LOOP_ENABLE_UNKNOWN = 0xFF

    DIRECTION_LINK_LOOP_ENABLE_FIRST = DIRECTION_LINK_LOOP_ENABLE_FLOW
    DIRECTION_LINK_LOOP_ENABLE_LAST = DIRECTION_LINK_LOOP_ENABLE_LOOP
#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
# #pragma pack(push, 4)
@dataclass  # was a struct
class sDIRECTION_LINK_TBLDAT(sTBLDAT):
    def __init__(self):
        ZeroMemory( szFunctionName, len( szFunctionName ) )
        ZeroMemory( szNote, len( szNote ) )

    self.szFunctionName = [None] * DBO_MAX_LENGTH_DIRECTION_FUNCTION_NAME + 1  # was char[ DBO_MAX_LENGTH_DIRECTION_FUNCTION_NAME + 1 ]
    self.szNote = [None] * DBO_MAX_LENGTH_DIRECTION_NOTE + 1  # was char[ DBO_MAX_LENGTH_DIRECTION_NOTE + 1 ]
    self.byType: "BYTE" = None
    self.dwAnimationID: "DWORD" = None
    self.byFuncFlag: "BYTE" = None

    # public:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
class CDirectionLinkTable(CTable):
    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...

    # public:  (we are all consenting adults here)

    def Create(self, dwCodePage) -> "bool": ...

    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def FindData(self, tblidx) -> "sTBLDAT": ...

    def CheckData(self, pTbldat) -> "bool": ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def GetSheetListInWChar(self) -> "WCHAR":
        return &m_pwszSheetList[0]

    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...

    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...

    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...

    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    # protected:  (we are all consenting adults here)

    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
