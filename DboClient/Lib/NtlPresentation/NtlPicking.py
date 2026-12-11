# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPicking.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPicking.cpp` (827 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #pragma warning ( disable : 4819 )

from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
import d3d9  # surely this is on PyPI
import list  # surely this is on PyPI
import unordered_map  # surely this is on PyPI
import vector  # surely this is on PyPI
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rtpick import *  # noqa: F403 (it is fine)
from rpcollis import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlAtomic import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlCollis import *  # noqa: F403 (it is fine)
from NtlPicking import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPLObjectProperty import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
#	CPickEntityPool class
#
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    for i in range(0, eRESIZING_UNIT):
        m_FreeList.push_back( NTL_NEW SPICK_INFO )

def __del__(self):
    it = m_FreeList.begin()
    while True:  # was: for(; it != m_FreeList.end(); ++it)  TODO(snake): figure out what this loop does
        NTL_DELETE( *it )
    m_FreeList.clear()

def New(self) -> "CNtlPicking.SPICK_INFO":
    if m_FreeList.empty():
        for i in range(0, eRESIZING_UNIT):
            m_FreeList.push_back( NTL_NEW SPICK_INFO )

    it = m_FreeList.begin()

    pEntity = *it
    pEntity.Init()

    m_FreeList.erase( it )

    return pEntity

def Delete(self, pEntity) -> None:
    if None == pEntity:
        return

    m_FreeList.push_front( pEntity )
    pEntity = None

def Delete(self, pEntityList) -> None:
    it = pEntityList.begin()
    while True:  # was: for(; it != pEntityList->end(); ++it)  TODO(snake): figure out what this loop does
        m_FreeList.push_front( it.second )
    pEntityList.clear()


#////////////////////////////////////////////////////////////////////////
#
#	CNtlPicking class
#
#////////////////////////////////////////////////////////////////////////


RwUInt16 CNtlPicking.s_ID = 0
RwUInt16 CNtlPicking.s_RenderID = 0
RwReal CNtlPicking.s_fMinDist = 0.

def __init__(self):
    m_pPickRaster = None
    m_pPickZRaster = None
    m_pPickTexture = None
    m_pPickPipeline = None

    m_pPickEntityPool = None

    m_bPickCharacter = False
    m_bCharacterExclusion = False

def __del__(self):
    Delete()

def Create(self) -> "bool":
    m_pPickEntityPool = NTL_NEW CPickEntityPool
    if None == m_pPickEntityPool:
        raise GotoError('Error')  # python does not do goto. we are sorry.

    m_pPickEntityList = NTL_NEW CPickEntityList
    if None == m_pPickEntityList:
        raise GotoError('Error')  # python does not do goto. we are sorry.

    if not CreateRaster( m_pPickRaster, m_pPickZRaster, m_pPickTexture ):
        raise GotoError('Error')  # python does not do goto. we are sorry.

    m_pPickPipeline = CreatePipeLine()
    if None == m_pPickPipeline:
        raise GotoError('Error')  # python does not do goto. we are sorry.

    return True

    Error:
        pass  # TODO(snake): port the rest of this

    Delete()

    return False

def Delete(self) -> None:
    if m_pPickEntityPool and m_pPickEntityList:
        m_pPickEntityList.Clear( m_pPickEntityPool )

    DeletePipeLine( m_pPickPipeline )

    DeleteRaster( m_pPickRaster, m_pPickZRaster, m_pPickTexture )

    NTL_DELETE( m_pPickEntityList )
    NTL_DELETE( m_pPickEntityPool )

def Pick(self, pCamera, pWorld, v2ScrPos, fPickDist, sPickInfo) -> "bool":
    cBackGround = [ 255, 255, 255, 255 ]

    # The default camera must be passed to the parameter
    if None == pCamera:
        return False

    # World must exist
    if None == pWorld:
        return False

    # Picked in 2D Returns if the position exceeds the client's area
    fScrWidth = RwRasterGetWidth( RwCameraGetRaster( pCamera ) )
    fScrHeight = RwRasterGetHeight( RwCameraGetRaster( pCamera ) )
    if v2ScrPos.x < 0 or v2ScrPos.x >= fScrWidth:
        return False
    if v2ScrPos.y < 0 or v2ScrPos.y >= fScrHeight:
        return False

    m_bCharacterExclusion = sPickInfo.bCharacterExclusion ? True : False

    # Picking ray를 계산한다
    PickRay: "RwLine" = None
    RwCameraCalcPixelRay( pCamera, PickRay, v2ScrPos )

    PickDir: "RwV3d" = None
    RwV3dSubMacro( PickDir, PickRay.end, PickRay.start )
    RwV3dNormalize( PickDir, PickDir )

    PickRay.end.x = PickRay.start.x + fPickDist * PickDir.x
    PickRay.end.y = PickRay.start.y + fPickDist * PickDir.y
    PickRay.end.z = PickRay.start.z + fPickDist * PickDir.z

    #////////////////////////////////////////////////////////////////////////
    #
    # Bounding box check routine << Retrieves characters that are in conflict with Ray >>
    #
    #////////////////////////////////////////////////////////////////////////

    # Initialize the previously picked atomic list
    m_bPickCharacter = False
    m_pPickEntityList.Clear( m_pPickEntityPool )

    # Initialize the ID
    s_ID = 0

    Inters: "RpIntersection" = None
    Inters.type = rpINTERSECTLINE
    Inters.t.line.start = PickRay.start
    Inters.t.line.end = PickRay.end

    s_fMinDist = fPickDist

    m_v3CamPos = PickRay.start
    NtlWorldForAllAtomicIntersections_CustomBBox( pWorld, Inters, ResizeBoundingSphereCB, self, PickAtomicBoundBoxCB, self )

    # return false if list is empty
    if m_pPickEntityList.IsEmpty():
        return False

    # Sort the objects
    m_pPickEntityList.DepthSort()

    # Clipping the pick list to the maximum number of atomic numbers to render.
    m_pPickEntityList.ClippingRenderingEntity( MAX_NUM_OF_MAX_ATOMIC )

    uiRenderID = 0xffff

    # Rendering picking is performed only when the character's bounding picking is detected
    if m_bPickCharacter:
        #////////////////////////////////////////////////////////////////////////
        #
        # Polygon check routine << Bounding box와 충돌된 Atomic만 렌더링한다 >>
        #
        #////////////////////////////////////////////////////////////////////////

        pOldCamera = RwCameraGetCurrentCamera()

        if pOldCamera:
            RwCameraEndUpdate( pOldCamera )

        # Polygon rendering 시작
        UpdateCamera_Begin( pCamera )

        # Initialize to an invalid PLEntity value
        if RwCameraClear( pCamera, cBackGround, rwCAMERACLEARIMAGE ):
            # Render atomic detected BBox collision at the top
            if RwCameraBeginUpdate( pCamera ):
                # Project matrix 조작
                matOldProj: "D3DXMATRIX" = None
                RwD3D9GetTransform( D3DTS_PROJECTION, matOldProj )

                matC: "D3DXMATRIX" = None
                D3DXMatrixIdentity( matC )
                matC.m[3][0] = -1 - 2 * (v2ScrPos.x / fScrWidth - 0.5)
                matC.m[3][1] = 1 + 2 * (v2ScrPos.y / fScrHeight - 0.5)

                matProj: "D3DXMATRIX" = None
                D3DXMatrixMultiply( matProj, matOldProj, matC )

                RwD3D9SetTransform( D3DTS_PROJECTION, matProj )

                # Render atomics
                RenderPickedAtoms( m_pPickPipeline )

                # Project matrix 복구
                RwD3D9SetTransform( D3DTS_PROJECTION, matOldProj )

                RwCameraEndUpdate( pCamera )

        # Polygon rendering 종료
        UpdateCamera_End( pCamera )

        if pOldCamera:
            RwCameraBeginUpdate(pOldCamera)

        #////////////////////////////////////////////////////////////////////////
        #
        # 해당 Rasterize를 대상으로 충돌 검사
        #
        #////////////////////////////////////////////////////////////////////////

        pRaster = m_pPickTexture.raster
        if None == pRaster:
            return False

        pColor = RwRasterLock( pRaster, 0, rwRASTERLOCKREAD|rwRASTERLOCKRAW )
        if pColor:
            uiRenderID = *((pColor))

            RwRasterUnlock( pRaster )

    #////////////////////////////////////////////////////////////////////////
    #
    # 최상의 Picking entity를 찾는다
    #
    #////////////////////////////////////////////////////////////////////////

    pPickInfo: "SPICK_INFO" = None
    pPickInfoList = &m_pPickEntityList.m_defSortedInfoList
    iCnt = pPickInfoList.size()

    # If there is rendering picking information
    if 0xffff != uiRenderID:
        for i in range(0, iCnt):
            pPickInfo = (*pPickInfoList)[i]

            # disabled by daneos to fix fetching characters with mouse
            # if (!pPickInfo->bRenderPolygonCheck)
            # {
            # sPickInfo.pPLEntity = pPickInfo->pPLEntity;
            # sPickInfo.fMinDist = pPickInfo->fDist;
            # sPickInfo.pAtomic = pPickInfo->pAtomic;
            # sPickInfo.vPickPos = pPickInfo->v3PickPos;
            #
            # return true;
            # }

            # In case of picking of character related entities
            if pPickInfo.uiID == uiRenderID:
                sPickInfo.pPLEntity = pPickInfo.pPLEntity
                sPickInfo.fMinDist = pPickInfo.fDist
                sPickInfo.pAtomic = pPickInfo.pAtomic
                sPickInfo.vPickPos = pPickInfo.v3PickPos

                return True

    else:
        MAX_STEP = 8
        arfDist = [ 0., 5., 10., 25., 50., 70., 120., 512. ]
        arfOptimizeRadius = [ 0., 0., 1.5, 1.6, 2.6, 3.5, 4.5, 6. ]

        for i in range(0, iCnt):
            pPickInfo = (*pPickInfoList)[i]

            # When picking object entities
            if not pPickInfo.bRenderPolygonCheck:
                sPickInfo.pPLEntity = pPickInfo.pPLEntity
                sPickInfo.fMinDist = pPickInfo.fDist
                sPickInfo.pAtomic = pPickInfo.pAtomic
                sPickInfo.vPickPos = pPickInfo.v3PickPos

                return True

            # In case of picking of character related entities
            for j in range(1, MAX_STEP):
                if arfDist[j-1] - pPickInfo.fDist <= 0.0001 and pPickInfo.fDist - arfDist[j] <= 0.0001:
                    if pPickInfo.fRadius < arfOptimizeRadius[j]:
                        sPickInfo.pPLEntity = pPickInfo.pPLEntity
                        sPickInfo.fMinDist = pPickInfo.fDist
                        sPickInfo.pAtomic = pPickInfo.pAtomic
                        sPickInfo.vPickPos = pPickInfo.v3PickPos

                        return True

    return False

def Render_PickCamera(self) -> None:
    CNtlPLGlobal.m_RwCamera

    vert = [None] * 4  # was RwIm2DVertex[4]
    vert[0].x = 0.
    vert[0].y = RASTER_HEIGHT
    vert[0].z = 0.
    vert[0].rhw = 1.
    vert[0].emissiveColor = 0xffffffff
    vert[0].u = 0.
    vert[0].v = 1.

    vert[1].x = 0.
    vert[1].y = 0.
    vert[1].z = 0.
    vert[1].rhw = 1.
    vert[1].emissiveColor = 0xffffffff
    vert[1].u = 0.
    vert[1].v = 0.

    vert[2].x = RASTER_WIDTH
    vert[2].y = RASTER_HEIGHT
    vert[2].z = 0.
    vert[2].rhw = 1.
    vert[2].emissiveColor = 0xffffffff
    vert[2].u = 1.
    vert[2].v = 1.

    vert[3].x = RASTER_WIDTH
    vert[3].y = 0.
    vert[3].z = 0.
    vert[3].rhw = 1.
    vert[3].emissiveColor = 0xffffffff
    vert[3].u = 1.
    vert[3].v = 0.

    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, m_pPickTexture.raster )

    pDev = RwD3D9GetCurrentD3DDevice()
    pDev.SetFVF( D3DFVF_XYZRHW|D3DFVF_DIFFUSE|D3DFVF_TEX1 )
    pDev.DrawPrimitiveUP( D3DPT_TRIANGLESTRIP, 2, vert, len(vert[0]) )

def SaveAsFile(self, pFileName) -> None:
    pImage = RwImageCreate( RwRasterGetWidth( m_pPickTexture.raster ), RwRasterGetHeight( m_pPickTexture.raster ), 32 )
    if pImage:
        RwImageAllocatePixels( pImage )
        RwImageSetFromRaster( pImage, m_pPickTexture.raster )
        RwImageWrite( pImage, pFileName )
        RwImageDestroy( pImage )

def ResizeBoundingSphereCB(self, pAtomic, pData) -> "RwSphere":
    MAX_STEP = 6
    arfDist = [ 5., 10., 25., 50., 70., 512. ]
    arfOptimizeRadius = [ 0., 0.5, 1.0, 1.8, 2., 2.4 ]

    pOriginSphere: "RwSphere" = None
    OptimizeSphere: "RwSphere" = None

    pOriginSphere = RpAtomicGetWorldBoundingSphere( pAtomic )

    # If you need to exclude character-related picking, you do not need to resize the Bounding size.
    if (pData).m_bCharacterExclusion:
        return pOriginSphere

    pPLEntity = CNtlPLEntity( RpNtlAtomicGetData( pAtomic ) )
    if None == pPLEntity or not (PLENTITY_CHARACTER == pPLEntity.GetClassType() or PLENTITY_ITEM == pPLEntity.GetClassType() ) or not (pPLEntity.GetFlags() & NTL_PLEFLAG_RESIZE_PICKING_BBOX):
        return pOriginSphere


    pCamPos = &(pData).m_v3CamPos
    fDist = sqrtf( (pOriginSphere.center.x - pCamPos.x) * (pOriginSphere.center.x - pCamPos.x) + (pOriginSphere.center.y - pCamPos.y) * (pOriginSphere.center.y - pCamPos.y) + (pOriginSphere.center.z - pCamPos.z) * (pOriginSphere.center.z - pCamPos.z) )

    fOptimizeRadius = pOriginSphere.radius
    for i in range(0, MAX_STEP):
        if fDist < arfDist[i]:
            fOptimizeRadius = (0 == i ? pOriginSphere.radius : arfOptimizeRadius[i])
            break

    OptimizeSphere.center = pOriginSphere.center
    OptimizeSphere.radius = fOptimizeRadius > pOriginSphere.radius ? fOptimizeRadius : pOriginSphere.radius

    (pData).m_fResizedRadius = OptimizeSphere.radius

    return &OptimizeSphere

def PickAtomicBoundBoxCB(self, pInters, pWorldSector, pAtomic, fDistance, pData) -> "RpAtomic":
    pPickObj = pData
    pPLEntity = CNtlPLEntity( RpNtlAtomicGetData(pAtomic) )

    if pPLEntity:
        # Object의 경우 Polygon 검사를 실행 한다
        if pPLEntity.GetClassType() == PLENTITY_OBJECT:
            pObject = pPLEntity
            # Woody: If there is a problem with placement and picking at the same time in the tool, add NTL_PLEFLAG_TOOL_PICK.
            # Alternatively, the tool can randomly check on model tools without picking.
            if pPLEntity.IsVisible(0) and (pPLEntity.GetFlags() & ~NTL_PLEFLAG_TOOL_PICK) and ((RpNtlAtomicGetFlag(pAtomic) & NTL_COLLISION) or pObject.GetProperty().IsForcePicking()) and (not (RpNtlAtomicGetFlag(pAtomic) & NTL_NOT_VISIBLE) or ((RpNtlAtomicGetFlag(pAtomic) & NTL_NOT_VISIBLE) and (RpNtlAtomicGetFlag(pAtomic) & NTL_CAMERA_COLLISION))):
                pPickInfo = pPickObj.m_pPickEntityPool.New()
                pPickInfo.bRenderPolygonCheck = False
                pPickInfo.pAtomic = pAtomic

                RpAtomicForAllIntersections( pAtomic, pInters, PickAtomicPolygonCB, pPickInfo )

                if pPickInfo.pPLEntity:
                    pCollSphere = RpAtomicGetWorldBoundingSphere( pAtomic )

                    pPickInfo.uiID = s_ID
                    pPickInfo.fRadius = pCollSphere.radius
                    pPickInfo.fResizedRadius = pPickObj.m_fResizedRadius
                    pPickObj.m_pPickEntityList.Push( s_ID += 1, pPickInfo )
                else:
                    pPickObj.m_pPickEntityPool.Delete( pPickInfo )
        # Executes an Object other than Polygon check
        # However, if character picking is excluded, polygon checking is not performed.
        elif not pPickObj.m_bCharacterExclusion:
            if pPLEntity.IsVisible(0) and pPLEntity.GetFlags() & NTL_PLEFLAG_PICKING:
                pCollSphere = RpAtomicGetWorldBoundingSphere( pAtomic )

                vLineVector = pInters.t.line.end - pInters.t.line.start
                fLineLength = RwV3dLength( vLineVector )

                vRetPosOfCol = fDistance * vLineVector
                fRetDistOfCol = RwV3dLength( vRetPosOfCol )

                vSubVert = pCollSphere.center - pInters.t.line.start - vRetPosOfCol
                fDistVert = RwV3dLength( vSubVert )

                fDistProj = (fRetDistOfCol - sqrtf( pPickObj.m_fResizedRadius * pPickObj.m_fResizedRadius - fDistVert * fDistVert )) / fLineLength
                if fDistProj < 0.:
                    fDistProj = fDistance

                vColDir = fDistProj * vLineVector
                fColDist = RwV3dLength( vColDir )
                vColPos = pInters.t.line.start + fDistProj * vLineVector

                # If it is not an object, it must be included in the list for the polygon check on the entities that follow
                # The reason for reducing the total pickable distance as shown below is that by reducing the picking distance in the case of the object,
                # In order to improve ...
                if fColDist <= s_fMinDist:
                    s_fMinDist = fColDist

                pPickObj.m_bPickCharacter = True

                pPickInfo = pPickObj.m_pPickEntityPool.New()
                pPickInfo.bRenderPolygonCheck = True
                pPickInfo.pAtomic = pAtomic
                pPickInfo.fDist = fColDist
                pPickInfo.fRadius = pCollSphere.radius
                pPickInfo.fResizedRadius = pPickObj.m_fResizedRadius
                pPickInfo.pPLEntity = pPLEntity
                RwV3dAssign( pPickInfo.v3PickPos, vColPos )

                pPickInfo.uiID = s_ID

                pPickObj.m_pPickEntityList.Push( s_ID += 1, pPickInfo )

    return pAtomic

def PickAtomicPolygonCB(self, pInters, pRpColTri, fRatio, pData) -> "RpCollisionTriangle":
    pPickInfo = pData
    pPLEntity = CNtlPLEntity( RpNtlAtomicGetData(pPickInfo.pAtomic) )

    if pPLEntity.GetClassType() == PLENTITY_OBJECT:
        pLine = &pInters.t.line
        vCollPos = pLine.start + fRatio * (pLine.end - pLine.start)
        vSub = vCollPos - pLine.start
        fDist = RwV3dLength( vSub )

        if fDist < s_fMinDist:
            s_fMinDist = fDist

            pPickInfo.fDist = fDist
            pPickInfo.pPLEntity = pPLEntity
            RwV3dAssign( pPickInfo.v3PickPos, vCollPos )

    return pRpColTri

def CreateRaster(self, pRaster, pZRaster, pTexture) -> "bool":
    CHECK_CAMERA_CREATE_ERROR = lambda  p : if ( None == p ) goto Error;

    pRaster = None
    pZRaster = None
    pTexture = None

    CHECK_CAMERA_CREATE_ERROR( (pRaster = RwRasterCreate( RASTER_WIDTH, RASTER_HEIGHT, 0, rwRASTERTYPECAMERATEXTURE )) )
    CHECK_CAMERA_CREATE_ERROR( (pTexture = RwTextureCreate( pRaster )) )

    return True

    Error:
        pass  # TODO(snake): port the rest of this

    DeleteRaster( pRaster, pZRaster, pTexture )

    return False

def DeleteRaster(self, pRaster, pZRaster, pTexture) -> None:
    if pRaster:
        RwRasterDestroy( pRaster )
        pRaster = None
    if pTexture:
        RwTextureSetRaster( pTexture, None )
        RwTextureDestroy( pTexture )
        pTexture = None

def UpdateCamera_Begin(self, pCamera) -> None:
    m_pTempRaster = RwCameraGetRaster( pCamera )
    m_pTempZRaster = RwCameraGetZRaster( pCamera )
    RwCameraSetRaster( pCamera, m_pPickRaster )
    RwCameraSetZRaster( pCamera, m_pPickZRaster )

def UpdateCamera_End(self, pCamera) -> None:
    RwCameraSetRaster( pCamera, m_pTempRaster )
    RwCameraSetZRaster( pCamera, m_pTempZRaster )

def CreatePipeLine(self) -> "RxPipeline":
    pPipeLine = RxPipelineCreate()
    if pPipeLine:
        pLockPipeLine = RxPipelineLock( pPipeLine )
        if pLockPipeLine:
            pInstanceNode = RxNodeDefinitionGetD3D9AtomicAllInOne()

            pLockPipeLine = RxLockedPipeAddFragment( pLockPipeLine, None, pInstanceNode, None )

            pLockPipeLine = RxLockedPipeUnlock( pLockPipeLine )

            pNode = RxPipelineFindNodeByName( pPipeLine, pInstanceNode.name, None, None )

            RxD3D9AllInOneSetRenderCallBack( pNode, PickingPipeLineCB )

            return pPipeLine

        RxPipelineDestroy( pPipeLine )

    return None

def DeletePipeLine(self, pPipeLine) -> None:
    if pPipeLine:
        RxPipelineDestroy( pPipeLine )
        pPipeLine = None

def PickingPipeLineCB(self, pRepEntry, pObject, byType, uiFlags) -> None:
    pResEntryHeader = (pRepEntry + 1)
    pInstancedData = (pResEntryHeader + 1)

    bFogState: "RwBool" = None
    RwD3D9GetRenderState( D3DRS_FOGENABLE, (void*)&bFogState)
    RwD3D9SetRenderState( D3DRS_FOGENABLE, False )

    bLightState: "RwBool" = None
    RwD3D9GetRenderState( D3DRS_LIGHTING, (void*)&bLightState)
    RwD3D9SetRenderState( D3DRS_LIGHTING, False )

    RwD3D9SetRenderState( D3DRS_ZENABLE, False )
    RwD3D9SetRenderState( D3DRS_CLIPPING, True )
    RwD3D9SetRenderState( D3DRS_TEXTUREFACTOR, s_RenderID )

    RwRenderStateSet( rwRENDERSTATEVERTEXALPHAENABLE, False )

    RwD3D9SetTexture( None, 0 )

    RwD3D9SetTextureStageState( 0, D3DTSS_COLOROP, D3DTOP_SELECTARG2 )
    RwD3D9SetTextureStageState( 0, D3DTSS_COLORARG2, D3DTA_TFACTOR )
    RwD3D9SetTextureStageState( 0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2 )
    RwD3D9SetTextureStageState( 0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR )

    RwD3D9SetVertexDeclaration( pResEntryHeader.vertexDeclaration )

    RwD3D9SetIndices( pResEntryHeader.indexBuffer )

    _rwD3D9SetStreams( pResEntryHeader.vertexStream, pResEntryHeader.useOffsets )

    nNumMeshes = pResEntryHeader.numMeshes
    while nNumMeshes -= 1:
        if pResEntryHeader.indexBuffer:
            RwD3D9DrawIndexedPrimitive( pResEntryHeader.primType, pInstancedData.baseIndex, 0, pInstancedData.numVertices, pInstancedData.startIndex, pInstancedData.numPrimitives )
        else:
            RwD3D9DrawPrimitive( pResEntryHeader.primType, pInstancedData.baseIndex, pInstancedData.numVertices )

        pInstancedData += 1

    RwD3D9SetRenderState( D3DRS_ZENABLE, True )

    RwD3D9SetRenderState( D3DRS_LIGHTING, bLightState)
    RwD3D9SetRenderState( D3DRS_FOGENABLE, bFogState)

def RenderPickedAtoms(self, pPipeLine) -> None:
    pPickInfo: "SPICK_INFO" = None
    pOldPipe: "RxPipeline" = None
    pOldRenderCB: "RpAtomicCallBackRender" = None

    nCnt = 0
    it = m_pPickEntityList.m_defSortedInfoList.rbegin()
    while True:  # was: for(; it != m_pPickEntityList->m_defSortedInfoList.rend(); ++it)  TODO(snake): figure out what this loop does
        pPickInfo = *it

        if not pPickInfo.bRenderPolygonCheck:
            continue

        s_RenderID = pPickInfo.uiID

        RpAtomicGetPipeline( pPickInfo.pAtomic, pOldPipe )
        RpAtomicSetPipeline( pPickInfo.pAtomic, pPipeLine )

        pOldRenderCB = RpAtomicGetRenderCallBack( pPickInfo.pAtomic )
        RpAtomicSetRenderCallBack( pPickInfo.pAtomic, AtomicDefaultRenderCallBack )

        RpAtomicRender( pPickInfo.pAtomic )

        RpAtomicSetRenderCallBack( pPickInfo.pAtomic, pOldRenderCB )

        RpAtomicSetPipeline( pPickInfo.pAtomic, pOldPipe )

        if nCnt += 1 >= MAX_NUM_OF_MAX_ATOMIC:
            break


#////////////////////////////////////////////////////////////////////////
#
#	Bounding box resizing 최적의 크기를 구하기 위한 테스트용 클래스
#
#////////////////////////////////////////////////////////////////////////




from NtlPLApi import *  # noqa: F403 (it is fine)
from NtlPLEntityRenderHelpers import *  # noqa: F403 (it is fine)


def Render(self) -> None:
    #static const RwInt32 MAX_STEP = 6;
    #static RwReal arfDist[MAX_STEP]				= { 5.f,	10.f,	25.f,	50.f,	70.f,	512.f };
    #static RwReal arfOptimizeRadius[MAX_STEP]		= { 0.f,	0.5f,	1.0f,	1.8f,	2.f,	2.4f };
    #static RwRGBA arfRGBA[MAX_STEP]				= { {255, 255, 255, 255},
    #												{255, 255,   0, 255},
    #												{255,   0, 255, 255},
    #												{  0, 255, 255, 255},
    #												{255,   0, 255, 255},
    #												{  0,   0,   0, 255} };

    MAX_STEP = 8
    arfDist = [ 0., 5., 10., 25., 50., 70., 120., 512. ]
    arfOptimizeRadius = [ 0., 0., 1.5, 1.6, 2.6, 3.5, 4.5, 6. ]
    arfRGBA = [ [255, 255, 255, 255],
    {100, 255, 100, 255}}

    pCamera = CNtlPLGlobal.m_RwCamera
    if None == pCamera:
        return

    v3CamPos = RwCameraGetFrame( pCamera ).modelling.pos
    v3CamDir = RwCameraGetFrame( pCamera ).modelling.at

    Sphere: "RwSphere" = None

    for i in range(0, MAX_STEP):
        v3CenterPos = v3CamPos + v3CamDir * arfDist[i]
        v2CenterPos = API_PL_Calc3DPosTo2D( v3CenterPos, pCamera.frameBuffer.width, pCamera.frameBuffer.height )

        Sphere.center = v3CenterPos
        Sphere.radius = arfOptimizeRadius[i]

        Helper_ClumpWorldBoundingSphereRender( Sphere, arfRGBA[i].red, arfRGBA[i].green, arfRGBA[i].blue, arfRGBA[i].alpha )
