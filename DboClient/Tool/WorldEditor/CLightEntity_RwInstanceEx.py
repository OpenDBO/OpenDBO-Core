# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CLightEntity_RwInstanceEx.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CLightEntity_RwInstanceEx.cpp` (125 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CLightEntity_RpLight.cpp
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

from CLightEntity import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

RwUInt32 CLightEntity.m_iRwInstanceExPlugInOffset = 0


#-----------------------------------------------------------------------------
# Name			: RwInstanceExPlugInAttach
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RwInstanceExPlugInAttach(self) -> "RwBool":
    m_iRwInstanceExPlugInOffset = RpLightRegisterPlugin( len( SRwInstanceEx ), MAKECHUNKID( rwVENDORID_CRITERIONRM, rwID_WORLD_EDITOR_PLUG_IN_ID ), CLightEntity.RwInstanceExPlugInConstructor, None, CLightEntity.RwInstanceExPlugInCopier )

    return True


#-----------------------------------------------------------------------------
# Name			: RwInstanceExPlugInConstructor
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RwInstanceExPlugInConstructor(self, pLight, iOffsetInObject, iSizeInObject) -> None:
    NTL_FUNCTION( "RwInstanceExPlugInConstructor" )

    pPlugInData = GetPlugInDataFromRpLight( pLight )
    pPlugInData.SetEntity( None )

    NTL_RETURN( pPlugInData )


#-----------------------------------------------------------------------------
# Name			: RwInstanceExPlugInCopier
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RwInstanceExPlugInCopier(self, pDstRpLight, pSrcRpLight, iOffsetInObject, iSizeInObject) -> None:
    NTL_FUNCTION( "RwInstanceExPlugInCopier" )

    pSrcPlugInData = GetPlugInDataFromRpLight( pSrcRpLight )

    SetPlugInDataToRpLight( pDstRpLight, pSrcPlugInData )

    NTL_RETURN( GetPlugInDataFromRpLight( pDstRpLight ) )


#-----------------------------------------------------------------------------
# Name			: SetPlugInData
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetPlugInData(self) -> "RwBool":
    SRwInstanceEx sRwInstanceEx( self )

    SetPlugInDataToRpLight( GetRpLight(), sRwInstanceEx )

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

    SetPlugInDataToRpLight( GetRpLight(), sRwInstanceEx )

    return True


#*****************************************************************************
#
# End of File : CLightEntity_RpInstanceEx.cpp
#
#*****************************************************************************
