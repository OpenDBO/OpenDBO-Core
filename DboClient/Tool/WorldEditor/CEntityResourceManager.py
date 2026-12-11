# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityResourceManager.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityResourceManager.cpp` (231 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityResourceManager.cpp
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

from CEntityProperty import *  # noqa: F403 (it is fine)
from CAtomicEntityProperty import *  # noqa: F403 (it is fine)
from CClumpEntityProperty import *  # noqa: F403 (it is fine)
from CWorldEntityProperty import *  # noqa: F403 (it is fine)

from CEntityResource import *  # noqa: F403 (it is fine)
from CEditorApplication import *  # noqa: F403 (it is fine)

from CEntityResourceManager import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

CEntityResourceManager * CEntityResourceManager.m_pInstance = None


#-----------------------------------------------------------------------------
# Name			: CreateInstance
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateInstance(self) -> "RwBool":
    if m_pInstance == None:
        m_pInstance = NTL_NEW CEntityResourceManager

        if m_pInstance != None:
            return True

    return False


#-----------------------------------------------------------------------------
# Name			: DestroyInstance
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroyInstance(self) -> None:
    if m_pInstance != None:
        NTL_DELETE( m_pInstance )
        m_pInstance = None

    return


#-----------------------------------------------------------------------------
# Name			: GetInstance
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetInstance(self) -> "CEntityResourceManager":
    return m_pInstance


#-----------------------------------------------------------------------------
# Name			: CreateResource
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateResource(self, pProperty) -> "CEntityResource":
    Assert( pProperty != None )

    pResource = NTL_NEW( CEntityResource )
    Assert( pResource != None )

    if pResource.Create( pProperty ) == False:
        DestroyResource( pResource )

        return None

    return pResource


#-----------------------------------------------------------------------------
# Name			: CreateResource
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroyResource(self, ppResource) -> None:
    if ppResource == None:
        return

    pResource = *ppResource

    if ppResource == None:
        return

    NTL_DELETE( pResource )
    pResource = None

    return


#-----------------------------------------------------------------------------
# Name			: WorldImportPartitionBuildCB
# Desc			:
# Privilege	: global
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def WorldImportPartitionBuildCB(pBuildSector, pBuildStatus, pPartition, pData) -> "RwReal":
    pSectorCreateInfo = pData

    SectorSize: "RwV3d" = None

    SectorSize.x = pBuildSector.boundingBox.sup.x - pBuildSector.boundingBox.inf.x
    SectorSize.y = pBuildSector.boundingBox.sup.y - pBuildSector.boundingBox.inf.y
    SectorSize.z = pBuildSector.boundingBox.sup.z - pBuildSector.boundingBox.inf.z

    SectorDivision: "SLocation3DInt" = None

    SectorDivision.SetX( SectorSize.x / pSectorCreateInfo.GetSectorSize().x )
    SectorDivision.SetY( SectorSize.y / pSectorCreateInfo.GetSectorSize().y )
    SectorDivision.SetZ( SectorSize.z / pSectorCreateInfo.GetSectorSize().z )

    if SectorDivision.GetX() >= SectorDivision.GetZ():
        if SectorDivision.GetX() >= SectorDivision.GetY():
            pPartition.type = RP_SECTOR_TYPE_PLANE_X
            pPartition.value = (pBuildSector.boundingBox.sup.x - pBuildSector.boundingBox.inf.x) * 0.5 + pBuildSector.boundingBox.inf.x
        else:
            pPartition.type = RP_SECTOR_TYPE_PLANE_Y
            pPartition.value = (pBuildSector.boundingBox.sup.y - pBuildSector.boundingBox.inf.y) * 0.5 + pBuildSector.boundingBox.inf.y
    else:
        if SectorDivision.GetZ() >= SectorDivision.GetY():
            pPartition.type = RP_SECTOR_TYPE_PLANE_Z
            pPartition.value = (pBuildSector.boundingBox.sup.z - pBuildSector.boundingBox.inf.z) * 0.5 + pBuildSector.boundingBox.inf.z
        else:
            pPartition.type = RP_SECTOR_TYPE_PLANE_Y
            pPartition.value = (pBuildSector.boundingBox.sup.y - pBuildSector.boundingBox.inf.y) * 0.5 + pBuildSector.boundingBox.inf.y

    RtWorldImportSetPartitionStatistics( pBuildSector, pPartition )

    return 0.0


#-----------------------------------------------------------------------------
# Name			: WorldImportPartitionTerminateCB
# Desc			:
# Privilege	: global
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def WorldImportPartitionTerminateCB(pBuildSector, pBuildStatus, pData) -> "RwBool":
    pSectorCreateInfo = pData

    if ( pBuildSector.boundingBox.sup.x - pBuildSector.boundingBox.inf.x ) <= pSectorCreateInfo.GetSectorSize().x and ( pBuildSector.boundingBox.sup.y - pBuildSector.boundingBox.inf.y ) <= pSectorCreateInfo.GetSectorSize().y and ( pBuildSector.boundingBox.sup.z - pBuildSector.boundingBox.inf.z ) <= pSectorCreateInfo.GetSectorSize().z:
        return True

    return False


#*****************************************************************************
#
# End of File : CEntityResourceManager.cpp
#
#*****************************************************************************
