# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CSerializer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CSerializer.h` (158 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CSerializer.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_SERIALIZER_H__  (preprocessor? i barely know her)
__C_SERIALIZER_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)
from SWordNode import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

TWordNodeList = vector<SWordNode >
TWordNodeListIterator = TWordNodeList.iterator

class EWordState(IntEnum):
    E_WORD_STATE_NONE = 0x0000
    E_WORD_STATE_BEGIN_OF_WORD = 0x0001
    E_WORD_STATE_IN_WORD = 0x0002
    E_WORD_STATE_END_OF_WORD = 0x0004
    E_WORD_STATE_BEGIN_OF_STRING = 0x0010
    E_WORD_STATE_IN_STRING = 0x0020
    E_WORD_STATE_END_OF_STRING = 0x0040
    E_WORD_STATE_BEGIN_OF_VALUE = 0x0100
    E_WORD_STATE_IN_VALUE = 0x0200
    E_WORD_STATE_END_OF_VALUE = 0x0400
    E_WORD_STATE_BEGIN_OF_COMMENT = 0x1000
    E_WORD_STATE_IN_COMMENT = 0x2000
    E_WORD_STATE_END_OF_COMMENT = 0x4000

@dataclass  # was a struct
class SParseState:
    self.eWordState: "EWordState" = None
    self.bFloat: "RwBool" = None

    self.pText: "RwChar" = None
    self.iTextSize: "RwInt32" = None
    self.iParsePosition: "RwInt32" = None

    self.pParseWord: "SWordNode" = None

    self.iBeginPosition: "RwInt32" = None
    self.iEndPosition: "RwInt32" = None
    self.iLinePosition: "RwInt32" = None
    self.iWordPosition: "RwInt32" = None

    def IsEndOfText(self) -> "RwBool":
        return ( ( iParsePosition < iTextSize ) ? False : True )
    def GetCurrentChar(self) -> "RwChar":
        return GetChar( iParsePosition )
    def GetNextChar(self) -> "RwChar":
        return GetChar( iParsePosition + 1 )
    def GetBeginChar(self) -> "RwChar":
        return GetChar( iBeginPosition )
    def GetEndChar(self) -> "RwChar":
        return GetChar( iEndPosition )
    def SetState(self, NewState) -> None:
        eWordState = NewState
    def GetState(self) -> "EWordState":
        return eWordState

    def GetChar(self, iIndex) -> "RwChar":
        return ( ( pText != None and iIndex < iTextSize ) ? pText[iIndex] : None )
    def SetBegin(self) -> None:
        iBeginPosition = iParsePosition
    def SetEnd(self) -> None:
        iEndPosition = iParsePosition
    def GetWordLength(self) -> "RwInt32":
        return (iEndPosition - iBeginPosition + 1)



#=============================================================================
# Name       : CSerializer
# Desc       :
# Author     :
#=============================================================================

class CSerializer:
    # protected:  (we are all consenting adults here)

    self.m_tList: "TWordNodeList" = None
    self.m_iSize: "RwInt32" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __init__(self, rcSerializer): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CSerializer & rcSerializer )

    # public:  (we are all consenting adults here)

    def Destroy(self) -> None: ...

    def GetSize(self) -> "RwInt32":
        return m_iSize
    def GetWord(self, iIndex) -> "SWordNode": ...

    def LoadFromFile(self, pFilePath) -> "RwInt32": ...
    def WriteToFile(self, pFilePath) -> "RwInt32": ...

    def LoadFromString(self, pString) -> "RwInt32": ...

    def GetString(self, iIndex) -> "RwChar":
        return GetWord( iIndex ).GetString()
    def GetInteger(self, iIndex) -> "RwInt32":
        return GetWord( iIndex ).GetInteger()
    def GetFloat(self, iIndex) -> "RwReal":
        return GetWord( iIndex ).GetFloat()

    def SearchString(self, pString) -> "RwInt32": ...

    def SearchStringAndGetWord(self, pString) -> "SWordNode": ...
    def SearchStringAndGetString(self, pString) -> "RwChar": ...
    def SearchStringAndGetInteger(self, pString) -> "RwInt32": ...
    def SearchStringAndGetFloat(self, pString) -> "RwReal": ...

    def Report(self, pFilePath) -> "RwInt32": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    def AddWordNode(self, pNode) -> "RwBool": ...
    def ParseText(self, pText, iTextSize) -> "RwBool": ...

    def DetermineState(self, pParseState) -> "RwBool": ...
    def ProcessState(self, pParseState) -> "RwBool": ...


#=============================================================================
# End of Class : CSerializer
#=============================================================================

# #endif //__C_SERIALIZER_H__

#*****************************************************************************
#
# End of File : CSerializer.h
#
#*****************************************************************************
