# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityEvent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityEvent.h` (106 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityEvent.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_ENTITY_EVENT_H__  (preprocessor? i barely know her)
__C_ENTITY_EVENT_H__ = True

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

#=============================================================================
# Name       : CEntityEvent
# Desc       :
# Author     :
#=============================================================================

class CEntityEvent:
    # protected:  (we are all consenting adults here)

    self.m_eType: "EEntityEventType" = None

    self.m_iUniqueID: "RwUInt32" = None

    self.m_bLoop: "RwBool" = None
    self.m_bActive: "RwBool" = None

    self.m_iNodeCount: "RwUInt32" = None
    self.m_pNodes: "SEntityEventNode" = None

    self.m_pData: "void" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()

    def __del__(self):
        Destroy()

    # private:  (we are all consenting adults here)

    def __init__(self, rEntityEvent): ...

    self.operator = ( const CEntityEvent & rEntityEvent )

    # public:  (we are all consenting adults here)

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def CreateFadeInOut(self, iUniqueID, fValue, fBeginTime, fInTime, fKeepTime, fOutTime) -> "RwBool": ...

    def GetType(self) -> "EEntityEventType":
        return m_eType

    def IsBegin(self, fCurrenTime) -> "RwBool": ...
    def IsEnd(self, fCurrenTime) -> "RwBool": ...

    def IsLoop(self) -> "RwBool":
        return m_bLoop

    def IsActive(self) -> "RwBool":
        return m_bActive
    def Activate(self, bActive) -> None:
        m_bActive = bActive

    def Update(self, fCurrenTime) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...



#=============================================================================
# End of Class : CEntityEvent
#=============================================================================

# #endif //__C_ENTITY_EVENT_H__

#*****************************************************************************
#
# End of File : CEntityEvent.h
#
#*****************************************************************************
