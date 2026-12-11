# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CSceneManager_Collision.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CSceneManager_Collision.cpp` (233 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CSceneManager_Collision.cpp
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

from CEntityCollision import *  # noqa: F403 (it is fine)
from CEntityCollisionList import *  # noqa: F403 (it is fine)
from Collision import *  # noqa: F403 (it is fine)

from CCameraEntity import *  # noqa: F403 (it is fine)
from CWorldEntity import *  # noqa: F403 (it is fine)
from CEntityContainer import *  # noqa: F403 (it is fine)
from CEntityFactory import *  # noqa: F403 (it is fine)

from CSceneManager import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Name			: DetectCollision
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DetectCollision(self, pCollisionInfo) -> "RwBool":
    CameraRay: "RwLine" = None

    if GetActiveCamera() == None:
        return False

    if pCollisionInfo.GetCondition().GetUseScreenPos() == True:
        GetActiveCamera().GetRay( RwV2d(pCollisionInfo.GetCondition().GetScreenPos()), CameraRay )

        pCollisionInfo.GetCondition().SetIntersection( rpINTERSECTLINE, CameraRay )

    return m_pWorldList.DetectCollision( pCollisionInfo )


#-----------------------------------------------------------------------------
# Name			: GetHeight
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetHeight(self, pLocation, bUseHeightMap) -> "RwBool":
    if m_pWorldList == None:
        return False

    SEntityContainerProperty sWorldListProperty( E_ENTITY_CONTAINER_TYPE_LIST, False )
    pWorldList = g_pEntityFactory.CreateEntityContainer( sWorldListProperty )
    iWorldCount = m_pWorldList.SearchByLocation( pLocation, pWorldList, E_ENTITY_TYPE_WORLD )

    if iWorldCount == 0:
        g_pEntityFactory.DestroyEntityContainer( pWorldList )

        return False

    pWorldEntity: "CWorldEntity" = None
    bDetected = False
    SLocation3D sResultPostion( *pLocation )
    sResultPostion.SetY( -RwRealMAXVAL )
    SLocation3D sTestPostion( *pLocation )

    for iWorldIndex in range(0, iWorldCount):
        pWorldEntity = CWorldEntity(pWorldList.GetAt( iWorldIndex ))
        Assert( pWorldEntity != None )
        Assert( pWorldEntity.GetType() == E_ENTITY_TYPE_WORLD )

        sTestPostion.SetY( pLocation.GetY() )

        if pWorldEntity.GetHeight( sTestPostion, bUseHeightMap ) != False:
            if sResultPostion.GetY() < sTestPostion.GetY():
                sResultPostion.SetY( sTestPostion.GetY() )

                bDetected = True

    g_pEntityFactory.DestroyEntityContainer( pWorldList )

    if bDetected != False:
        pLocation.SetY( sResultPostion.GetY() )

    return bDetected


#-----------------------------------------------------------------------------
# Name			: CreateHeightMap
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateHeightMap(self, fPrecision, bLoadFromFile) -> "RwBool":
    if m_pWorldList == None:
        return False

    pWorldEntity: "CWorldEntity" = None

    for iIndex in range(0, m_pWorldList.GetCount()):
        pWorldEntity = CWorldEntity(m_pWorldList.GetAt( iIndex ))
        Assert( pWorldEntity != None )
        Assert( pWorldEntity.GetType() == E_ENTITY_TYPE_WORLD )

        if pWorldEntity.CreateHeightMap( fPrecision, bLoadFromFile ) == False:
            return False

    return True


#-----------------------------------------------------------------------------
# Name			: Convert2DTo3D
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Convert2DTo3D(self, pLocation2D, pLocation3D) -> "RwBool":
    sCollisionInfo: "CCollisionDetectionInfo" = None

    sCollisionInfo.CreateByPickTerrain( pLocation2D )

    if g_pSceneManager.DetectCollision( sCollisionInfo ) == False:
        return Convert2DTo3DForce( pLocation2D, pLocation3D )

    pResultList = sCollisionInfo.GetResultList()
    pEntityCollision: "CEntityCollision" = None
    pEntity: "CEntity" = None

    while pResultList.IsEmpty() == False:
        pEntityCollision = pResultList.GetCollisionEntityByOrder( 0 )
        Assert( pEntityCollision != None )

        pResultList.Remove( pEntityCollision, False )

        pEntity = pEntityCollision.GetEntity()

        Assert( pEntity != None )

        if pEntity != None:
            pEntity = pEntity.GetParent()

        if pEntity != None:
            pLocation3D.Set( *(pEntityCollision.GetLocation()) )

            return True

    return Convert2DTo3DForce( pLocation2D, pLocation3D )


#-----------------------------------------------------------------------------
# Name			: Convert2DTo3DForce
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Convert2DTo3DForce(self, pLocation2D, pLocation3D) -> "RwBool":
    CameraRay: "RwLine" = None

    GetActiveCamera().GetRay( pLocation2D, CameraRay )

    pLocation3D.SetX( ( CameraRay.end.x * CameraRay.start.y - CameraRay.start.x * CameraRay.end.y ) / ( CameraRay.start.y - CameraRay.end.y ) )
    pLocation3D.SetY( 0.0 )
    pLocation3D.SetZ( ( CameraRay.end.z * CameraRay.start.y - CameraRay.start.z * CameraRay.end.y ) / ( CameraRay.start.y - CameraRay.end.y ) )

    return False


#*****************************************************************************
#
# End of File : CSceneManager_Collision.cpp
#
#*****************************************************************************
