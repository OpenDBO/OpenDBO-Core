# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CHashSlot.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CHashSlot.h` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CHashSlot.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_HASH_SLOT_H__  (preprocessor? i barely know her)
__C_HASH_SLOT_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Slot
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Slot
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Header Slot
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Constant Slot
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Slot
#-----------------------------------------------------------------------------

@dataclass  # was a struct
class SHashNode:
    self.iKey: "long" = None
    self.pData: "void" = None


THashNodeList = list<SHashNode >
THashNodeListIterator = THashNodeList.iterator


#=============================================================================
# Name       : CHashSlot
# Desc       :
# Author     :
#=============================================================================

class CHashSlot:
    # protected:  (we are all consenting adults here)

    self.m_tList: "THashNodeList" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __init__(self, iKeyToInsert, pDataToInsert):
        Initialize()
        Insert( iKeyToInsert, pDataToInsert )
    def __del__(self):
        Destroy()

    # private:  (we are all consenting adults here)

    def __init__(self, rcFactory): ...
    self.operator = ( const CHashSlot & rcFactory )

    # public:  (we are all consenting adults here)

    def GetCount(self) -> "long":
        return long(m_tList.size())
    def IsEmpty(self) -> "bool":
        return m_tList.empty()

    def IsExist(self, iKeyToFind) -> "bool": ...
    def GetData(self, iKeyToFind) -> None: ...

    def Insert(self, iKeyToInsert, pDataToInsert) -> "bool": ...
    def Remove(self, iKeyToRemove) -> "bool": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...
    def Destroy(self) -> None: ...

    def GetIterator(self, iKeyToFind, ptIterator) -> "bool": ...



#=============================================================================
# End of Class : CHashSlot
#=============================================================================

# #endif //__C_HASH_SLOT_H__

#*****************************************************************************
#
# End of File : CHashSlot.h
#
#*****************************************************************************
