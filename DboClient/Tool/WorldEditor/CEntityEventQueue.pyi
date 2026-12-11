# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityEventQueue.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityEventQueue.h` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityEventQueue.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_ENTITY_EVENT_QUEUE_H__  (preprocessor? i barely know her)
__C_ENTITY_EVENT_QUEUE_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

CEntityEvent = object  # forward declaration (python: "what is a forward declaration")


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

TEntityEventList = list<CEntityEvent >
TEntityEventListIterator = TEntityEventList.iterator


#=============================================================================
# Name       : CEntityEventQueue
# Desc       :
# Author     :
#=============================================================================

class CEntityEventQueue:
    # protected:  (we are all consenting adults here)

    self.m_iCount: "RwUInt32" = None

    self.m_tList: "TEntityEventList" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()

    def __del__(self):
        Destroy()

    # private:  (we are all consenting adults here)

    def __init__(self, rcEntityEventQueue): ...

    self.operator = ( const CEntityEventQueue & rcEntityEventQueue )

    # public:  (we are all consenting adults here)

    def Update(self, fCurrenTime) -> "RwBool": ...

    def IsEmpty(self) -> "RwBool":
        return (not m_iCount)
    def GetCount(self) -> "RwUInt32":
        return m_iCount

    def Insert(self, pEventToInsert) -> "RwBool": ...

    #		virtual RwBool					ReportState( CLogMessageManager * pLogMessageManager, RwInt32 iTab = 0 );

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...
    def Destroy(self) -> None: ...



#=============================================================================
# End of Class : CEntityEventQueue
#=============================================================================

# #endif //__C_ENTITY_EVENT_QUEUE_H__

#*****************************************************************************
#
# End of File : CEntityEventQueue.h
#
#*****************************************************************************
