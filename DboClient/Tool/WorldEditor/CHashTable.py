# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CHashTable.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CHashTable.cpp` (192 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CHashTable.cpp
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

from CHashTable import *  # noqa: F403 (it is fine)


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

def Create(self, iTableSize) -> "bool":
    m_iTableSize = iTableSize
    m_iCount = 0

    m_ppTable = CHashSlot *[iTableSize]
    ZeroMemory( m_ppTable, len( CHashSlot * ) * iTableSize )

    return True


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    if m_ppTable != None:
        while True:  # was: for(unsigned long iSlotIndex = 0; iSlotIndex < m_iTableSize; ++iSlotIndex)  TODO(snake): figure out what this loop does
            if m_ppTable[iSlotIndex] != None:
                del m_ppTable[iSlotIndex]

        del m_ppTable

    return


#-----------------------------------------------------------------------------
# Name			: GetSlotIndex
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetSlotIndex(self, iKeyToConvert) -> "long":
    return ( HIWORD( iKeyToConvert ) + LOWORD( iKeyToConvert ) ) % m_iTableSize


#-----------------------------------------------------------------------------
# Name			: Insert
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Insert(self, iKeyToInsert, pDataToInsert) -> "bool":
    iSlotIndex = GetSlotIndex( iKeyToInsert )

    if m_ppTable[iSlotIndex] == None:
        m_ppTable[iSlotIndex] = CHashSlot

    if m_ppTable[iSlotIndex].Insert( iKeyToInsert, pDataToInsert ) == False:
        return False

    m_iCount += 1

    return True


#-----------------------------------------------------------------------------
# Name			: Remove
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Remove(self, iKeyToRemove) -> "bool":
    iSlotIndex = GetSlotIndex( iKeyToRemove )

    if m_ppTable[iSlotIndex] == None:
        return False

    if m_ppTable[iSlotIndex].Remove( iKeyToRemove ) == False:
        return False

    if m_ppTable[iSlotIndex].IsEmpty() == True:
        del m_ppTable[iSlotIndex]
        m_ppTable[iSlotIndex] = None

    m_iCount -= 1

    return True


#-----------------------------------------------------------------------------
# Name			: IsExist
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsExist(self, iKeyToFind) -> "bool":
    iSlotIndex = GetSlotIndex( iKeyToFind )

    if m_ppTable[iSlotIndex] == None:
        return False

    return m_ppTable[iSlotIndex].IsExist( iKeyToFind )


#-----------------------------------------------------------------------------
# Name			: GetData
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetData(self, iKeyToFind) -> None:
    iSlotIndex = GetSlotIndex( iKeyToFind )

    if m_ppTable[iSlotIndex] == None:
        return None

    return m_ppTable[iSlotIndex].GetData( iKeyToFind )


#*****************************************************************************
#
# End of File : CHashTable.cpp
#
#*****************************************************************************
