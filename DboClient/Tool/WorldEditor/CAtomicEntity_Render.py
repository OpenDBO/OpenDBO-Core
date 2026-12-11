# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CAtomicEntity_Render.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CAtomicEntity_Render.cpp` (725 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CAtomicEntity_Render.cpp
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

from Helper import *  # noqa: F403 (it is fine)

from CAtomicEntity import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

RwBool CAtomicEntity.m_bRenderSolidForTerrain = True
RwBool CAtomicEntity.m_bRenderWireFrameForTerrain = False
RwBool CAtomicEntity.m_bRenderBoundingForTerrain = False

RwBool CAtomicEntity.m_bRenderSolidForObject = True
RwBool CAtomicEntity.m_bRenderWireFrameForObject = False
RwBool CAtomicEntity.m_bRenderBoundingForObject = False

RwBool CAtomicEntity.m_bRenderSolidForSelectedTerrain = True
RwBool CAtomicEntity.m_bRenderWireFrameForSelectedTerrain = False
RwBool CAtomicEntity.m_bRenderBoundingForSelectedTerrain = True

RwBool CAtomicEntity.m_bRenderSolidForSelectedObject = True
RwBool CAtomicEntity.m_bRenderWireFrameForSelectedObject = False
RwBool CAtomicEntity.m_bRenderBoundingForSelectedObject = True

RwRGBA CAtomicEntity.m_WireFrameColorForTerrain = [ 0, 128, 128, 255 ]
RwRGBA CAtomicEntity.m_BoundingColorForTerrain = [ 0, 128, 0, 255 ]

RwRGBA CAtomicEntity.m_WireFrameColorForSelectedTerrain = [ 0, 255, 255, 255 ]
RwRGBA CAtomicEntity.m_BoundingColorForSelectedTerrain = [ 0, 255, 0, 255 ]

RwRGBA CAtomicEntity.m_WireFrameColorForObject = [ 128, 128, 0, 255 ]
RwRGBA CAtomicEntity.m_BoundingColorForObject = [ 128, 0, 0, 255 ]

RwRGBA CAtomicEntity.m_WireFrameColorForSelectedObject = [ 255, 255, 0, 255 ]
RwRGBA CAtomicEntity.m_BoundingColorForSelectedObject = [ 255, 0, 0, 255 ]


#-----------------------------------------------------------------------------
# Name			: CreateWireFrame
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateWireFrame(self) -> "RwBool":
    pAtomic = GetRpAtomic()

    if pAtomic == None:
        return False

    fOffset: "RwReal" = None

    if IsTerrain() != False:
        fOffset = 0.1
    else:
        fOffset = 0.0

    pGeometry = RpAtomicGetGeometry( pAtomic )
    if pGeometry == None:
        return False

    iPolygonCount = RpGeometryGetNumTriangles( pGeometry )
    if iPolygonCount == 0:
        return False

    iMorphTargetCount = RpGeometryGetNumMorphTargets( pGeometry )
    pMorphTarget: "RpMorphTarget" = None
    pVertexStart = None
    pVertexEnd = None
    fInterpolationPosition = 1.0
    fInverseInterpolationPosition = 0.0

    if iMorphTargetCount > 1:
        pInterpolation = RpAtomicGetInterpolator( pAtomic )
        RwInt32 iMorphTargetStart, iMorphTargetEnd

        fInterpolationPosition = RpInterpolatorGetValue( pInterpolation ) / RpInterpolatorGetScale( pInterpolation )
        fInverseInterpolationPosition = 1.0 - fInterpolationPosition

        iMorphTargetStart = RpInterpolatorGetStartMorphTarget( pInterpolation )
        iMorphTargetEnd = RpInterpolatorGetEndMorphTarget( pInterpolation )

        pMorphTarget = RpGeometryGetMorphTarget( pGeometry, iMorphTargetStart )
        pVertexStart = RpMorphTargetGetVertices( pMorphTarget )

        pMorphTarget = RpGeometryGetMorphTarget( pGeometry, iMorphTargetEnd )
        pVertexEnd = RpMorphTargetGetVertices( pMorphTarget )
    else:
        pMorphTarget = RpGeometryGetMorphTarget( pGeometry, 0 )
        pVertexStart = RpMorphTargetGetVertices( pMorphTarget )

    Assert( pMorphTarget != None )

    iTrangleCount = RpGeometryGetNumTriangles( pGeometry )
    pTriangles = RpGeometryGetTriangles( pGeometry )

    DestroyWireFrame()

    m_WireFrameRenderInfo.iVertexCount = iTrangleCount * 6
    m_WireFrameRenderInfo.pVertices = RwMalloc( m_WireFrameRenderInfo.iVertexCount * len( RwIm3DVertex ), rwID_NAOBJECT )
    Assert( m_WireFrameRenderInfo.pVertices != None )

    TempVector = [None] * 2  # was RwV3d[2]
    VertexIndex = [None] * 3  # was RwUInt16[3]
    Vertex = [None] * 3  # was RwV3d[3]

    m_BBox.inf.x = +RwRealMAXVAL
    m_BBox.inf.y = +RwRealMAXVAL
    m_BBox.inf.z = +RwRealMAXVAL
    m_BBox.sup.x = -RwRealMAXVAL
    m_BBox.sup.y = -RwRealMAXVAL
    m_BBox.sup.z = -RwRealMAXVAL

    for iTriangle in range(0, iTrangleCount):
        RpGeometryTriangleGetVertexIndices( pGeometry, pTriangles, VertexIndex[0], VertexIndex[1], VertexIndex[2] )

        if iMorphTargetCount > 1:
            for iIndex in range(0, 3):
                RwV3dScale( TempVector[0], pVertexStart[VertexIndex[iIndex]], fInverseInterpolationPosition )
                RwV3dScale( TempVector[1], pVertexEnd[VertexIndex[iIndex]], fInterpolationPosition )
                RwV3dAdd( Vertex[iIndex], TempVector[0], TempVector[1] )
        else:
            for iIndex in range(0, 3):
                Vertex[iIndex] = pVertexStart[VertexIndex[iIndex]]

        for iIndex in range(0, 6):
            iOffset = ((iIndex + 1) / 2) % 3

            if m_BBox.inf.x > Vertex[iOffset].x:
                m_BBox.inf.x = Vertex[iOffset].x

            if m_BBox.sup.x < Vertex[iOffset].x:
                m_BBox.sup.x = Vertex[iOffset].x

            if m_BBox.inf.y > Vertex[iOffset].y:
                m_BBox.inf.y = Vertex[iOffset].y

            if m_BBox.sup.y < Vertex[iOffset].y:
                m_BBox.sup.y = Vertex[iOffset].y

            if m_BBox.inf.z > Vertex[iOffset].z:
                m_BBox.inf.z = Vertex[iOffset].z

            if m_BBox.sup.z < Vertex[iOffset].z:
                m_BBox.sup.z = Vertex[iOffset].z

            RwIm3DVertexSetPos( m_WireFrameRenderInfo.pVertices[iTriangle * 6 + iIndex], Vertex[iOffset].x, Vertex[iOffset].y + fOffset, Vertex[iOffset].z )

            if IsTerrain() != False:
                RwIm3DVertexSetRGBA( m_WireFrameRenderInfo.pVertices[iTriangle * 6 + iIndex], m_WireFrameColorForTerrain.red, m_WireFrameColorForTerrain.green, m_WireFrameColorForTerrain.blue, m_WireFrameColorForTerrain.alpha )
            else:
                RwIm3DVertexSetRGBA( m_WireFrameRenderInfo.pVertices[iTriangle * 6 + iIndex], m_WireFrameColorForObject.red, m_WireFrameColorForObject.green, m_WireFrameColorForObject.blue, m_WireFrameColorForObject.alpha )

        pTriangles += 1

    # Create Bounding Info

    m_BoundingRenderInfo.iVertexCount = 8
    m_BoundingRenderInfo.pVertices = RwMalloc( m_WireFrameRenderInfo.iVertexCount * len( RwIm3DVertex ), rwID_NAOBJECT )
    Assert( m_BoundingRenderInfo.pVertices != None )

    for iVertex in range(0, 8):
        RwIm3DVertexSetPos( m_BoundingRenderInfo.pVertices[iVertex], iVertex & 1 ? m_BBox.sup.x : m_BBox.inf.x, iVertex & 2 ? m_BBox.sup.y : m_BBox.inf.y, iVertex & 4 ? m_BBox.sup.z : m_BBox.inf.z)

        if IsTerrain() != False:
            if IsSelected() != False:
                RwIm3DVertexSetRGBA( m_BoundingRenderInfo.pVertices[iVertex], m_BoundingColorForSelectedTerrain.red, m_BoundingColorForSelectedTerrain.green, m_BoundingColorForSelectedTerrain.blue, m_BoundingColorForSelectedTerrain.alpha )
            else:
                RwIm3DVertexSetRGBA( m_BoundingRenderInfo.pVertices[iVertex], m_BoundingColorForTerrain.red, m_BoundingColorForTerrain.green, m_BoundingColorForTerrain.blue, m_BoundingColorForTerrain.alpha )
        else:
            if IsSelected() != False:
                RwIm3DVertexSetRGBA( m_BoundingRenderInfo.pVertices[iVertex], m_BoundingColorForSelectedObject.red, m_BoundingColorForSelectedObject.green, m_BoundingColorForSelectedObject.blue, m_BoundingColorForSelectedObject.alpha )
            else:
                RwIm3DVertexSetRGBA( m_BoundingRenderInfo.pVertices[iVertex], m_BoundingColorForObject.red, m_BoundingColorForObject.green, m_BoundingColorForObject.blue, m_BoundingColorForObject.alpha )

    return True


#-----------------------------------------------------------------------------
# Name			: DestroyWireFrame
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroyWireFrame(self) -> None:
    if m_WireFrameRenderInfo.pVertices != None:
        RwFree( m_WireFrameRenderInfo.pVertices )

        m_WireFrameRenderInfo.pVertices = None

    m_WireFrameRenderInfo.iVertexCount = 0


    if m_BoundingRenderInfo.pVertices != None:
        RwFree( m_BoundingRenderInfo.pVertices )

        m_BoundingRenderInfo.pVertices = None

    m_BoundingRenderInfo.iVertexCount = 0

    return


#-----------------------------------------------------------------------------
# Name			: ApplyColorToWireFrame
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ApplyColorToWireFrame(self, pColor) -> "RwBool":
    if m_WireFrameRenderInfo.pVertices == None:
        return False

    for iIndex in range(0, m_WireFrameRenderInfo.iVertexCount):
        RwIm3DVertexSetRGBA( m_WireFrameRenderInfo.pVertices[iIndex], pColor.red, pColor.green, pColor.blue, pColor.alpha )

    return True


#-----------------------------------------------------------------------------
# Name			: ApplyColorToWireFrame
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ApplyColorToBounding(self, pColor) -> "RwBool":
    if m_BoundingRenderInfo.pVertices == None:
        return False

    for iIndex in range(0, m_BoundingRenderInfo.iVertexCount):
        RwIm3DVertexSetRGBA( m_BoundingRenderInfo.pVertices[iIndex], pColor.red, pColor.green, pColor.blue, pColor.alpha )

    return True


#-----------------------------------------------------------------------------
# Name			: RenderSolid
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

# RwRenderStateSet( rwRENDERSTATESHADEMODE, (void *)rwSHADEMODEGOURAUD );
#우디
def RenderSolid(self) -> "RwBool":
    #	InsertRenderManager();

    #	RwRenderStateSet( rwRENDERSTATETEXTUREADDRESS, (void *)rwTEXTUREADDRESSCLAMP );

    if IsTerrain() != False:
        Assert( GetParent() != None and GetParent().GetRwInstance() != None )

        m_pTie = NTL_NEW RpTie
        m_pTie.apAtom = GetRpAtomic()

        pParentEntity = GetParent()
        #		RpWorldSector *	pWorldSector = (RpWorldSector *)pParentEntity->GetRwInstance();

        Assert( pParentEntity != None )
        m_pTie.worldSector = RpWorldSector(pParentEntity.GetRwInstance())

        #		rwLinkListAddLLLink( &(m_pTie->worldSector->collAtomicsInWorldSector), &(m_pTie->lAtomicInWorldSector) );
        #		rwLinkListAddLLLink( &(m_pTie->apAtom->llWorldSectorsInAtomic), &(m_pTie->lWorldSectorInAtomic) );

        #		RwRenderStateSet( rwRENDERSTATEFOGENABLE, (void *)FALSE );
        RwRenderStateSet( rwRENDERSTATECULLMODE, rwCULLMODECULLBACK )

        RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTIONREF, (void *)0x80 )
        RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTION, rwALPHATESTFUNCTIONGREATEREQUAL )

        RpAtomicRender( GetRpAtomic() )

        #		RwRenderStateSet( rwRENDERSTATEFOGENABLE, (void *)TRUE );
        RwRenderStateSet( rwRENDERSTATECULLMODE, rwCULLMODECULLNONE )

        RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTIONREF, (void *)0xD0 )
        RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTION, rwALPHATESTFUNCTIONGREATEREQUAL )

        #		rwLinkListRemoveLLLink( &(m_pTie->lWorldSectorInAtomic) );
        #		rwLinkListRemoveLLLink( &(m_pTie->lAtomicInWorldSector) );

        NTL_DELETE( m_pTie )
        m_pTie = None
    else:
        if IsSky() != False:
            RwRenderStateSet( rwRENDERSTATECULLMODE, rwCULLMODECULLBACK )

            RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTIONREF, (void *)0x80 )
            RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTION, rwALPHATESTFUNCTIONALWAYS )

            RwD3D9SetRenderState( D3DRS_ZENABLE, False )

        if GetAtomicProperty().IsAntiFog() != False:
            RwRenderStateSet( rwRENDERSTATEFOGENABLE, False )

        RpAtomicRender( GetRpAtomic() )

        if GetAtomicProperty().IsAntiFog() != False:
            RwRenderStateSet( rwRENDERSTATEFOGENABLE, True )

        if GetParent().GetType() == E_ENTITY_TYPE_SKY:
            RwRenderStateSet( rwRENDERSTATECULLMODE, rwCULLMODECULLNONE )

            RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTIONREF, (void *)0xD0 )
            RwRenderStateSet( rwRENDERSTATEALPHATESTFUNCTION, rwALPHATESTFUNCTIONGREATEREQUAL )

            RwD3D9SetRenderState( D3DRS_ZENABLE, True )

    return True


#-----------------------------------------------------------------------------
# Name			: RenderWireFrame
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RenderWireFrame(self) -> "RwBool":
    if m_WireFrameRenderInfo.pVertices == None:
        return False

    RwRenderStateSet( rwRENDERSTATETEXTURERASTER, None )
    RwRenderStateSet( rwRENDERSTATEZTESTENABLE, True )
    RwRenderStateSet( rwRENDERSTATEZWRITEENABLE, True )

    iDispatchSize = 1024
    iRenderingCount = 0
    iRemainCount = m_WireFrameRenderInfo.iVertexCount
    pLocalTransform = RwFrameGetLTM( RpAtomicGetFrame( GetRpAtomic() ) )

    while iRemainCount > iDispatchSize:
        if RwIm3DTransform( m_WireFrameRenderInfo.pVertices[iRenderingCount], iDispatchSize, pLocalTransform, 0 ):
            RwIm3DRenderPrimitive( rwPRIMTYPELINELIST )

            RwIm3DEnd()

        iRemainCount -= iDispatchSize
        iRenderingCount += iDispatchSize

    if RwIm3DTransform( m_WireFrameRenderInfo.pVertices[iRenderingCount], iRemainCount, pLocalTransform, 0 ):
        RwIm3DRenderPrimitive( rwPRIMTYPELINELIST )

        RwIm3DEnd()


    return True


#-----------------------------------------------------------------------------
# Name			: RenderIndicator
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RenderIndicator(self) -> "RwBool":
    RenderInfo = [None] * 3  # was SImediateRenderInfo[3]
    iAxis: "RwUInt32" = None
    Size: "RwV2d" = None

    RwRenderStateSet( rwRENDERSTATETEXTURERASTER, None )
    RwRenderStateSet( rwRENDERSTATEZTESTENABLE, True )
    RwRenderStateSet( rwRENDERSTATEZWRITEENABLE, True )

    Size.x = 1.0
    Size.y = 4.0

    # Create

    for iAxis in range(0, 3):
        RenderInfo[iAxis].iVertexCount = 30
        RenderInfo[iAxis].pVertices = RwMalloc( RenderInfo[iAxis].iVertexCount * len( RwIm3DVertex ), rwID_NAOBJECT )

        CreateCone( RenderInfo[iAxis], Size, iAxis )

    SLocation3D Scale( *(GetParent().GetScale()) )

    Local: "RwMatrix" = None
    Global: "RwMatrix" = None
    Distance: "RwV3d" = None

    #	RwMatrix *		pMatrix = RwFrameGetLTM( RpAtomicGetFrame( GetRpAtomic() ) );

    RwMatrixRotate( Global, m_Up, GetParent().GetPosition().GetRotation().GetYaw(), rwCOMBINEREPLACE )
    RwMatrixRotate( Global, m_Left, GetParent().GetPosition().GetRotation().GetPitch(), rwCOMBINEPOSTCONCAT )
    RwMatrixRotate( Global, m_Front, GetParent().GetPosition().GetRotation().GetRoll(), rwCOMBINEPOSTCONCAT )
    RwMatrixTranslate( Global, GetParent().GetPosition().GetLocation().GetConstRwV3d(), rwCOMBINEPOSTCONCAT )

    # Upper

    Distance.x = 0.0
    Distance.y = Scale.GetY() * m_BBox.sup.y
    Distance.z = 0.0

    RwMatrixTranslate( Local, Distance, rwCOMBINEREPLACE )
    RwMatrixTransform( Local, Global, rwCOMBINEPOSTCONCAT )
    RenderCone( RenderInfo[1], Local )

    # Lower

    Distance.x = 0.0
    Distance.y = -Scale.GetY() * m_BBox.inf.y
    Distance.z = 0.0

    RwMatrixTranslate( Local, Distance, rwCOMBINEREPLACE )
    RwMatrixRotate( Local, AXIS_X, 180.0, rwCOMBINEPOSTCONCAT )
    RwMatrixTransform( Local, Global, rwCOMBINEPOSTCONCAT )
    RenderCone( RenderInfo[1], Local )

    # Left

    Distance.x = Scale.GetX() * m_BBox.sup.x
    Distance.y = 0.0
    Distance.z = 0.0

    RwMatrixTranslate( Local, Distance, rwCOMBINEREPLACE )
    RwMatrixTransform( Local, Global, rwCOMBINEPOSTCONCAT )

    RenderCone( RenderInfo[0], Local )

    # Right

    Distance.x = -Scale.GetX() * m_BBox.inf.x
    Distance.y = 0.0
    Distance.z = 0.0

    RwMatrixTranslate( Local, Distance, rwCOMBINEREPLACE )
    RwMatrixRotate( Local, AXIS_Z, 180.0, rwCOMBINEPOSTCONCAT )
    RwMatrixTransform( Local, Global, rwCOMBINEPOSTCONCAT )

    RenderCone( RenderInfo[0], Local )

    # Front

    Distance.x = 0.0
    Distance.y = 0.0
    Distance.z = Scale.GetZ() * m_BBox.sup.z

    RwMatrixTranslate( Local, Distance, rwCOMBINEREPLACE )
    RwMatrixTransform( Local, Global, rwCOMBINEPOSTCONCAT )

    RenderCone( RenderInfo[2], Local )

    # Back

    Distance.x = 0.0
    Distance.y = 0.0
    Distance.z = -Scale.GetZ() * m_BBox.inf.z

    RwMatrixTranslate( Local, Distance, rwCOMBINEREPLACE )
    RwMatrixRotate( Local, AXIS_Y, 180.0, rwCOMBINEPOSTCONCAT )
    RwMatrixTransform( Local, Global, rwCOMBINEPOSTCONCAT )

    RenderCone( RenderInfo[2], Local )

    # Destroy

    for iAxis in range(0, 3):
        RwFree( RenderInfo[iAxis].pVertices )

        RenderInfo[iAxis].pVertices = None

    return True


#-----------------------------------------------------------------------------
# Name			: Select
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Select(self) -> "RwUInt32":
    if m_bSelected == False:
        if IsTerrain() != False:
            ApplyColorToBounding( m_BoundingColorForSelectedTerrain )
            ApplyColorToWireFrame( m_WireFrameColorForSelectedTerrain )
        else:
            ApplyColorToBounding( m_BoundingColorForSelectedObject )
            ApplyColorToWireFrame( m_WireFrameColorForSelectedObject )

    return CEntity.Select()


#-----------------------------------------------------------------------------
# Name			: Unselect
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Unselect(self) -> "RwUInt32":
    if m_bSelected != False:
        if IsTerrain() != False:
            ApplyColorToBounding( m_BoundingColorForTerrain )
            ApplyColorToWireFrame( m_WireFrameColorForTerrain )
        else:
            ApplyColorToBounding( m_BoundingColorForObject )
            ApplyColorToWireFrame( m_WireFrameColorForObject )

    return CEntity.Unselect()


#-----------------------------------------------------------------------------
# Name			: RenderBounding
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RenderBounding(self) -> "RwBool":
    if m_BoundingRenderInfo.pVertices == None:
        return False

    RwRenderStateSet( rwRENDERSTATETEXTURERASTER, None )
    RwRenderStateSet( rwRENDERSTATEZTESTENABLE, True )
    RwRenderStateSet( rwRENDERSTATEZWRITEENABLE, True )

    pLocalTrasform = RwFrameGetLTM( RpAtomicGetFrame( GetRpAtomic() ) )

    static RwImVertexIndex INDICES[24] =
        0, 1, 1, 3, 3, 2, 2, 0, 4, 5, 5, 7,
        7, 6, 6, 4, 0, 4, 1, 5, 2, 6, 3, 7

    if RwIm3DTransform( m_BoundingRenderInfo.pVertices, 8, pLocalTrasform, rwIM3D_ALLOPAQUE ):
        RwIm3DRenderIndexedPrimitive( rwPRIMTYPELINELIST, INDICES, 24 )

        RwIm3DEnd()

    return True


#*****************************************************************************
#
# End of File : CAtomicEntity_Render.cpp
#
#*****************************************************************************
