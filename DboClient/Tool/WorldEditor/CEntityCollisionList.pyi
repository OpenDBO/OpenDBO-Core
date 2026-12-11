# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityCollisionList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityCollisionList.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityCollisionList.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_ENTITY_COLLISION_LIST_H__  (preprocessor? i barely know her)
__C_ENTITY_COLLISION_LIST_H__ = True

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

CEntityCollision = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

TEntityCollisionList = list<CEntityCollision >
TEntityCollisionListIterator = TEntityCollisionList.iterator


#=============================================================================
# Name       : CEntityCollisionList
# Desc       :
# Author     :
#=============================================================================

class CEntityCollisionList:
    # protected:  (we are all consenting adults here)

    self.m_tList: "TEntityCollisionList" = None
    self.m_iCount: "RwUInt32" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()

    def __del__(self):
        Destroy()

    # private:  (we are all consenting adults here)

    def __init__(self, rContainer): ...

    self.operator = ( const CEntityCollisionList & rContainer )

    # public:  (we are all consenting adults here)

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def IsEmpty(self) -> "RwBool":
        return ( ( m_iCount > 0 ) ? False : True )
    def GetCount(self) -> "RwUInt32":
        return m_iCount

    def GetCollisionEntityByOrder(self, iOrder, eTypeFilter=E_ENTITY_TYPE_FILTER_ALL) -> "CEntityCollision": ...

    def Insert(self, pEntityCollisionToInsert) -> "RwBool": ...
    def Remove(self, pEntityCollisionToRemove, bDelete=True) -> "RwBool": ...
    def RemoveAll(self, bDelete=True) -> None: ...
    def Replace(self, pEntityCollisionToRemove, pEntityCollisionToInsert, bDelete=True) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...


#=============================================================================
# End of Class : CEntityCollisionList
#=============================================================================

# #endif //__C_ENTITY_COLLISION_LIST_H__

#*****************************************************************************
#
# End of File : CEntityCollisionList.h
#
#*****************************************************************************
