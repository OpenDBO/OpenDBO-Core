# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityEventQueue.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityEventQueue.cpp` (131 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityEventQueue.cpp
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from StdAfx import *  # noqa: F403 (it is fine)

from CEntityEvent import *  # noqa: F403 (it is fine)

from CEntityEventQueue import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Name			: Initialize
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Initialize(self) -> None:
    m_tList.clear()

    m_iCount = 0


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    pEventToDestroyed: "CEntityEvent" = None
    tIterator = m_tList.begin()

    while tIterator != m_tList.end():
        pEventToDestroyed = *tIterator
        Assert( pEventToDestroyed != None )
        tIterator += 1

        NTL_DELETE( pEventToDestroyed )

    Initialize()

    return


#-----------------------------------------------------------------------------
# Name			: Insert
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Insert(self, pEventToInsert) -> "RwBool":
    Assert( pEventToInsert != None )

    m_tList.push_back( pEventToInsert )
    m_iCount += 1

    return True


#-----------------------------------------------------------------------------
# Name			: Update
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Update(self, fCurrenTime) -> "RwBool":
    pEvent: "CEntityEvent" = None

    tIterator = m_tList.begin()

    while tIterator != m_tList.end():
        pEvent = *tIterator

        pEvent.Update( fCurrenTime )

        if pEvent.IsEnd( fCurrenTime ) != False and pEvent.IsActive() == False:
            tIteratorToDestroy = tIterator += 1

            m_tList.erase( tIteratorToDestroy )
            m_iCount -= 1

            NTL_DELETE( pEvent )
        else:
            tIterator += 1

    return True


#*****************************************************************************
#
# End of File : CEntityEventQueue.cpp
#
#*****************************************************************************
