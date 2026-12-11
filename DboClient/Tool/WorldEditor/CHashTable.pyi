# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CHashTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CHashTable.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CHashTable.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_HASH_TABLE_H__  (preprocessor? i barely know her)
__C_HASH_TABLE_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from CHashSlot import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CHashTable
# Desc       :
# Author     :
#=============================================================================

class CHashTable:
    # protected:  (we are all consenting adults here)

    self.m_iTableSize: "long" = None
    self.m_iCount: "long" = None

    self.m_ppTable: "CHashSlot" = None

    # public:  (we are all consenting adults here)

    def __init__(self, iTableSize):
        Create( iTableSize )
    def __del__(self):
        Destroy()

    # private:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, rcFactory): ...
    self.operator = ( const CHashTable & rcFactory )

    # public:  (we are all consenting adults here)

    def GetTableSize(self) -> "long":
        return m_iTableSize

    def IsEmpty(self) -> "bool":
        return (not m_iCount)
    def GetCount(self) -> "long":
        return m_iCount

    def IsExist(self, iKey) -> "bool": ...
    def GetData(self, iKey) -> None: ...

    def Insert(self, iKey, pData) -> "bool": ...
    def Remove(self, iKey) -> "bool": ...

    # protected:  (we are all consenting adults here)

    def Create(self, iTableSize) -> "bool": ...
    def Destroy(self) -> None: ...

    def GetSlotIndex(self, iKeyToConvert) -> "long": ...


#=============================================================================
# End of Class : CHashTable
#=============================================================================

# #endif //__C_HASH_TABLE_H__

#*****************************************************************************
#
# End of File : CHashTable.h
#
#*****************************************************************************
