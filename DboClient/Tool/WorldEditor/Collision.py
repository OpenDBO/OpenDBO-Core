# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/Collision.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/Collision.cpp` (340 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : Collision.cpp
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

from CEntity import *  # noqa: F403 (it is fine)
from CWorldEntity import *  # noqa: F403 (it is fine)

from CEntityCubeContainer import *  # noqa: F403 (it is fine)
from CEntityFactory import *  # noqa: F403 (it is fine)

from CAtomicEntity import *  # noqa: F403 (it is fine)

from CEntityCollision import *  # noqa: F403 (it is fine)
from CEntityCollisionList import *  # noqa: F403 (it is fine)

from Collision import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Name			: GetLocationFromIntersection
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetLocationFromIntersection(pLocation, pIntersection) -> None:
    match pIntersection.type:
        case rpINTERSECTLINE:
            memcpy( pLocation, &(pIntersection.t.line.start), len( RwV3d ) )

            break

        case rpINTERSECTPOINT:
            memcpy( pLocation, &(pIntersection.t.point), len( RwV3d ) )

            break

        case rpINTERSECTSPHERE:
            memcpy( pLocation, &(pIntersection.t.sphere.center), len( RwV3d ) )

            break

        case rpINTERSECTBOX:
            sCenter: "RwV3d" = None

            sCenter.x = (pIntersection.t.box.inf.x + pIntersection.t.box.sup.x) * 0.5
            sCenter.y = (pIntersection.t.box.inf.y + pIntersection.t.box.sup.y) * 0.5
            sCenter.z = (pIntersection.t.box.inf.z + pIntersection.t.box.sup.z) * 0.5

            memcpy( pLocation, sCenter, len( RwV3d ) )

            break

    return


#-----------------------------------------------------------------------------
# Name			: CreateByPickTerrain
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateByPickTerrain(self, pScreenPos) -> "RwBool":
    m_pCondition = NTL_NEW CCollisionDetectionConditon
    Assert( m_pCondition != None )

    m_pCondition.SetUseScreenPos( True )
    m_pCondition.SetScreenPos( pScreenPos )
    m_pCondition.SetTerrainDetectionLevel( E_COLLISION_DETECTION_LEVEL_MESH )
    m_pCondition.SetObjectDetectionLevel( E_COLLISION_DETECTION_LEVEL_NONE )
    m_pCondition.SetHelperDetectionLevel( E_COLLISION_DETECTION_LEVEL_NONE )

    m_pResultList = NTL_NEW CEntityCollisionList
    m_pResultList.Create()

    SetRpAtomic( None )

    return True


#-----------------------------------------------------------------------------
# Name			: CreateByPickObject
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateByPickObject(self, pScreenPos) -> "RwBool":
    m_pCondition = NTL_NEW CCollisionDetectionConditon
    Assert( m_pCondition != None )

    m_pCondition.SetUseScreenPos( True )
    m_pCondition.SetScreenPos( pScreenPos )
    m_pCondition.SetTerrainDetectionLevel( E_COLLISION_DETECTION_LEVEL_NONE )
    m_pCondition.SetObjectDetectionLevel( E_COLLISION_DETECTION_LEVEL_MESH )
    m_pCondition.SetHelperDetectionLevel( E_COLLISION_DETECTION_LEVEL_NONE )

    m_pResultList = NTL_NEW CEntityCollisionList
    m_pResultList.Create()

    SetRpAtomic( None )

    return True


#-----------------------------------------------------------------------------
# Name			: CreateByDirectionalLight
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateByDirectionalLight(self, pLightLine, bForward) -> "RwBool":
    m_pCondition = NTL_NEW CCollisionDetectionConditon
    Assert( m_pCondition != None )

    sIntersection: "RpIntersection" = None
    sIntersection.type = rpINTERSECTLINE
    memcpy( &(sIntersection.t.line), pLightLine, len( RwLine ) )

    m_pCondition.SetUseScreenPos( False )
    m_pCondition.SetIntersection( sIntersection )

    if bForward != False:
        m_pCondition.SetTerrainDetectionLevel( E_COLLISION_DETECTION_LEVEL_MESH )
    else:
        m_pCondition.SetTerrainDetectionLevel( E_COLLISION_DETECTION_LEVEL_NONE )

    m_pCondition.SetObjectDetectionLevel( E_COLLISION_DETECTION_LEVEL_MESH )
    m_pCondition.SetHelperDetectionLevel( E_COLLISION_DETECTION_LEVEL_NONE )

    m_pResultList = NTL_NEW CEntityCollisionList
    m_pResultList.Create()

    SetRpAtomic( None )

    return True


#-----------------------------------------------------------------------------
# Name			: CreateByGetHeight
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateByGetHeight(self, pPosition) -> "RwBool":
    m_pCondition = NTL_NEW CCollisionDetectionConditon
    Assert( m_pCondition != None )

    sIntersection: "RpIntersection" = None
    sIntersection.type = rpINTERSECTLINE
    memcpy( &(sIntersection.t.line.start), pPosition, len( RwV3d ) )
    memcpy( &(sIntersection.t.line.end), pPosition, len( RwV3d ) )

    sIntersection.t.line.start.y = +500.0
    sIntersection.t.line.end.y = -500.0

    m_pCondition.SetUseScreenPos( False )
    m_pCondition.SetIntersection( sIntersection )

    m_pCondition.SetTerrainDetectionLevel( E_COLLISION_DETECTION_LEVEL_MESH )
    m_pCondition.SetObjectDetectionLevel( E_COLLISION_DETECTION_LEVEL_MESH )
    m_pCondition.SetHelperDetectionLevel( E_COLLISION_DETECTION_LEVEL_NONE )

    m_pResultList = NTL_NEW CEntityCollisionList
    m_pResultList.Create()

    SetRpAtomic( None )

    return True


#-----------------------------------------------------------------------------
# Name			: Initialize
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Initialize(self) -> None:
    m_pCondition = None
    m_pResultList = None

    SetRpAtomic( None )

    return


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    if m_pCondition != None:
        NTL_DELETE( m_pCondition )
        m_pCondition = None

    if m_pResultList != None:
        NTL_DELETE( m_pResultList )
        m_pResultList = None

    SetRpAtomic( None )

    return


#-----------------------------------------------------------------------------
# Name			: DetectAtomicInWorldCB
# Desc			: Detect Collision by Atomic in Clump
# Privilege	: global
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DetectAtomicInWorldCB(pRpIntersection, pRpSector, pRpAtomic, fDistance, pData) -> "RpAtomic":
    pAtomicEntity = CAtomicEntity(CAtomicEntity.GetPlugInDataFromRpAtomic( pRpAtomic ).GetEntity())

    if pAtomicEntity == None:
        return pRpAtomic

    pCollisionInfo = CCollisionDetectionInfo(pData)

    pAtomicEntity.DetectCollision( pCollisionInfo )

    return pRpAtomic


#-----------------------------------------------------------------------------
# Name			: DetectPositionInAtomicCB
# Desc			:
# Privilege	: global
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DetectPositionInAtomicCB(pIntersection, pCollisionTriangle, fDistance, pData) -> "RpCollisionTriangle":
    pCollisionInfo = CCollisionDetectionInfo(pData)

    if fDistance < 0.0 and fDistance > 1.0:
        return pCollisionTriangle

    pAtomicEntity = CAtomicEntity.GetPlugInDataFromRpAtomic( pCollisionInfo.GetRpAtomic() ).GetEntity()

    if pAtomicEntity == None:
        return pCollisionTriangle

    sNewResult: "CEntityCollision" = None
    sNewResult.SetEntity( pAtomicEntity )

    GetPositionInLine( &(pCollisionInfo.GetCondition().GetIntersection().t.line), fDistance, sNewResult.GetLocation().GetRwV3d() )

    sDistaceVector: "RwV3d" = None

    GetLocationFromIntersection( sDistaceVector, RpIntersection(pCollisionInfo.GetCondition().GetIntersection()) )

    RwV3dSubMacro( sDistaceVector, pAtomicEntity.GetPosition().GetLocation(), sDistaceVector )

    fDistance = RwV3dLength( sDistaceVector )

    sNewResult.SetDistance( fDistance )

    pCollisionInfo.GetResultList().Insert( sNewResult )

    return pCollisionTriangle


#*****************************************************************************
#
# End of File : Collision.cpp
#
#*****************************************************************************
