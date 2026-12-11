# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CAtomicEntity_RwInstanceEx.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CAtomicEntity_RwInstanceEx.cpp` (125 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CAtomicEntity_RpAtomic.cpp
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

from CAtomicEntity import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

RwUInt32 CAtomicEntity.m_iRwInstanceExPlugInOffset = 0


#-----------------------------------------------------------------------------
# Name			: RwInstanceExPlugInAttach
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RwInstanceExPlugInAttach(self) -> "RwBool":
    m_iRwInstanceExPlugInOffset = RpAtomicRegisterPlugin( len( SRwInstanceEx ), MAKECHUNKID( rwVENDORID_CRITERIONRM, rwID_WORLD_EDITOR_PLUG_IN_ID ), CAtomicEntity.RwInstanceExPlugInConstructor, None, CAtomicEntity.RwInstanceExPlugInCopier )

    return True


#-----------------------------------------------------------------------------
# Name			: RwInstanceExPlugInConstructor
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RwInstanceExPlugInConstructor(self, pAtomic, iOffsetInObject, iSizeInObject) -> None:
    NTL_FUNCTION( "RwInstanceExPlugInConstructor" )

    pPlugInData = GetPlugInDataFromRpAtomic( pAtomic )
    pPlugInData.SetEntity( None )

    NTL_RETURN( pPlugInData )


#-----------------------------------------------------------------------------
# Name			: RwInstanceExPlugInCopier
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RwInstanceExPlugInCopier(self, pDstRpAtomic, pSrcRpAtomic, iOffsetInObject, iSizeInObject) -> None:
    NTL_FUNCTION( "RwInstanceExPlugInCopier" )

    pSrcPlugInData = GetPlugInDataFromRpAtomic( pSrcRpAtomic )

    SetPlugInDataToRpAtomic( pDstRpAtomic, pSrcPlugInData )

    NTL_RETURN( GetPlugInDataFromRpAtomic( pDstRpAtomic ) )


#-----------------------------------------------------------------------------
# Name			: SetPlugInData
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetPlugInData(self) -> "RwBool":
    SRwInstanceEx sRwInstanceEx( self )

    SetPlugInDataToRpAtomic( GetRpAtomic(), sRwInstanceEx )

    return True


#-----------------------------------------------------------------------------
# Name			: ResetPlugInData
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ResetPlugInData(self) -> "RwBool":
    SRwInstanceEx sRwInstanceEx( None )

    SetPlugInDataToRpAtomic( GetRpAtomic(), sRwInstanceEx )

    return True


#*****************************************************************************
#
# End of File : CAtomicEntity_RpInstanceEx.cpp
#
#*****************************************************************************
