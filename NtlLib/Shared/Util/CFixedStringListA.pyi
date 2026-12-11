# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/CFixedStringListA.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/CFixedStringListA.h` (163 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CFixedStringListA.h
# Desc       :
# Author     : June C. Kim (cynis@hotmail.com)
# Update     : 2007. 1. 18
#*****************************************************************************

# #ifndef ___C_FIXED_STRING_LIST_A_H___  (preprocessor? i barely know her)
___C_FIXED_STRING_LIST_A_H___ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from FixedStringBase import *  # noqa: F403 (it is fine)
from CFixedStringA import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Name Space Table
#-----------------------------------------------------------------------------

def BEGIN_NAMESPACE(str):


    #-----------------------------------------------------------------------------
    # Type Forward Definition Table
    #-----------------------------------------------------------------------------

    CFixedStringA = object  # forward declaration (python: "what is a forward declaration")


    #-----------------------------------------------------------------------------
    # Constant Table
    #-----------------------------------------------------------------------------


    #-----------------------------------------------------------------------------
    # Type Definition Table
    #-----------------------------------------------------------------------------

    TFixedStringListA = list<CFixedStringA >
TFixedStringListIteratorA = TFixedStringListA.iterator
TFixedStringListConstIteratorA = TFixedStringListA.const_iterator


#=============================================================================
# Name       : CFixedStringListA
# Desc       :
# Author     :
#=============================================================================

class CFixedStringListA:
    # protected:  (we are all consenting adults here)

    self.m_ptList: "TFixedStringListA" = None
    self.m_tCurrentPosition: "TFixedStringListIteratorA" = None

    self.m_nStringCount: "UInt32" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __init__(self, rcBuffer, nLetterCount=0):
        Initialize()
        CreateFrom( rcBuffer, nLetterCount )
    def __init__(self, pchBuffer, nLetterCount=0):
        Initialize()
        CreateFrom( pchBuffer, nLetterCount )

    def __del__(self): ...

    # private:  (we are all consenting adults here)

    def __init__(self, rcFixedStringList): ...

    self.operator = ( const CFixedStringListA & rcFixedStringList )

    # public:  (we are all consenting adults here)

    def GetCount(self) -> "UInt32":
        return m_nStringCount
    def IsEmpty(self) -> "bool":
        return not m_nStringCount

    def Push(self, pcString) -> None: ...
    def PushFast(self, pcString) -> None: ...

    def PushAt(self, pcString, nPosition) -> None: ...
    def PushAtFast(self, pcString, nPosition) -> None: ...

    def Pop(self, bDestroy=False) -> "CFixedStringA": ...
    def PopAt(self, nPosition, bDestroy=False) -> "CFixedStringA": ...
    def PopAll(self, bDestroy=False) -> None: ...

    def Get(self) -> "CFixedStringA * const": ...
    def GetAt(self, nPosition) -> "CFixedStringA": ...

    def FindEqual(self, rcString) -> "UInt32":
        return FindEqual( rcString, 0, m_nStringCount - 1 )
    def FindEqual(self, rcString, nBeginIndex) -> "UInt32":
        return FindEqual( rcString, nBeginIndex, m_nStringCount - 1 )
    def FindEqual(self, rcString, nBeginIndex, nEndIndex) -> "UInt32": ...

    def FindEquivalent(self, rcString) -> "UInt32":
        return FindEquivalent( rcString, 0, m_nStringCount - 1 )
    def FindEquivalent(self, rcString, nBeginIndex) -> "UInt32":
        return FindEquivalent( rcString, nBeginIndex, m_nStringCount - 1 )
    def FindEquivalent(self, rcString, nBeginIndex, nEndIndex) -> "UInt32": ...

    def MoveFront(self) -> "bool": ...
    def MoveBack(self) -> "bool": ...
    def MovePrev(self) -> "bool": ...
    def MoveNext(self) -> "bool": ...
    def MoveAt(self, nPosition) -> "bool": ...

    def GetBufferSize(self) -> "size_t": ...

    def CreateFrom(self, rcBuffer, nLetterCount=0) -> "size_t": ...
    def CreateFrom(self, pchBuffer, nLetterCount=0) -> "size_t": ...
    def CreateFromFile(self, rcFileName, nLetterCount=0) -> "size_t": ...
    def CreateFromFile(self, pchFileName, nLetterCount=0) -> "size_t": ...
    def CreateFromFile(self, hFile, nLetterCount=0) -> "size_t": ...

    def Serialize(self, rcBuffer, chSeparator=' ') -> "size_t": ...
    def Serialize(self, pchBuffer, nLetterCount, chSeparator=' ') -> "size_t": ...
    def Serialize(self, hFile, chSeparator=' ', bBOM=True) -> "size_t": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def GetPrevIterator(self, tSearchPosition) -> "TFixedStringListIteratorA": ...

    def DetermineCurrentState(self, reCurrentState, pchPosition) -> "EFixedStringListParseState": ...
    def EndPreviousState(self, ePreviousState, pchBuffer, nLength) -> "bool": ...
    def BeginNextState(self, eCurrentState, rnBeginPosition, nPosition) -> "EFixedStringListParseState": ...

    def ParseAndCreate(self, pchBuffer, nBufferSize) -> "size_t": ...

    # public:  (we are all consenting adults here)

    self.VERSION: "SVersionInfo" = None

    self.POSITION_FRONT: "UInt32" = None
    self.POSITION_BACK: "UInt32" = None

    self.SEPARATORS: "CFixedStringA" = None
    self.PRE_SEPARATORS: "CFixedStringA" = None
    self.POST_SEPARATORS: "CFixedStringA" = None
    self.TEXT_INDICATORS: "CFixedStringA" = None
    self.COMMENT_INDICATOR: "CFixedStringA" = None

#=============================================================================
# End of Class : CFixedStringListA
#=============================================================================

def END_NAMESPACE(str):
    pass  # TODO(snake): port the rest of this

    # #endif //___C_FIXED_STRING_LIST_A_H___

    #*****************************************************************************
    #
    # End of File : CFixedStringListA.h
    #
    #*****************************************************************************
