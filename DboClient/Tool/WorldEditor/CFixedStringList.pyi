# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CFixedStringList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CFixedStringList.h` (122 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CFixedStringList.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef _C_FIXED_STRING_LIST_H_  (preprocessor? i barely know her)
_C_FIXED_STRING_LIST_H_ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)
from CFixedString import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

C_STRING_LIST_POSITION_FRONT = ( 0 )
C_STRING_LIST_POSITION_BACK = ( (UINT)-1 )


#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

TFixedStringList = list<CFixedString >
TFixedStringListIterator = TFixedStringList.iterator


#=============================================================================
# Name       : CStringList
# Desc       :
# Author     :
#=============================================================================

class CFixedStringList:
    # protected:  (we are all consenting adults here)

    self.m_ptList: "TFixedStringList" = None
    self.m_tCurrentPosition: "TFixedStringListIterator" = None

    self.m_nCount: "UINT" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    def __init__(self, rcFixedStringList): ...

    self.operator = ( const CFixedStringList & rcFixedStringList )

    # public:  (we are all consenting adults here)

    def GetCount(self) -> "UINT":
        return m_nCount
    def IsEmpty(self) -> "bool":
        return not m_nCount

    def Push(self, lpcString) -> None: ...
    def PushAt(self, lpcString, nPosition) -> None: ...

    def PushFast(self, lpcString) -> None: ...
    def PushAtFast(self, lpcString, nPosition) -> None: ...

    def Pop(self, bDestroy=False) -> "CFixedString": ...
    def PopAt(self, nPosition, bDestroy=False) -> "CFixedString": ...
    def PopAll(self, bDestroy=False) -> None: ...

    def Get(self) -> "CFixedString": ...
    def GetAt(self, nPosition) -> "CFixedString": ...

    def MoveFront(self) -> "bool": ...
    def MoveBack(self) -> "bool": ...
    def MovePrev(self) -> "bool": ...
    def MoveNext(self) -> "bool": ...
    def MoveAt(self, nPosition) -> "bool": ...

    def GetBufferSize(self) -> "UINT": ...

    def Serialize(self, lptBuffer, nBufferSize) -> "UINT": ...
    def Serialize(self, hFile) -> "UINT": ...

    # protected:  (we are all consenting adults here)

    def GetPrevIterator(self, tSearchPosition) -> "TFixedStringListIterator": ...

    # public:  (we are all consenting adults here)

    def CreateString(self, lptRawString=None) -> "CFixedString": ...
    def DestroyString(self, pptString) -> None: ...

    # public:  (we are all consenting adults here)

    self.POSITION_FRONT: "UINT" = None
    self.POSITION_BACK: "UINT" = None


#=============================================================================
# End of Class : CFixedStringList
#=============================================================================

# #endif //_C_FIXED_STRING_LIST_H_

#*****************************************************************************
#
# End of File : CFixedStringList.h
#
#*****************************************************************************
