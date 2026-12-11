# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CClumpEntity_RwInstanceEx.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CClumpEntity_RwInstanceEx.cpp` (125 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CClumpEntity_RpClump.cpp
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

from CClumpEntity import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

RwUInt32 CClumpEntity.m_iRwInstanceExPlugInOffset = 0


#-----------------------------------------------------------------------------
# Name			: RwInstanceExPlugInAttach
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RwInstanceExPlugInAttach(self) -> "RwBool":
    m_iRwInstanceExPlugInOffset = RpClumpRegisterPlugin( len( SRwInstanceEx ), MAKECHUNKID( rwVENDORID_CRITERIONRM, rwID_WORLD_EDITOR_PLUG_IN_ID ), CClumpEntity.RwInstanceExPlugInConstructor, None, CClumpEntity.RwInstanceExPlugInCopier )

    return True


#-----------------------------------------------------------------------------
# Name			: RwInstanceExPlugInConstructor
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RwInstanceExPlugInConstructor(self, pClump, iOffsetInObject, iSizeInObject) -> None:
    NTL_FUNCTION( "RwInstanceExPlugInConstructor" )

    pPlugInData = GetPlugInDataFromRpClump( pClump )
    pPlugInData.SetEntity( None )

    NTL_RETURN( pPlugInData )


#-----------------------------------------------------------------------------
# Name			: RwInstanceExPlugInCopier
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RwInstanceExPlugInCopier(self, pDstRpClump, pSrcRpClump, iOffsetInObject, iSizeInObject) -> None:
    NTL_FUNCTION( "RwInstanceExPlugInCopier" )

    pSrcPlugInData = GetPlugInDataFromRpClump( pSrcRpClump )

    SetPlugInDataToRpClump( pDstRpClump, pSrcPlugInData )

    NTL_RETURN( GetPlugInDataFromRpClump( pDstRpClump ) )


#-----------------------------------------------------------------------------
# Name			: SetPlugInData
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetPlugInData(self) -> "RwBool":
    SRwInstanceEx sRwInstanceEx( self )

    SetPlugInDataToRpClump( GetRpClump(), sRwInstanceEx )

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

    SetPlugInDataToRpClump( GetRpClump(), sRwInstanceEx )

    return True


#*****************************************************************************
#
# End of File : CClumpEntity_RpInstanceEx.cpp
#
#*****************************************************************************
