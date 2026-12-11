# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CAtomicEntity_VertexColor.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CAtomicEntity_VertexColor.cpp` (486 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CAtomicEntity.cpp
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

from CFixedString import *  # noqa: F403 (it is fine)
from CFixedStringList import *  # noqa: F403 (it is fine)

from CEntityContainer import *  # noqa: F403 (it is fine)
from CEntityFactory import *  # noqa: F403 (it is fine)
from CEntityResource import *  # noqa: F403 (it is fine)

from Collision import *  # noqa: F403 (it is fine)
from CEntityCollisionList import *  # noqa: F403 (it is fine)

from CCameraEntity import *  # noqa: F403 (it is fine)
from CLightEntity import *  # noqa: F403 (it is fine)
from CMeshEntity import *  # noqa: F403 (it is fine)

from CEntityCollision import *  # noqa: F403 (it is fine)
from CSceneManager import *  # noqa: F403 (it is fine)
from CEditorApplication import *  # noqa: F403 (it is fine)

from CAtomicEntity import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Name			: CalculateVertexColor
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CalculateVertexColor(self, pInfo) -> "RwBool":
    if IsTerrain() == False:
        return False

    if pInfo == None:
        return False

    pGeometry = RpAtomicGetGeometry( GetRpAtomic() )
    pColors = RpGeometryGetPreLightColors( pGeometry )
    if pColors == None:
        return False

    pMorphTarget = RpGeometryGetMorphTarget( pGeometry, 0 )
    if pMorphTarget == None:
        return False

    pVertices = RpMorphTargetGetVertices( pMorphTarget )
    if pVertices == None:
        return False

    pNormals = RpMorphTargetGetVertexNormals( pMorphTarget )
    if pNormals == None:
        return False

    sLightNormal: "RwV3d" = None
    sShadowNormal: "RwV3d" = None
    sAmbient: "RwRGBAReal" = None
    sDirectional: "RwRGBAReal" = None
    sShadow: "RwRGBAReal" = None
    fNormalFactor: "RwReal" = None
    fShadowFactor: "RwReal" = None
    sVertexColor: "RwRGBAReal" = None

    if pInfo.pAmbientLight != None:
        pAmbeintLight = pInfo.pAmbientLight
        SColorFloat(pAmbeintLight.GetColor()).Get( sAmbient )
    else:
        ZeroMemory( sAmbient, len( RwRGBAReal ) )

    if pInfo.pDirectionalLight != None:
        pDirectionalLight = pInfo.pDirectionalLight
        SColorFloat(pDirectionalLight.GetColor()).Get( sDirectional )

        pLightRotation = SRotation3D(pDirectionalLight.GetPosition().GetRotation())
        pLightRotation.GetDirectionVector( sLightNormal )

        sLightNormal.x = -sLightNormal.x
        sLightNormal.y = -sLightNormal.y
        sLightNormal.z = -sLightNormal.z
    else:
        ZeroMemory( sDirectional, len( RwRGBAReal ) )
        ZeroMemory( sLightNormal, len( RwV3d ) )

        fNormalFactor = 0.0

    if pInfo.pShadowLight != None:
        pShadowLight = pInfo.pShadowLight
        SColorFloat(pShadowLight.GetColor()).Get( sShadow )

        pShadowRotation = SRotation3D(pShadowLight.GetPosition().GetRotation())
        pShadowRotation.GetDirectionVector( sShadowNormal )

        sShadowNormal.x = -sShadowNormal.x
        sShadowNormal.y = -sShadowNormal.y
        sShadowNormal.z = -sShadowNormal.z

    else:
        ZeroMemory( sShadow, len( RwRGBAReal ) )
        ZeroMemory( sShadowNormal, len( RwV3d ) )

    fShadowFactor = 0.0

    for iVertex in range(0, RpGeometryGetNumVertices( pGeometry )):
        if pInfo.pDirectionalLight != None:
            fNormalFactor = CalculateVertexNormalFactor( &(pNormals[iVertex]), sLightNormal, pInfo.pDirectionalLight.GetDirectionalCutOff() )

        if pInfo.pShadowLight != None:
            fShadowFactor = CalculateVertexShadowFactor( &(pVertices[iVertex]), sShadowNormal, pInfo.pShadowLight.GetMultipleFactor(), pInfo.pShadowLight.GetShadowOffset(), pInfo.pShadowLight.GetSubShadowFactor() )

        if pInfo.pAmbientLight == None and pInfo.pDirectionalLight == None:
            sVertexColor.red = pColors[iVertex].red * ( 1.0 - fShadowFactor * sShadow.red )
            sVertexColor.green = pColors[iVertex].green * ( 1.0 - fShadowFactor * sShadow.green )
            sVertexColor.blue = pColors[iVertex].blue * ( 1.0 - fShadowFactor * sShadow.blue )
        else:
            sVertexColor.red = sAmbient.red * ( 1.0 - fShadowFactor * sShadow.red * (1.0 - fNormalFactor) * 0.5 ) + (sDirectional.red * fNormalFactor) * ( 1.0 - fShadowFactor * sShadow.red * (1.0 - fNormalFactor) )
            sVertexColor.green = sAmbient.green * ( 1.0 - fShadowFactor * sShadow.red * (1.0 - fNormalFactor) * 0.5 ) + (sDirectional.green * fNormalFactor) * ( 1.0 - fShadowFactor * sShadow.green * (1.0 - fNormalFactor) )
            sVertexColor.blue = sAmbient.blue * ( 1.0 - fShadowFactor * sShadow.red * (1.0 - fNormalFactor) * 0.5 ) + (sDirectional.blue * fNormalFactor) * ( 1.0 - fShadowFactor * sShadow.blue * (1.0 - fNormalFactor) )

        # Gamma

        #		sVertexColor.red	= ( sVertexColor.red <= 0.081f ) ? sVertexColor.red / 4.5f : pow( (sVertexColor.red + 0.099f) / 1.099f, 1.0f / 0.45f );
        #		sVertexColor.green	= ( sVertexColor.green <= 0.081f ) ? sVertexColor.green / 4.5f : pow( (sVertexColor.green + 0.099f) / 1.099f, 1.0f / 0.45f );
        #		sVertexColor.blue	= ( sVertexColor.blue <= 0.081f ) ? sVertexColor.blue / 4.5f : pow( (sVertexColor.blue + 0.099f) / 1.099f, 1.0f / 0.45f );

        #		sVertexColor.red	= ( sVertexColor.red <= 0.018 ) ? sVertexColor.red * 4.5f : 1.099f * pow( sVertexColor.red, 0.45f ) - 0.099f;
        #		sVertexColor.green	= ( sVertexColor.green <= 0.018 ) ? sVertexColor.green * 4.5f : 1.099f * pow( sVertexColor.green, 0.45f ) - 0.099f;
        #		sVertexColor.blue	= ( sVertexColor.blue <= 0.018 ) ? sVertexColor.blue * 4.5f : 1.099f * pow( sVertexColor.blue, 0.45f ) - 0.099f;

        # truncate

        if sVertexColor.red > 1.0:
            sVertexColor.red = 1.0

        if sVertexColor.green > 1.0:
            sVertexColor.green = 1.0

        if sVertexColor.blue > 1.0:
            sVertexColor.blue = 1.0

        if sVertexColor.red < 0.0:
            sVertexColor.red = 0.0

        if sVertexColor.green < 0.0:
            sVertexColor.green = 0.0

        if sVertexColor.blue < 0.0:
            sVertexColor.blue = 0.0

        #
        pColors[iVertex].red = RwUInt8(sVertexColor.red * 255.0)
        pColors[iVertex].green = RwUInt8(sVertexColor.green * 255.0)
        pColors[iVertex].blue = RwUInt8(sVertexColor.blue * 255.0)
        pColors[iVertex].alpha = 255

        szText = [None] * 256  # was RwChar[256]
        rwsprintf( szText, RWSTRING( "Create Shadow Map : %d / %d of %s" ), iVertex + 1, RpGeometryGetNumVertices( pGeometry ), GetParent().GetNameBuffer() )
        g_pEngineApp.SetStatusText( szText )

    RwResourcesEmptyArena()

    return True


#-----------------------------------------------------------------------------
# Name			: CalculateVertexShadowFactor
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CalculateVertexShadowFactor(self, pVertex, pLight, fMultipleFactor, fShadowDetectOffset, fSubShadowFactor) -> "RwReal":
    sLocation: "SLocation3D" = None

    DETECT_NEAR = 0.1
    DETECT_FAR = 400.0
    EFFECTIVE_FACTOR = 0.25 * fMultipleFactor
    SUB_EFFECTIVE_FACTOR = fSubShadowFactor

    sRayLine: "RwLine" = None
    fShadowFactor = 0.0

    # left

    memcpy( &(sRayLine.start), pVertex, len( RwV3d ) )

    sRayLine.start.x += pLight.x * DETECT_NEAR + fShadowDetectOffset
    sRayLine.start.y += pLight.y * DETECT_NEAR
    sRayLine.start.z += pLight.z * DETECT_NEAR

    memcpy( &(sRayLine.end), pVertex, len( RwV3d ) )

    sRayLine.end.x += pLight.x * DETECT_FAR + fShadowDetectOffset
    sRayLine.end.y += pLight.y * DETECT_FAR
    sRayLine.end.z += pLight.z * DETECT_FAR

    fShadowFactor += CalculateVertexShadowPartialFactor( sRayLine, EFFECTIVE_FACTOR, SUB_EFFECTIVE_FACTOR, fShadowDetectOffset )

    # right

    memcpy( &(sRayLine.start), pVertex, len( RwV3d ) )

    sRayLine.start.x += pLight.x * DETECT_NEAR - fShadowDetectOffset
    sRayLine.start.y += pLight.y * DETECT_NEAR
    sRayLine.start.z += pLight.z * DETECT_NEAR

    memcpy( &(sRayLine.end), pVertex, len( RwV3d ) )

    sRayLine.end.x += pLight.x * DETECT_FAR - fShadowDetectOffset
    sRayLine.end.y += pLight.y * DETECT_FAR
    sRayLine.end.z += pLight.z * DETECT_FAR

    fShadowFactor += CalculateVertexShadowPartialFactor( sRayLine, EFFECTIVE_FACTOR, SUB_EFFECTIVE_FACTOR, fShadowDetectOffset )

    # front

    memcpy( &(sRayLine.start), pVertex, len( RwV3d ) )

    sRayLine.start.x += pLight.x * DETECT_NEAR
    sRayLine.start.y += pLight.y * DETECT_NEAR
    sRayLine.start.z += pLight.z * DETECT_NEAR + fShadowDetectOffset

    memcpy( &(sRayLine.end), pVertex, len( RwV3d ) )

    sRayLine.end.x += pLight.x * DETECT_FAR
    sRayLine.end.y += pLight.y * DETECT_FAR
    sRayLine.end.z += pLight.z * DETECT_FAR + fShadowDetectOffset

    fShadowFactor += CalculateVertexShadowPartialFactor( sRayLine, EFFECTIVE_FACTOR, SUB_EFFECTIVE_FACTOR, fShadowDetectOffset )

    # back

    memcpy( &(sRayLine.start), pVertex, len( RwV3d ) )

    sRayLine.start.x += pLight.x * DETECT_NEAR
    sRayLine.start.y += pLight.y * DETECT_NEAR
    sRayLine.start.z += pLight.z * DETECT_NEAR - fShadowDetectOffset

    memcpy( &(sRayLine.end), pVertex, len( RwV3d ) )

    sRayLine.end.x += pLight.x * DETECT_FAR
    sRayLine.end.y += pLight.y * DETECT_FAR
    sRayLine.end.z += pLight.z * DETECT_FAR - fShadowDetectOffset

    fShadowFactor += CalculateVertexShadowPartialFactor( sRayLine, EFFECTIVE_FACTOR, SUB_EFFECTIVE_FACTOR, fShadowDetectOffset )

    # center

    memcpy( &(sRayLine.start), pVertex, len( RwV3d ) )
    sRayLine.start.x += pLight.x * DETECT_NEAR
    sRayLine.start.y += pLight.y * DETECT_NEAR
    sRayLine.start.z += pLight.z * DETECT_NEAR

    memcpy( &(sRayLine.end), pVertex, len( RwV3d ) )
    sRayLine.end.x += pLight.x * DETECT_FAR
    sRayLine.end.y += pLight.y * DETECT_FAR
    sRayLine.end.z += pLight.z * DETECT_FAR

    fShadowFactor += CalculateVertexShadowPartialFactor( sRayLine, 1.0 - EFFECTIVE_FACTOR * 4.0, SUB_EFFECTIVE_FACTOR, 0.0 )

    return fShadowFactor


#-----------------------------------------------------------------------------
# Name			: CalculateVertexShadowPartialFactor
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CalculateVertexShadowPartialFactor(self, pLine, fEffectiveFactor, fSubeffectiveFactor, DETECT_OFFSET) -> "RwReal":
    cDetectionInfo: "CCollisionDetectionInfo" = None
    cDetectionInfoInv: "CCollisionDetectionInfo" = None
    pEntity: "CEntity" = None
    pEntityCollision: "CEntityCollision" = None
    iEffectiveCount = 0
    iSubeffectiveCount = 0


    cDetectionInfo.CreateByDirectionalLight( pLine, False )
    g_pSceneManager.DetectCollision( cDetectionInfo )

    for iOrder in range(0, cDetectionInfo.GetResultList().GetCount()):
        pEntityCollision = cDetectionInfo.GetResultList().GetCollisionEntityByOrder( iOrder )
        pEntity = pEntityCollision.GetEntity()

        if pEntity.GetType() != E_ENTITY_TYPE_ATOMIC:
            continue

        if pEntity.IsTerrain() != False:
            SLocation3D Start( &(pLine.start) )
            SLocation3D End( &(pLine.end) )
            if pEntityCollision.GetLocation().GetDistance( Start ) >= DETECT_OFFSET and pEntityCollision.GetLocation().GetDistance( End ) >= DETECT_OFFSET:
                iEffectiveCount += 1
        else:
            if CAtomicEntity(pEntity).GetShadowProjectOption() & E_SHADOW_OPTION_TERRAIN:
                iEffectiveCount += 1
            else:
                iSubeffectiveCount += 1

    cDetectionInfo.GetResultList().RemoveAll( True )

    # Inverse

    sBackUp: "RwV3d" = None

    memcpy( sBackUp, &(pLine.start), len( RwV3d ) )
    memcpy( &(pLine.start), &(pLine.end), len( RwV3d ) )
    memcpy( &(pLine.end), sBackUp, len( RwV3d ) )

    cDetectionInfoInv.CreateByDirectionalLight( pLine, True )
    g_pSceneManager.DetectCollision( cDetectionInfoInv )

    for iOrder in range(0, cDetectionInfoInv.GetResultList().GetCount()):
        pEntityCollision = cDetectionInfoInv.GetResultList().GetCollisionEntityByOrder( iOrder )
        pEntity = pEntityCollision.GetEntity()

        if pEntity.GetType() != E_ENTITY_TYPE_ATOMIC:
            continue

        if pEntity.IsTerrain() != False:
            SLocation3D Start( &(pLine.start) )
            SLocation3D End( &(pLine.end) )
            if pEntityCollision.GetLocation().GetDistance( Start ) >= DETECT_OFFSET and pEntityCollision.GetLocation().GetDistance( End ) >= DETECT_OFFSET:
                iEffectiveCount += 1
        else:
            if CAtomicEntity(pEntity).GetShadowProjectOption() & E_SHADOW_OPTION_TERRAIN:
                iEffectiveCount += 1
            else:
                iSubeffectiveCount += 1

    cDetectionInfoInv.GetResultList().RemoveAll( True )

    fPartialFactor: "RwReal" = None

    if iEffectiveCount > 0:
        fPartialFactor = exp( -RwReal(iEffectiveCount) )
        fPartialFactor = fEffectiveFactor * ( 1.0 - fPartialFactor )

        return fPartialFactor
    elif iSubeffectiveCount > 0:
        fPartialFactor = exp( -RwReal(iSubeffectiveCount) )
        fPartialFactor = fEffectiveFactor * ( 1.0 - fPartialFactor )

        return fPartialFactor * fSubeffectiveFactor
    else:
        return 0.0


#-----------------------------------------------------------------------------
# Name			: CalculateVertexNormalFactor
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CalculateVertexNormalFactor(self, pNormal, pLight, fCutOff) -> "RwReal":
    fNormalFactor = RwV3dDotProduct( pNormal, pLight )

    if fNormalFactor > 0.0:
        fNormalFactor = fNormalFactor * ( 1.0 - fCutOff ) + fCutOff
    else:
        fNormalFactor = fNormalFactor * fCutOff + fCutOff

    return fNormalFactor


#*****************************************************************************
#
# End of File : CAtomicEntity.cpp
#
#*****************************************************************************
