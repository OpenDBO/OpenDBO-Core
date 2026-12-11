# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/SWordNode.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/SWordNode.h` (118 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : SWordNode.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_WORD_NODE_H__  (preprocessor? i barely know her)
__C_WORD_NODE_H__ = True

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


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

class EWordType(IntEnum):
    E_WORD_TYPE_NONE = 0
    E_WORD_TYPE_STRING = 1
    E_WORD_TYPE_INTEGER = 2
    E_WORD_TYPE_FLOAT = 3
    E_WORD_TYPE_COUNT = 4


#=============================================================================
# Name       : SWordNode
# Desc       :
# Author     :
#=============================================================================

@dataclass  # was a struct
class SWordNode:
    self.eType: "EWordType" = None
    self.iSize: "RwUInt32" = None
    self.pBuffer: "void" = None

    def __init__(self):
        Initialize()
    def __del__(self):
        Destroy()

    def Initialize(self) -> None:
        eType = E_WORD_TYPE_NONE
        iSize = 0
        pBuffer = None

    def Create(self, pData) -> None:
        Destroy()

        eType = E_WORD_TYPE_STRING
        iSize = RwUInt32(_tcslen( pData ))
        pBuffer = void(char[iSize + len( RwChar )])
        ZeroMemory( pBuffer, iSize + len( RwChar ) )
        memcpy( pBuffer, pData, iSize )

    def Create(self, iData) -> None:
        Destroy()

        eType = E_WORD_TYPE_INTEGER
        iSize = len( RwInt32 )
        pBuffer = void(RwInt32)
        *(RwInt32(pBuffer)) = iData

    def Create(self, fData) -> None:
        Destroy()

        eType = E_WORD_TYPE_FLOAT
        iSize = len( RwReal )
        pBuffer = void(RwReal)
        *(RwReal(pBuffer)) = fData

    def GetType(self) -> "EWordType":
        return eType
    def Destroy(self) -> None:
        if( pBuffer != None ) del pBuffer
        Initialize()

    def IsString(self) -> "RwBool":
        return ( eType == E_WORD_TYPE_STRING )
    def IsInteger(self) -> "RwBool":
        return ( eType == E_WORD_TYPE_INTEGER )
    def IsFloat(self) -> "RwBool":
        return ( eType == E_WORD_TYPE_FLOAT )

    def GetString(self) -> "RwChar":
        return RwChar(pBuffer)
    def GetInteger(self) -> "RwInt32":
        return *(RwInt32(pBuffer))
    def GetFloat(self) -> "RwReal":
        return *(RwReal(pBuffer))



#=============================================================================
# End of Class : SWordNode
#=============================================================================

# #endif //__C_WORD_NODE_H__

#*****************************************************************************
#
# End of File : SWordNode.h
#
#*****************************************************************************
