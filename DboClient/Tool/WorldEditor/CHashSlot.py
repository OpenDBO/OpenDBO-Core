# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CHashSlot.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CHashSlot.cpp` (191 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CHashSlot.cpp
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

from CHashSlot import *  # noqa: F403 (it is fine)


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

    return


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    tIterator = m_tList.begin()
    pNodeToDestroy: "SHashNode" = None

    while tIterator != m_tList.end():
        pNodeToDestroy = *tIterator
        del pNodeToDestroy

        tIterator += 1

    m_tList.clear()

    #	THashNodeList			tDummy;
    #	m_tList.swap( tDummy );

    return


#-----------------------------------------------------------------------------
# Name			: Insert
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Insert(self, iKeyToInsert, pDataToInsert) -> "bool":
    pNodeToInsert = SHashNode

    pNodeToInsert.iKey = iKeyToInsert
    pNodeToInsert.pData = pDataToInsert

    m_tList.push_back( pNodeToInsert )

    return True


#-----------------------------------------------------------------------------
# Name			: Remove
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Remove(self, iKeyToRemove) -> "bool":
    tIterator: "THashNodeListIterator" = None
    pNodeToRemove: "SHashNode" = None

    if GetIterator( iKeyToRemove, tIterator ) == False:
        return False

    pNodeToRemove = *tIterator
    m_tList.erase( tIterator )

    del pNodeToRemove

    return True


#-----------------------------------------------------------------------------
# Name			: GetIterator
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetIterator(self, iKeyToFind, ptIterator) -> "bool":
    tIterator = m_tList.begin()
    pNodeToDestroy: "SHashNode" = None

    while tIterator != m_tList.end():
        pNodeToDestroy = *tIterator

        if pNodeToDestroy.iKey == iKeyToFind:
            *ptIterator = tIterator

            return True

        tIterator += 1

    *ptIterator = m_tList.end()

    return False


#-----------------------------------------------------------------------------
# Name			: IsExist
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsExist(self, iKeyToFind) -> "bool":
    tIterator: "THashNodeListIterator" = None

    return GetIterator( iKeyToFind, tIterator )


#-----------------------------------------------------------------------------
# Name			: GetData
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetData(self, iKeyToFind) -> None:
    tIterator: "THashNodeListIterator" = None

    if GetIterator( iKeyToFind, tIterator ) == False:
        return None

    return (*tIterator).pData


#*****************************************************************************
#
# End of File : CHashSlot.cpp
#
#*****************************************************************************
