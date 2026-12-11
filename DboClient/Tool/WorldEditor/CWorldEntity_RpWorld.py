# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CWorldEntity_RpWorld.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CWorldEntity_RpWorld.cpp` (269 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CWorldEntity.cpp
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

from CCameraEntity import *  # noqa: F403 (it is fine)

from CEntityFactory import *  # noqa: F403 (it is fine)
from CWorldSectorEntity import *  # noqa: F403 (it is fine)
from CSceneManager import *  # noqa: F403 (it is fine)

from CWorldEntity import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Name			: AddRpAtomic
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def AddRpAtomic(self, pAtomic) -> "RwBool":
    Assert( GetRpWorld() != None )
    Assert( pAtomic != None )

    return ( RpWorldAddAtomic( GetRpWorld(), pAtomic ) != None )


#-----------------------------------------------------------------------------
# Name			: RemoveRpAtomic
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RemoveRpAtomic(self, pAtomic) -> "RwBool":
    Assert( GetRpWorld() != None )
    Assert( pAtomic != None )

    return ( RpWorldRemoveAtomic( GetRpWorld(), pAtomic ) != None )


#-----------------------------------------------------------------------------
# Name			: AddRpClump
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def AddRpClump(self, pClump) -> "RwBool":
    Assert( GetRpWorld() != None )
    Assert( pClump != None )

    return ( RpWorldAddClump( GetRpWorld(), pClump ) != None )


#-----------------------------------------------------------------------------
# Name			: RemoveRpClump
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RemoveRpClump(self, pClump) -> "RwBool":
    Assert( GetRpWorld() != None )
    Assert( pClump != None )

    return ( RpWorldRemoveClump( GetRpWorld(), pClump ) != None )


#-----------------------------------------------------------------------------
# Name			: GetRpClump
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetRpClump(self, iClumpIndex) -> "RpClump":
    Assert( GetRpWorld() != None )
    Assert( iClumpIndex >= 0 )
    Assert( RpWorldGetNumClumps( GetRpWorld() ) < iClumpIndex )

    pLink = GetLinkFromLinkedList( &(GetRpWorld().clumpList), iClumpIndex )
    if pLink == None:
        return None

    return GetClumpFromLink( pLink )


#-----------------------------------------------------------------------------
# Name			: GetRpClumpCount
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetRpClumpCount(self) -> "RwInt32":
    Assert( GetRpWorld() != None )

    return RpWorldGetNumClumps( GetRpWorld() )


#-----------------------------------------------------------------------------
# Name			: AddRpLight
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def AddRpLight(self, pRpLight) -> "RwBool":
    Assert( GetRpWorld() != None )
    Assert( pRpLight != None )

    return ( RpWorldAddLight( GetRpWorld(), pRpLight ) != None )


#-----------------------------------------------------------------------------
# Name			: RemoveRpLight
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RemoveRpLight(self, pRpLight) -> "RwBool":
    Assert( GetRpWorld() != None )
    Assert( pRpLight != None )

    return ( RpWorldRemoveLight( GetRpWorld(), pRpLight ) != None )


#-----------------------------------------------------------------------------
# Name			: AddRwCamera
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def AddRwCamera(self, pRwCamera) -> "RwBool":
    Assert( GetRpWorld() != None )
    Assert( pRwCamera != None )

    return ( RpWorldAddCamera( GetRpWorld(), pRwCamera ) != None )


#-----------------------------------------------------------------------------
# Name			: RemoveRwCamera
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RemoveRwCamera(self, pRwCamera) -> "RwBool":
    Assert( GetRpWorld() != None )
    Assert( pRwCamera != None )

    return ( RpWorldRemoveCamera( GetRpWorld(), pRwCamera ) != None )


#-----------------------------------------------------------------------------
# Name			: GetBBox
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetBBox(self) -> "RwBBox":
    if GetRpWorld() == None:
        return None

    return RpWorldGetBBox( GetRpWorld() )


#-----------------------------------------------------------------------------
# Name			: RenderWorldSector
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

@dataclass  # was a struct
class SRenderWorldSectorParam:
    self.pCameraEntity: "CCameraEntity" = None
    self.bResult: "RwBool" = None

def RenderWorldSectorCallBack(pWorldSector, pData) -> "RpWorldSector":
    pParam = SRenderWorldSectorParam(pData)
    pRwInstanceEx = CWorldSectorEntity.GetPlugInDataFromRpWorldSector( pWorldSector )
    pWorldSectorEntity = pRwInstanceEx.GetEntity()

    if pWorldSectorEntity != None and pWorldSectorEntity.RenderFrame( pParam.pCameraEntity ) == False:
        pParam.bResult = False

        return None

    return pWorldSector

def RenderWorldSector(self, pCameraEntity) -> "RwBool":
    # the sectors in the frustum of the camera, through RenderWare: the offset of its camera data in the
    # camera is its own (the editor read it at sizeof(RwCamera) + 4, which is wrong on x64)
    pCamera = (pCameraEntity.GetRwInstance())
    sParam = [ pCameraEntity, True ]

    RwCameraForAllSectorsInFrustum( pCamera, RenderWorldSectorCallBack, sParam )

    return sParam.bResult


#*****************************************************************************
#
# End of File : CWorldEntity_RpWorld.cpp
#
#*****************************************************************************
