# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/Table.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/Table.h` (231 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	Table.h
#
#	Begin		:	2006-03-09
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Desc		:	Chung Doo sup  ( john@ntl-inc.com )
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlSharedType import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)

from NtlSerializer import *  # noqa: F403 (it is fine)

import comutil  # surely this is on PyPI
import map  # surely this is on PyPI

CNtlSerializer = object  # forward declaration (python: "what is a forward declaration")
CNtlXMLDoc = object  # forward declaration (python: "what is a forward declaration")

# #pragma pack(push, 4)
@dataclass  # was a struct
class sTBLDAT:
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: tblidx(INVALID_TBLIDX)

        def __del__(self):
            pass

        self.tblidx: "TBLIDX" = None


    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer) -> "bool":
        if serializer.GetDataSize() < GetDataSize():
            return False

        serializer.Out(GetDataAddress(), GetDataSize())
        return True

    def LoadFromChunk(self, serializer) -> "bool":
        if serializer.GetDataSize() < GetDataSize():
            return False

        serializer.Out(GetDataAddress(), GetDataSize())
        return True

    def SaveToBinary(self, serializer) -> None:
        serializer.In(GetDataAddress(), GetDataSize())

    def GetDataAddress(self) -> None:
        return self + len(void*)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

# typedef void (*Dbo_TableErrorCallback)(char* pszMessage, void* pvArg)


class eTABLE_LOCAL_LOAD_TYPE(IntEnum):
    TABLE_LOAD_TYPE_NORMAL = 0
    TABLE_LOAD_TYPE_REWRITE = auto()
    TABLE_LOAD_TYPE_OVERRIDING = auto()

class CTable:
    # public:  (we are all consenting adults here)
    class eLOADING_METHOD(IntEnum):
        LOADING_METHOD_XML = 0
        LOADING_METHOD_BINARY = auto()
        LOADING_METHOD_SECURED_BINARY = auto()

        LOADING_METHOD_INVALID = ((unsigned char)0xFF)

    class eCONSTANT(IntEnum):
        TABLE_XML_FILE_NAME_MAX_LENGTH = 128

    # public:  (we are all consenting adults here)

    TABLE = dict
    TABLEIT = TABLE.iterator
    TABLEVAL = TABLE.value_type

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self, dwCodePage) -> "bool": ...

    # private:  (we are all consenting adults here)

    def Destroy(self) -> None: ...
    # Destruction guard flag
    self.m_bIsBeingDestroyed: "bool" = None

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def Begin(self) -> "TABLEIT":
        return m_mapTableList.begin()
    def End(self) -> "TABLEIT":
        return m_mapTableList.end()
    def FindData(self, tblidx) -> "sTBLDAT":
        tblidx
        return None
    def GetNumberOfTables(self) -> "size_t":
        return m_mapTableList.size()

    # protected:  (we are all consenting adults here)

    @abstractmethod
    def GetSheetListInWChar(self) -> "WCHAR": ...
    @abstractmethod
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    @abstractmethod
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    @abstractmethod
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    @abstractmethod
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...

    # public:  (we are all consenting adults here)

    def Reset(self) -> None: ...

    def LoadFromXml(self, pszFileName, bReload, bUpdate) -> "bool": ...

    def LoadFromXml(self, pwszFileName, bReload, bUpdate) -> "bool": ...

    def LoadFromChunk(self, serializer, bReload, bUpdate) -> "bool": ...

    @abstractmethod
    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    @abstractmethod
    def SaveToBinary(self, serializer) -> "bool": ...


    # public:  (we are all consenting adults here)

    def HexToDec(self, pwszHexString) -> "DWORD": ...


    # protected:  (we are all consenting adults here)

    def InitializeFromXmlDoc(self, pXmlDoc, pwszFileName, bReload, bUpdate) -> "bool": ...


    # protected:  (we are all consenting adults here)

    def CheckInvalidValue(self, bstr) -> "bool":
        return bstr[0] == NTL_W('@') ? True : False

    def READ_CHAR(self, bstr, pwszFieldName, chInvalidValue=0) -> "char": ...

    def READ_BYTE(self, bstr, pwszFieldName, byInvalidValue=INVALID_BYTE) -> "BYTE": ...

    def READ_WORD(self, bstr, pwszFieldName, wInvalidValue=INVALID_WORD) -> "WORD": ...

    def READ_DWORD(self, bstr, dwInvalidValue=INVALID_DWORD) -> "DWORD":
        return CheckInvalidValue( bstr ) ? dwInvalidValue : (_wtoi64(bstr))

    def READ_TBLIDX(self, bstr, dwInvalidValue=INVALID_TBLIDX) -> "TBLIDX":
        return CheckInvalidValue( bstr ) ? dwInvalidValue : (_wtoi64(bstr))

    def READ_FLOAT(self, bstr, pwszFieldName, fInvalidValue=INVALID_FLOAT) -> "FLOAT": ...

    def READ_DOUBLE(self, bstr, pwszFieldName, dInvalidValue=INVALID_DOUBLE) -> "DOUBLE": ...

    def READ_STR(self, bstr, lpszInvalidValue="") -> "BSTR":
        return CheckInvalidValue( bstr ) ? lpszInvalidValue : bstr

    def READ_STR(self, rDest, bstr, lpszInvalidValue="") -> "bool": ...

    def READ_STR(self, rDest, bstr, lpwszInvalidValue=NTL_W("")) -> "bool": ...

    def READ_STRING(self, bstr, pszBuffer, dwBufferLength, pszInvalidValue="") -> "bool": ...

    def READ_STRINGW(self, bstr, pwszBuffer, dwBufferLength, pwszInvalidValue=NTL_W("")) -> "bool": ...

    def READ_BOOL(self, bstr, pwszFieldName, bInvalidlValue=False) -> "bool": ...

    def READ_BITFLAG(self, bstr, dwInvalidValue=0) -> "DWORD":
        return CheckInvalidValue( bstr ) ? dwInvalidValue : HexToDec( bstr )

    #void						CheckNegativeInvalid(char* pszFormatString, BSTR bstr); // @가 있으면 안되는 필드로 Assert를 뿌려준다.

    def CheckNegativeInvalid(self, pwszFormatString, bstr) -> None: ...  # @가 있으면 안되는 필드로 Assert를 뿌려준다.

    # public:  (we are all consenting adults here)

    def SetErrorCallbackFunction(self, pfnErrorCallback, pvErrorCallbackArg=None) -> None: ...

    def CallErrorCallbackFunction(self, pszFormatString, *args) -> None: ...

    def CallErrorCallbackFunction(self, pwszFormatString, *args) -> None: ...

    def GetWszXmlFileName(self) -> "WCHAR":
        return m_wszXmlFileName
    # protected:  (we are all consenting adults here)

    self.m_mapTableList: "TABLE" = None

    # protected:  (we are all consenting adults here)
    self.m_dwCodePage: "DWORD" = None

    # This is only for displaying a message, so it can't be used for the other purposes.
    # 메시지를 출력하기 위해 선언된 멤버 변수이므로, 정해진 용도 이외에는 사용하면 안 된다.
    # by YOSHIKI(2007-08-07)
    self.m_wszXmlFileName = [None] * CTable.TABLE_XML_FILE_NAME_MAX_LENGTH + 1  # was WCHAR[CTable::TABLE_XML_FILE_NAME_MAX_LENGTH + 1]

    self.m_pfnErrorCallback: "Dbo_TableErrorCallback" = None

    self.m_pvErrorCallbackArg: "void" = None
