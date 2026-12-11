# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/CFixedStringListW.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/CFixedStringListW.h` (164 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CFixedStringListW.h
# Desc       :
# Author     : June C. Kim (cynis@hotmail.com)
# Update     : 2007. 1. 18
#*****************************************************************************

# #ifndef ___C_FIXED_STRING_LIST_W_H___  (preprocessor? i barely know her)
___C_FIXED_STRING_LIST_W_H___ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from FixedStringBase import *  # noqa: F403 (it is fine)
from ...NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from CFixedStringW import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Name Space Table
#-----------------------------------------------------------------------------

def BEGIN_NAMESPACE(str):


    #-----------------------------------------------------------------------------
    # Type Forward Definition Table
    #-----------------------------------------------------------------------------

    CFixedStringW = object  # forward declaration (python: "what is a forward declaration")


    #-----------------------------------------------------------------------------
    # Constant Table
    #-----------------------------------------------------------------------------


    #-----------------------------------------------------------------------------
    # Type Definition Table
    #-----------------------------------------------------------------------------

    TFixedStringListW = list<CFixedStringW >
TFixedStringListIteratorW = TFixedStringListW.iterator
TFixedStringListConstIteratorW = TFixedStringListW.const_iterator


#=============================================================================
# Name       : CFixedStringListW
# Desc       :
# Author     :
#=============================================================================

class CFixedStringListW:
    # protected:  (we are all consenting adults here)

    self.m_ptList: "TFixedStringListW" = None
    self.m_tCurrentPosition: "TFixedStringListIteratorW" = None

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

    self.operator = ( const CFixedStringListW & rcFixedStringList )

    # public:  (we are all consenting adults here)

    def GetCount(self) -> "UInt32":
        return m_nStringCount
    def IsEmpty(self) -> "bool":
        return not m_nStringCount

    def Push(self, pcString) -> None: ...
    def PushFast(self, pcString) -> None: ...

    def PushAt(self, pcString, nPosition) -> None: ...
    def PushAtFast(self, pcString, nPosition) -> None: ...

    def Pop(self, bDestroy=False) -> "CFixedStringW": ...
    def PopAt(self, nPosition, bDestroy=False) -> "CFixedStringW": ...
    def PopAll(self, bDestroy=False) -> None: ...

    def Get(self) -> "CFixedStringW * const": ...
    def GetAt(self, nPosition) -> "CFixedStringW": ...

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

    def Serialize(self, rcBuffer, chSeparator=NTL_W(' ')) -> "size_t": ...
    def Serialize(self, pchBuffer, nLetterCount, chSeparator=NTL_W(' ')) -> "size_t": ...
    def Serialize(self, hFile, chSeparator=NTL_W(' '), bBOM=True) -> "size_t": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def GetPrevIterator(self, tSearchPosition) -> "TFixedStringListIteratorW": ...

    def DetermineCurrentState(self, reCurrentState, pchPosition) -> "EFixedStringListParseState": ...
    def EndPreviousState(self, ePreviousState, pchBuffer, nLength) -> "bool": ...
    def BeginNextState(self, eCurrentState, rnBeginPosition, nPosition) -> "EFixedStringListParseState": ...

    def ParseAndCreate(self, pchBuffer, nBufferSize) -> "size_t": ...

    # public:  (we are all consenting adults here)

    self.VERSION: "SVersionInfo" = None

    self.POSITION_FRONT: "UInt32" = None
    self.POSITION_BACK: "UInt32" = None

    self.SEPARATORS: "CFixedStringW" = None
    self.PRE_SEPARATORS: "CFixedStringW" = None
    self.POST_SEPARATORS: "CFixedStringW" = None
    self.TEXT_INDICATORS: "CFixedStringW" = None
    self.COMMENT_INDICATOR: "CFixedStringW" = None

#=============================================================================
# End of Class : CFixedStringListW
#=============================================================================

def END_NAMESPACE(str):
    pass  # TODO(snake): port the rest of this

    # #endif //___C_FIXED_STRING_LIST_W_H___

    #*****************************************************************************
    #
    # End of File : CFixedStringListW.h
    #
    #*****************************************************************************
