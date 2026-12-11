# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CWorldEntity_RwInstanceEx.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CWorldEntity_RwInstanceEx.cpp` (125 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CWorldEntity_RpInstanceEx.cpp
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

from CWorldEntity import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

RwUInt32 CWorldEntity.m_iRwInstanceExPlugInOffset = 0


#-----------------------------------------------------------------------------
# Name			: RwInstanceExPlugInAttach
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RwInstanceExPlugInAttach(self) -> "RwBool":
    m_iRwInstanceExPlugInOffset = RpWorldRegisterPlugin( len( SRwInstanceEx ), MAKECHUNKID( rwVENDORID_CRITERIONRM, rwID_WORLD_EDITOR_PLUG_IN_ID ), CWorldEntity.RwInstanceExPlugInConstructor, None, CWorldEntity.RwInstanceExPlugInCopier )

    return True


#-----------------------------------------------------------------------------
# Name			: RwInstanceExPlugInConstructor
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RwInstanceExPlugInConstructor(self, pWorld, iOffsetInObject, iSizeInObject) -> None:
    NTL_FUNCTION( "RwInstanceExPlugInConstructor" )

    pPlugInData = GetPlugInDataFromRpWorld( pWorld )
    pPlugInData.SetEntity( None )

    NTL_RETURN( pPlugInData )


#-----------------------------------------------------------------------------
# Name			: RwInstanceExPlugInCopier
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RwInstanceExPlugInCopier(self, pDstRpWorld, pSrcRpWorld, iOffsetInObject, iSizeInObject) -> None:
    NTL_FUNCTION( "RwInstanceExPlugInCopier" )

    pSrcPlugInData = GetPlugInDataFromRpWorld( pSrcRpWorld )

    SetPlugInDataToRpWorld( pDstRpWorld, pSrcPlugInData )

    NTL_RETURN( GetPlugInDataFromRpWorld( pDstRpWorld ) )


#-----------------------------------------------------------------------------
# Name			: SetPlugInData
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetPlugInData(self) -> "RwBool":
    SRwInstanceEx sRwInstanceEx( self )

    SetPlugInDataToRpWorld( GetRpWorld(), sRwInstanceEx )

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

    SetPlugInDataToRpWorld( GetRpWorld(), sRwInstanceEx )

    return True


#*****************************************************************************
#
# End of File : CWorldEntity_RpInstanceEx.cpp
#
#*****************************************************************************
