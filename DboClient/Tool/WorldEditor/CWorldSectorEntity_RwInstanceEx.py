# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CWorldSectorEntity_RwInstanceEx.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CWorldSectorEntity_RwInstanceEx.cpp` (125 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CWorldSectorEntity_RpInstanceEx.cpp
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

from CWorldSectorEntity import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

RwUInt32 CWorldSectorEntity.m_iRwInstanceExPlugInOffset = 0


#-----------------------------------------------------------------------------
# Name			: RwInstanceExPlugInAttach
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RwInstanceExPlugInAttach(self) -> "RwBool":
    m_iRwInstanceExPlugInOffset = RpWorldSectorRegisterPlugin( len( SRwInstanceEx ), MAKECHUNKID( rwVENDORID_CRITERIONRM, rwID_WORLD_EDITOR_PLUG_IN_ID ), CWorldSectorEntity.RwInstanceExPlugInConstructor, None, CWorldSectorEntity.RwInstanceExPlugInCopier )

    return True


#-----------------------------------------------------------------------------
# Name			: RwInstanceExPlugInConstructor
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RwInstanceExPlugInConstructor(self, pWorldSector, iOffsetInObject, iSizeInObject) -> None:
    NTL_FUNCTION( "RpWorldSectorExPlugInConstructor" )

    pPlugInData = GetPlugInDataFromRpWorldSector( pWorldSector )
    pPlugInData.SetEntity( None )

    NTL_RETURN( pPlugInData )


#-----------------------------------------------------------------------------
# Name			: RwInstanceExPlugInCopier
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RwInstanceExPlugInCopier(self, pDstRpWorldSector, pSrcRpWorldSector, iOffsetInObject, iSizeInObject) -> None:
    NTL_FUNCTION( "RpWorldSectorExPlugInCopier" )

    pSrcPlugInData = GetPlugInDataFromRpWorldSector( pSrcRpWorldSector )

    SetPlugInDataToRpWorldSector( pDstRpWorldSector, pSrcPlugInData )

    NTL_RETURN( GetPlugInDataFromRpWorldSector( pDstRpWorldSector ) )


#-----------------------------------------------------------------------------
# Name			: SetPlugInData
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetPlugInData(self) -> "RwBool":
    SRwInstanceEx sRwInstanceEx( self )

    SetPlugInDataToRpWorldSector( GetRpWorldSector(), sRwInstanceEx )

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

    SetPlugInDataToRpWorldSector( GetRpWorldSector(), sRwInstanceEx )

    return True


#*****************************************************************************
#
# End of File : CWorldSectorEntity_RpInstanceEx.cpp
#
#*****************************************************************************
