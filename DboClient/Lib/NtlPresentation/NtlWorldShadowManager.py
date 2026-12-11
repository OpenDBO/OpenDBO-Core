# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldShadowManager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldShadowManager.cpp` (1666 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlWorldShadowManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldShadow import *  # noqa: F403 (it is fine)
from NtlWorldSector import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from ntlworlddi import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from ntlworldinterface import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlAtomic import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from ntlworldmaterialplugin import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)

from NtlWorldBrush import *  # noqa: F403 (it is fine)
from NtlWorldBrushCircle import *  # noqa: F403 (it is fine)
from NtlWorldBrushRectangle import *  # noqa: F403 (it is fine)
from NtlWorldBrushFrustum import *  # noqa: F403 (it is fine)
from NtlWorldBrushLine import *  # noqa: F403 (it is fine)

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_pCam = None
    m_pIPCam = None
    m_pR2S = None
    m_pShadowCameraRaster = None
    m_pShadowCameraRasterAA = None
    m_pShadowCameraRasterBlur = None

    # texture brush
    szOldDir = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    szNewDir = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, szOldDir)
    .strcpy_s(szNewDir, "Tool\\SABER\\Texture\\UI\\")
    m_pPSTexBrush = CNtlPLResourceManager.GetInstance().LoadTexture("PSTexBrush", szNewDir)
    DBO_ASSERT(m_pPSTexBrush, "Texture load failed.")

    . SetCurrentDirectory(szOldDir)

    m_BrushRadius = 16.0
    m_Opacity = 0.01

def Destroy(self) -> None:
    if m_pPSTexBrush:
        RwTextureDestroy(m_pPSTexBrush)
        m_pPSTexBrush = None

def __del__(self):
    DeleteShadowObj()

def GetInst(self) -> "CNtlWorldShadowManager":
    NtlWorldShadowManager: "CNtlWorldShadowManager" = None
    return &NtlWorldShadowManager

def DeleteShadowCamera(self, pShadowCamera) -> None:
    if pShadowCamera:
        pRaster: "RwRaster" = None
        pFrame: "RwFrame" = None

        pFrame = RwCameraGetFrame(pShadowCamera)
        if pFrame:
            RwCameraSetFrame(pShadowCamera, None)
            RwFrameDestroy(pFrame)

        pRaster = RwCameraGetZRaster(pShadowCamera)
        if pRaster:
            RwCameraSetZRaster(pShadowCamera, None)
            RwRasterDestroy(pRaster)

        pRaster = RwCameraGetRaster(pShadowCamera)
        if pRaster:
            RwCameraSetRaster(pShadowCamera, None)

        RwCameraDestroy(pShadowCamera)

def CreateUITex(self) -> None:
    recipCameraZ = 1.0 / RwCameraGetNearClipPlane(CNtlPLGlobal.m_RwCamera)
    nStartX = 0
    nStartY = 128
    width = 512
    height = 512
    Alpha = 160


    RwIm2DVertexSetScreenX(m_UITex[0], nStartX-0.5)
    RwIm2DVertexSetScreenY(m_UITex[0], nStartY-0.5)
    RwIm2DVertexSetScreenZ(m_UITex[0], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_UITex[0], recipCameraZ)
    RwIm2DVertexSetU(m_UITex[0], 0, recipCameraZ)
    RwIm2DVertexSetV(m_UITex[0], 0, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_UITex[0], 255, 255, 255, Alpha)

    RwIm2DVertexSetScreenX(m_UITex[1], nStartX-0.5)
    RwIm2DVertexSetScreenY(m_UITex[1], nStartY+height-0.5)
    RwIm2DVertexSetScreenZ(m_UITex[1], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_UITex[1], recipCameraZ)
    RwIm2DVertexSetU(m_UITex[1], 0, recipCameraZ)
    RwIm2DVertexSetV(m_UITex[1], 1, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_UITex[1], 255, 255, 255, Alpha)

    RwIm2DVertexSetScreenX(m_UITex[2], nStartX+width-0.5)
    RwIm2DVertexSetScreenY(m_UITex[2], nStartY-0.5)
    RwIm2DVertexSetScreenZ(m_UITex[2], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_UITex[2], recipCameraZ)
    RwIm2DVertexSetU(m_UITex[2], 1, recipCameraZ)
    RwIm2DVertexSetV(m_UITex[2], 0, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_UITex[2], 255, 255, 255, Alpha)

    RwIm2DVertexSetScreenX(m_UITex[3], nStartX+width-0.5)
    RwIm2DVertexSetScreenY(m_UITex[3], nStartY+height-0.5)
    RwIm2DVertexSetScreenZ(m_UITex[3], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_UITex[3], recipCameraZ)
    RwIm2DVertexSetU(m_UITex[3], 1, recipCameraZ)
    RwIm2DVertexSetV(m_UITex[3], 1, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_UITex[3], 255, 255, 255, Alpha)

def CreateShadowCameraIP(self, _TexSize) -> "RwCamera":
    # create a parallel projection camera for shadows under directional lighting.
    # The raster should be created externally using ShadowRasterCreate().

    m_pIPCam = RwCameraCreate()
    if m_pIPCam:
        RwCameraSetFrame(m_pIPCam, RwFrameCreate())

        if RwCameraGetFrame(m_pIPCam):
            zRaster: "RwRaster" = None
            zRaster = RwRasterCreate(_TexSize, _TexSize, 0, rwRASTERTYPEZBUFFER)

            if zRaster:
                RwCameraSetZRaster(m_pIPCam, zRaster)
                RwCameraSetProjection(m_pIPCam, rwPARALLEL)

                return m_pIPCam

    DeleteShadowCamera(m_pIPCam)

    return None

def CreateShadowCamera(self, _TexSize) -> "RwCamera":
    # create a parallel projection camera for shadows under directional lighting.
    # The raster should be created externally using ShadowRasterCreate().

    m_pCam = RwCameraCreate()
    if m_pCam:
        RwCameraSetFrame(m_pCam, RwFrameCreate())

        if RwCameraGetFrame(m_pCam):
            zRaster: "RwRaster" = None
            zRaster = RwRasterCreate(_TexSize, _TexSize, 0, rwRASTERTYPEZBUFFER)

            if zRaster:
                RwCameraSetZRaster(m_pCam, zRaster)
                RwCameraSetProjection(m_pCam, rwPARALLEL)

                return m_pCam

    DeleteShadowCamera(m_pCam)

    return None

def SetShadowCameraDir(self, _MatLight) -> None:
    pCamFrame = RwCameraGetFrame(m_pCam)

    # Set the shadow camera frame to look along the direction of the light.
    RwMatrixCopy(RwFrameGetMatrix(pCamFrame), _MatLight)
    RwFrameUpdateObjects(pCamFrame)

def SetShadowCameraFrustum(self, _Radius) -> None:
    vw: "RwV2d" = None

    #  Set the frustum (a cube) to enclose an object of the given radius.
    #  The frustum may be centered on the object using

    RwCameraSetFarClipPlane(m_pCam, 4.0 * _Radius)
    RwCameraSetNearClipPlane(m_pCam, 0.001 * _Radius)

    vw.x = _Radius
    vw.y = _Radius
    RwCameraSetViewWindow(m_pCam, vw)

def SetShadowCameraCenter(self, Center) -> None:
    pCamFrame = RwCameraGetFrame(m_pCam)
    pCamMatrix = RwFrameGetMatrix(pCamFrame)
    Translation: "RwV3d" = None

    # Set the center of the shadow camera frustum volume.
    # -0.5f could be changed 'cos the frustum is orthogonal.
    # It depends on deciding how big the frustum could include objects but if the cam. was far from the target,
    # shadow texture detail will be more lower.
    RwV3dNegate(Translation, RwMatrixGetPos(pCamMatrix))
    RwV3dAdd(Translation, Translation, Center)
    RwV3dIncrementScaled(Translation, RwMatrixGetAt(pCamMatrix), -0.5 * RwCameraGetFarClipPlane(m_pCam))

    RwFrameTranslate(pCamFrame, Translation, rwCOMBINEPOSTCONCAT)

def GetNeighborSecMap(self, _Pos, _pNWFManager, _pNeighborSecMap) -> None:
    TmpPos: "RwV3d" = None
    .ZeroMemory(_pNeighborSecMap, len(CNtlWorldSector*) * 9)

    # C
    _pNeighborSecMap[0] = _pNWFManager.m_pSectors[_pNWFManager.GetSectorIdx(_Pos)]

    # N
    CNtlMath.MathRwV3dAssign(TmpPos, _Pos.x, _Pos.y, _Pos.z + dGET_WORLD_PARAM().WorldSectorSize)
    if _pNWFManager.GetSectorIdx(TmpPos) != -1:
        _pNeighborSecMap[1] = _pNWFManager.m_pSectors[_pNWFManager.GetSectorIdx(TmpPos)]

    # NE
    CNtlMath.MathRwV3dAssign(TmpPos, _Pos.x - dGET_WORLD_PARAM().WorldSectorSize, _Pos.y, _Pos.z + dGET_WORLD_PARAM().WorldSectorSize)
    if _pNWFManager.GetSectorIdx(TmpPos) != -1:
        _pNeighborSecMap[2] = _pNWFManager.m_pSectors[_pNWFManager.GetSectorIdx(TmpPos)]

    # E
    CNtlMath.MathRwV3dAssign(TmpPos, _Pos.x - dGET_WORLD_PARAM().WorldSectorSize, _Pos.y, _Pos.z)
    if _pNWFManager.GetSectorIdx(TmpPos) != -1:
        _pNeighborSecMap[3] = _pNWFManager.m_pSectors[_pNWFManager.GetSectorIdx(TmpPos)]

    # SE
    CNtlMath.MathRwV3dAssign(TmpPos, _Pos.x - dGET_WORLD_PARAM().WorldSectorSize, _Pos.y, _Pos.z - dGET_WORLD_PARAM().WorldSectorSize)
    if _pNWFManager.GetSectorIdx(TmpPos) != -1:
        _pNeighborSecMap[4] = _pNWFManager.m_pSectors[_pNWFManager.GetSectorIdx(TmpPos)]

    # S
    CNtlMath.MathRwV3dAssign(TmpPos, _Pos.x, _Pos.y, _Pos.z - dGET_WORLD_PARAM().WorldSectorSize)
    if _pNWFManager.GetSectorIdx(TmpPos) != -1:
        _pNeighborSecMap[5] = _pNWFManager.m_pSectors[_pNWFManager.GetSectorIdx(TmpPos)]

    # SW
    CNtlMath.MathRwV3dAssign(TmpPos, _Pos.x + dGET_WORLD_PARAM().WorldSectorSize, _Pos.y, _Pos.z - dGET_WORLD_PARAM().WorldSectorSize)
    if _pNWFManager.GetSectorIdx(TmpPos) != -1:
        _pNeighborSecMap[6] = _pNWFManager.m_pSectors[_pNWFManager.GetSectorIdx(TmpPos)]

    # W
    CNtlMath.MathRwV3dAssign(TmpPos, _Pos.x + dGET_WORLD_PARAM().WorldSectorSize, _Pos.y, _Pos.z)
    if _pNWFManager.GetSectorIdx(TmpPos) != -1:
        _pNeighborSecMap[7] = _pNWFManager.m_pSectors[_pNWFManager.GetSectorIdx(TmpPos)]

    # NW
    CNtlMath.MathRwV3dAssign(TmpPos, _Pos.x + dGET_WORLD_PARAM().WorldSectorSize, _Pos.y, _Pos.z + dGET_WORLD_PARAM().WorldSectorSize)
    if _pNWFManager.GetSectorIdx(TmpPos) != -1:
        _pNeighborSecMap[8] = _pNWFManager.m_pSectors[_pNWFManager.GetSectorIdx(TmpPos)]

# shadow light call back related
g_vecAtomicFlagsBK: "vector<RwUInt32>" = None
g_vecAtomicFlagsBKCnt: "RwUInt32" = None
g_vecLightColorBK: "vector<RwRGBAReal>" = None
g_vecLightColorBKCnt: "RwUInt32" = None

void: "static" = None
def ShadowPropRenderCallback(repEntry, object, type, flags):
    pResEntryHeader: "RxD3D9ResEntryHeader" = None
    pInstancedData: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None

    # Set the Default Pixel shader
    RwD3D9SetPixelShader(None)

    # Set clipping
    _rwD3D9EnableClippingIfNeeded(object, type)

    # Get header
    pResEntryHeader = (repEntry + 1)

    # Vertex Declaration
    RwD3D9SetVertexDeclaration(pResEntryHeader.vertexDeclaration)

    # Get the instanced data
    pInstancedData = (pResEntryHeader + 1)

    # Get the number of meshes
    numMeshes = pResEntryHeader.numMeshes
    if numMeshes:
        # RenderState & TextureState Setting ( WorldShadowTextrueMatrix )
        BeginShadowPropState()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            # Vertex shader
            RwD3D9SetVertexShader(pInstancedData.vertexShader)

            pNtlWorldSectorSplat = RpNtlWorldGetSectorSplat(pInstancedData.material)
            pNtlWorldSector = pNtlWorldSectorSplat.pNtlWorldSector

            RwD3D9SetTexture(pNtlWorldSector.m_pNtlWorldShadow.m_pTexShadow, 0)
            RwD3D9SetTransform(D3DTS_TEXTURE0, pNtlWorldSector.m_pNtlWorldShadow.m_matTex)

            RwD3D9SetStreamSource(0, pResEntryHeader.vertexStream.vertexBuffer, 0, pResEntryHeader.vertexStream.stride)
            RwD3D9SetIndices(pResEntryHeader.indexBuffer)
            RwD3D9DrawIndexedPrimitive(pResEntryHeader.primType, pInstancedData.baseIndex, 0, pInstancedData.numVertices, pInstancedData.startIndex, pInstancedData.numPrimitives)

            # RenderState & TextureState Setting
        if not (pInstancedData += 1, numMeshes -= 1): break  # end of do-while
        # Move onto the next pInstancedData
        EndShadowPropState()

void: "static" = None
def WhiteRenderCallback(repEntry, object, type, flags):
    pResEntryHeader: "RxD3D9ResEntryHeader" = None
    pInstancedData: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None

    # Set the Default Pixel shader
    RwD3D9SetPixelShader(None)

    # Set clipping
    _rwD3D9EnableClippingIfNeeded(object, type)

    # Get header
    pResEntryHeader = (repEntry + 1)

    # Vertex Declaration
    RwD3D9SetVertexDeclaration(pResEntryHeader.vertexDeclaration)

    # Get the instanced data
    pInstancedData = (pResEntryHeader + 1)

    # Get the number of meshes
    numMeshes = pResEntryHeader.numMeshes
    if numMeshes:
        # RenderState & TextureState Setting ( WorldShadowTextrueMatrix )
        RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xffffffff)

        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_DIFFUSE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            # Vertex shader
            RwD3D9SetVertexShader(pInstancedData.vertexShader)

            pNtlWorldSectorSplat = RpNtlWorldGetSectorSplat(pInstancedData.material)
            pNtlWorldSector = pNtlWorldSectorSplat.pNtlWorldSector

            RwD3D9SetTexture(pNtlWorldSector.m_pNtlWorldShadow.m_pTexShadow, 0)
            RwD3D9SetTransform(D3DTS_TEXTURE0, pNtlWorldSector.m_pNtlWorldShadow.m_matTex)

            RwD3D9SetStreamSource(0, pResEntryHeader.vertexStream.vertexBuffer, 0, pResEntryHeader.vertexStream.stride)
            RwD3D9SetIndices(pResEntryHeader.indexBuffer)
            RwD3D9DrawIndexedPrimitive(pResEntryHeader.primType, pInstancedData.baseIndex, 0, pInstancedData.numVertices, pInstancedData.startIndex, pInstancedData.numPrimitives)

            # RenderState & TextureState Setting
        if not (pInstancedData += 1, numMeshes -= 1): break  # end of do-while
        # Move onto the next pInstancedData

        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)

        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

static RpAtomic *
def RemoveAtomicFlags(atomic, __RWUNUSED__):
    geometry: "RpGeometry" = None
    flags: "RwUInt32" = None

    geometry = RpAtomicGetGeometry(atomic)
    flags = RpGeometryGetFlags(geometry)

    g_vecAtomicFlagsBK.push_back(flags)
    flags &= ~(*(RwUInt32(data))/*rxGEOMETRY_LIGHT | rxGEOMETRY_MODULATE | rxGEOMETRY_PRELIT*/)
    RpGeometrySetFlags(geometry, flags)

    return atomic

static RpAtomic *
def RestoreAtomicFlags(atomic, __RWUNUSED__):
    geometry: "RpGeometry" = None

    geometry = RpAtomicGetGeometry(atomic)
    RpGeometrySetFlags(geometry, g_vecAtomicFlagsBK[g_vecAtomicFlagsBKCnt += 1])

    return atomic

static RpLight*
def WhiteLightCallback(light, __RWUNUSED__):
    color: "RwRGBAReal" = None
    color = *RpLightGetColor(light)

    g_vecLightColorBK.push_back(color)

    color.red = 1.0
    color.green = 1.0
    color.blue = 1.0
    color.alpha = 1.0

    RpLightSetColor(light, color)

    return light

static RpLight*
def RestoreLightCallback(light, __RWUNUSED__):
    RpLightSetColor(light, g_vecLightColorBK.at(g_vecLightColorBKCnt += 1))

    return light

from NtlPLMaterialExtWrapper import *  # noqa: F403 (it is fine)
def RenderAtR2S(self, _Pos, _NtlWorldShadowParam, _pNWFManager, _pDoodadPSObj=None*/) -> None:
    pNeighborSecMap = [None] * 9  # was CNtlWorldSector[9]
    DoodadsNum: "RwInt32" = None
    pNPObj: "CNtlPLObject" = None


    GetNeighborSecMap(_Pos, _pNWFManager, pNeighborSecMap)

    bgColor = [255, 255, 255, 0]
    removeFlags = (rxGEOMETRY_LIGHT | rxGEOMETRY_MODULATE | rxGEOMETRY_PRELIT)
    if RwCameraClear(m_pCam, bgColor, rwCAMERACLEARZ | rwCAMERACLEARIMAGE):
        if RwCameraBeginUpdate(m_pCam):
            # if (pNeighborSecMap[0])
            # {
            # if (pNeighborSecMap[0]->m_pAtomic)
            # {
            # pNeighborSecMap[0]->m_pNtlWorldShadow->Update();
            # RxD3D9AllInOneSetLightingCallBack(g_pNodeWorld, NULL);
            # RxD3D9AllInOneSetRenderCallBack(g_pNodeWorld, WhiteRenderCallback);
            # RpAtomicRender(pNeighborSecMap[0]->m_pAtomic);
            # }
            # }

            for i in range(0, 9):
                if pNeighborSecMap[i]:
                    DoodadsNum = pNeighborSecMap[i].m_vecNtlPLEntityOrnament.size()
                    for j in range(0, DoodadsNum):
                        pNPObj = CNtlPLObject(pNeighborSecMap[i].m_vecNtlPLEntityOrnament[j])

                        g_vecAtomicFlagsBK.clear()
                        g_vecAtomicFlagsBKCnt = 0

                        if pNPObj:
                            if pNPObj != _pDoodadPSObj:
                                RpClumpForAllAtomics(pNPObj.GetClump(), RemoveAtomicFlags, removeFlags)
                                    iCullFlags = pNPObj.GetCullFlags()

                                    pNPObj.SetCullFlags(None)
                                    pNPObj.Render()
                                    pNPObj.SetCullFlags(iCullFlags)
                                RpClumpForAllAtomics(pNPObj.GetClump(), RestoreAtomicFlags, None)
                            # else
                            # {
                            # RpClumpForAllAtomics(pNPObj->GetClump(), RemoveAtomicFlags, NULL);
                            # {
                            # pNPObj->Render();
                            # }
                            # RpClumpForAllAtomics(pNPObj->GetClump(), RestoreAtomicFlags, NULL);
                            # }
                else:
                    continue

            RwCameraEndUpdate(m_pCam)

def RenderRasterFade(self, camera, raster, fadeDist, objectRadius, enableFading, Color) -> "RwBool":
    RwUInt32 bottomCoef, topCoef
    RwReal fbottomCoef, ftopCoef
    shadowStrength = 0.4

    if shadowStrength < 0.0:
        shadowStrength = -shadowStrength

    bottomCoef = RwFastRealToUInt32((1.0 - shadowStrength) * 255.0)

    if enableFading:
        fadeCoef = (255.0 - 96.0 * (fadeDist / objectRadius))

        if fadeCoef < 0:
            fadeCoef = 0

        bottomCoef += fadeCoef

        if bottomCoef > 255:
            bottomCoef = 255

        topCoef = ((255 + bottomCoef) / 2)
        topCoef += fadeCoef

        if topCoef > 255:
            topCoef = 255
    else:
        topCoef = bottomCoef

    ftopCoef = RwReal(topCoef) / 255.0
    fbottomCoef = RwReal(bottomCoef) / 255.0

    RwCameraSetRaster(camera, raster)

    if RwCameraBeginUpdate(camera):
        vx = [None] * 4  # was RwIm2DVertex[4]
        RwReal crw, crh
        camRas: "RwRaster" = None
        recipZ: "RwReal" = None

        camRas = RwCameraGetRaster(camera)
        crw = RwRasterGetWidth(camRas)
        crh = RwRasterGetHeight(camRas)
        recipZ = 1.0 / RwCameraGetNearClipPlane(camera)

        # the alpha value should 255, D3DTSS_TCI_CAMERASPACEPOSITION can get white color for a key color
        RwIm2DVertexSetScreenX(vx[0], 0.0)
        RwIm2DVertexSetScreenY(vx[0], 0.0)
        RwIm2DVertexSetScreenZ(vx[0], RwIm2DGetNearScreenZ())
        RwIm2DVertexSetRecipCameraZ(vx[0], recipZ)
        RwIm2DVertexSetIntRGBA(vx[0], Color.red, Color.green, Color.blue, 255)

        RwIm2DVertexSetScreenX(vx[1], 0.0)
        RwIm2DVertexSetScreenY(vx[1], crh)
        RwIm2DVertexSetScreenZ(vx[1], RwIm2DGetNearScreenZ())
        RwIm2DVertexSetRecipCameraZ(vx[1], recipZ)
        RwIm2DVertexSetIntRGBA(vx[1], Color.red, Color.green, Color.blue, 255)

        RwIm2DVertexSetScreenX(vx[2], crw)
        RwIm2DVertexSetScreenY(vx[2], 0.0)
        RwIm2DVertexSetScreenZ(vx[2], RwIm2DGetNearScreenZ())
        RwIm2DVertexSetRecipCameraZ(vx[2], recipZ)
        RwIm2DVertexSetIntRGBA(vx[2], Color.red, Color.green, Color.blue, 255)

        RwIm2DVertexSetScreenX(vx[3], crw)
        RwIm2DVertexSetScreenY(vx[3], crh)
        RwIm2DVertexSetScreenZ(vx[3], RwIm2DGetNearScreenZ())
        RwIm2DVertexSetRecipCameraZ(vx[3], recipZ)
        RwIm2DVertexSetIntRGBA(vx[3], Color.red, Color.green, Color.blue, 255)


        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
        RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)
        RwRenderStateSet(rwRENDERSTATEZTESTENABLE, False)
        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)
        RwRenderStateSet(rwRENDERSTATEALPHATESTFUNCTION, rwALPHATESTFUNCTIONALWAYS)
        RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDINVDESTCOLOR)
        RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDONE)

        RwIm2DRenderPrimitive(rwPRIMTYPETRISTRIP, vx, 4)

        RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)
        RwRenderStateSet(rwRENDERSTATEALPHATESTFUNCTION, rwALPHATESTFUNCTIONGREATER)
        RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
        RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

        RwCameraEndUpdate(camera)

    RwCameraSetRaster(camera, None)

    return True

def RenderIm2DRenderQuad(self, x1, y1, x2, y2, z, recipCamZ, uvOffset) -> "RwBool":
    vx = [None] * 4  # was RwIm2DVertex[4]

    #  Render an opaque white 2D quad at the given coordinates and
    #  spanning a whole texture.

    RwIm2DVertexSetScreenX(vx[0], x1)
    RwIm2DVertexSetScreenY(vx[0], y1)
    RwIm2DVertexSetScreenZ(vx[0], z)
    RwIm2DVertexSetIntRGBA(vx[0], 255, 255, 255, 255)
    RwIm2DVertexSetRecipCameraZ(vx[0], recipCamZ)
    RwIm2DVertexSetU(vx[0], uvOffset, recipCamZ)
    RwIm2DVertexSetV(vx[0], uvOffset, recipCamZ)

    RwIm2DVertexSetScreenX(vx[1], x1)
    RwIm2DVertexSetScreenY(vx[1], y2)
    RwIm2DVertexSetScreenZ(vx[1], z)
    RwIm2DVertexSetIntRGBA(vx[1], 255, 255, 255, 255)
    RwIm2DVertexSetRecipCameraZ(vx[1], recipCamZ)
    RwIm2DVertexSetU(vx[1], uvOffset, recipCamZ)
    RwIm2DVertexSetV(vx[1], 1.0 + uvOffset, recipCamZ)

    RwIm2DVertexSetScreenX(vx[2], x2)
    RwIm2DVertexSetScreenY(vx[2], y1)
    RwIm2DVertexSetScreenZ(vx[2], z)
    RwIm2DVertexSetIntRGBA(vx[2], 255, 255, 255, 255)
    RwIm2DVertexSetRecipCameraZ(vx[2], recipCamZ)
    RwIm2DVertexSetU(vx[2], 1.0 + uvOffset, recipCamZ)
    RwIm2DVertexSetV(vx[2], uvOffset, recipCamZ)

    RwIm2DVertexSetScreenX(vx[3], x2)
    RwIm2DVertexSetScreenY(vx[3], y2)
    RwIm2DVertexSetScreenZ(vx[3], z)
    RwIm2DVertexSetIntRGBA(vx[3], 255, 255, 255, 255)
    RwIm2DVertexSetRecipCameraZ(vx[3], recipCamZ)
    RwIm2DVertexSetU(vx[3], 1.0 + uvOffset, recipCamZ)
    RwIm2DVertexSetV(vx[3], 1.0 + uvOffset, recipCamZ)

    RwIm2DRenderPrimitive(rwPRIMTYPETRISTRIP, vx, 4)

    return True

def CreateAA(self, pDstRaster, pSrcRaster, pCam) -> "RwBool":
    size: "RwReal" = None
    uvOffset: "RwReal" = None
    recipCamZ: "RwReal" = None

    # This resamples the pSrcRaster into the pDstRaster which should
    # be half the size in both dimensions, using the pSrcRaster as a
    # texture and the pDstRaster as a rendering target. Bilinear filtering
    # achieves an anti-alias effect by averaging four pixels down into one.
    # A 'dummy' camera is required for the rendering which should
    # have a z-raster of the same size as the destination raster.

    size = RwRasterGetWidth(pDstRaster)
    uvOffset = dTEXEL_OFFSET / size
    recipCamZ = 1.0 / RwCameraGetFarClipPlane(pCam)

    RwCameraSetRaster(pCam, pDstRaster)
    if RwCameraBeginUpdate(pCam):
        RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDONE)
        RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDZERO)
        RwRenderStateSet(rwRENDERSTATEZTESTENABLE, False)
        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)
        RwRenderStateSet(rwRENDERSTATETEXTUREFILTER, rwFILTERLINEAR)
        RwRenderStateSet(rwRENDERSTATETEXTURERASTER, pSrcRaster)

        RenderIm2DRenderQuad(0.0, 0.0, size, size, RwIm2DGetFarScreenZ(), recipCamZ, uvOffset)

        RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)
        RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
        RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

        RwCameraEndUpdate(pCam)

    RwCameraSetRaster(pCam, None)

    return True

def CreateShadowRasterBlur(self, shadowRaster, tempRaster, camera, numPass) -> "RwBool":
    iPass: "RwUInt32" = None
    size: "RwReal" = None
    uvStep: "RwReal" = None
    recipCamZ: "RwReal" = None

    #
    # Blur the image in shadowRaster using tempRaster as a temporary
    # buffer (both should be the same size and created with
    # ShadowRasterCreate). A 2D immediate mode rendering method is used
    # which requires a 'dummy' camera to work with. This should have an
    # appropriately sized Z-raster.
    #
    # The technique used is one that will work on PS2 where methods of
    # blurring the alpha channel are limited, but will also work on other
    # platforms where color channels are used.
    #
    # It works by effectively blitting one raster into another but with
    # half a pixel offset in U and V so that bilinear filtering causes
    # each pixel to be an average of four from the source. This is
    # repeated with the opposite UV offset to increase the blur and
    # leave the texture with no net displacement. The overall effect is
    # equivalent to applying a 3x3 convolution matrix of
    #
    # 1 2 1
    # 2 4 2
    # 1 2 1

    size = RwRasterGetWidth(shadowRaster)
    uvStep = 1.0 / size
    recipCamZ = 1.0 / RwCameraGetFarClipPlane(camera)

    for iPass in range(0, numPass):
        RwCameraSetRaster(camera, tempRaster)
        if RwCameraBeginUpdate(camera):
            RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDONE)
            RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDZERO)
            RwRenderStateSet(rwRENDERSTATEZTESTENABLE, False)
            RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)
            RwRenderStateSet(rwRENDERSTATETEXTUREFILTER, rwFILTERLINEAR)
            RwRenderStateSet(rwRENDERSTATETEXTURERASTER, shadowRaster)

            RenderIm2DRenderQuad(0.0, 0.0, size, size, RwIm2DGetFarScreenZ(), recipCamZ, (dTEXEL_OFFSET + 0.5) * uvStep)

            RwCameraEndUpdate(camera)

        RwCameraSetRaster(camera, shadowRaster)
        if RwCameraBeginUpdate(camera):
            RwRenderStateSet(rwRENDERSTATETEXTURERASTER, tempRaster)

            RenderIm2DRenderQuad(0.0, 0.0, size, size, RwIm2DGetFarScreenZ(), recipCamZ, (dTEXEL_OFFSET - 0.5) * uvStep)

            RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
            RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)
            RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
            RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

            RwCameraEndUpdate(camera)

    RwCameraSetRaster(camera, None)

    return True

def IsCollidedInTex(self) -> "RwBool":
    POINT SPos, EPos
    SPos.x = dGET_MOUSE().GetCusPos().x
    SPos.y = dGET_MOUSE().GetCusPos().y
    EPos.x = dGET_MOUSE().GetCusPos().x + LONG(m_BrushRadius / 2.0)
    EPos.y = dGET_MOUSE().GetCusPos().y + LONG(m_BrushRadius / 2.0)

    if SPos.x >= 0 and SPos.x <= 512 and EPos.x >= 0 and EPos.x <= 512 and SPos.y >= 128 and SPos.y <= (512 + 128) and EPos.y >= 128 and EPos.y <= (512 + 128):
        return True

    return False

def UpdateSectorPSTex(self, vecSectors, _pNWFManager) -> None:
    if vecSectors.size() != 1 or not CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_PSTEX):
        return

    if dOKEY(DIK_LBRACKET):
        m_BrushRadius -= 1
        CLAMP(m_BrushRadius, 0, 30)

    if dOKEY(DIK_RBRACKET):
        m_BrushRadius += 1
        CLAMP(m_BrushRadius, 0, 30)

    pNtlPLObj = CNtlPLObject(vecSectors[0])
    vPosSectorMid = pNtlPLObj.GetPosition()
    iCurSecIdx = _pNWFManager.GetSectorIdx(vPosSectorMid)
    pNWSec = &_pNWFManager.m_pSectors[iCurSecIdx]
    pNtlWorldShadow = pNWSec.m_pNtlWorldShadow
    pTex2Edit = pNtlWorldShadow.m_pTexShadow
    iTexSize = RwRasterGetWidth(pTex2Edit.raster)

    if not pTex2Edit:
        return

    POINT SPos, EPos, MPos, RPos

    # Brush를 정확하게 표현할 방법이 없다. 현재는 텍셀 4개를 지우고 나중에 UI를 다시 구성하자.
    fRadius = 3.0
    if IsCollidedInTex():
        fRadius = m_BrushRadius
        SPos.x = dGET_MOUSE().GetCusPos().x - LONG(m_BrushRadius)
        SPos.y = dGET_MOUSE().GetCusPos().y - LONG(m_BrushRadius) - 128
        EPos.x = dGET_MOUSE().GetCusPos().x + LONG(m_BrushRadius)
        EPos.y = dGET_MOUSE().GetCusPos().y + LONG(m_BrushRadius)
        MPos.x = SPos.x + m_BrushRadius
        MPos.y = SPos.y + m_BrushRadius
    else:
        matLight: "RwMatrix" = None
        vScaling: "RwV3d" = None
        vTranslation: "RwV3d" = None
        RwMatrixInvert(matLight, pNtlWorldShadow.m_matLight)

        vScaling.x = vScaling.y = -0.5 / pNtlWorldShadow.m_CamViewWindowX
        vScaling.z = 1.0 / (pNtlWorldShadow.m_CamViewWindowX + pNtlWorldShadow.m_CamViewWindowX)
        RwMatrixScale(matLight, vScaling, rwCOMBINEPOSTCONCAT)

        vTranslation.x = vTranslation.y = 0.5
        vTranslation.z = 0.0
        RwMatrixTranslate(matLight, vTranslation, rwCOMBINEPOSTCONCAT)

        vTemp: "RwV3d" = None
        RwV3dTransformPoint(vTemp, dGET_COLLISION_INFO().RayIntersectionPt4Terrain, matLight)

        MPos.x = RwInt32(vTemp.x * 512)
        MPos.y = RwInt32(vTemp.y * 512)
        SPos.x = RwInt32(MPos.x - fRadius)
        SPos.y = RwInt32(MPos.y - fRadius)
        EPos.x = RwInt32(MPos.x + fRadius)
        EPos.y = RwInt32(MPos.y + fRadius)

    if dGET_MOUSE().GetLBOnce():
        vecPointBuffer: "vector<POINT>" = None
        for i in range(SPos.y, EPos.y + 1):
            if i <= 0 or i > 512:
                continue

            for j in range(SPos.x, EPos.x + 1):
                if j <= 0 or j > 512:
                    continue

                Distance = sqrtf(((j - MPos.x) * (j - MPos.x)) + ((i - MPos.y) * (i - MPos.y)))
                if Distance > fRadius:
                    continue

                RPos.x = ( (j * iTexSize) / 512.0)
                RPos.y = ( (i * iTexSize) / 512.0)

                bSame = False
                while True:  # was: for(unsigned int k = 0; k < vecPointBuffer.size(); ++k)  TODO(snake): figure out what this loop does
                    if vecPointBuffer[k].x == RPos.x and vecPointBuffer[k].y == RPos.y:
                        bSame = True
                        break

                if not bSame:
                    vecPointBuffer.push_back(RPos)
        for i in range(0, vecPointBuffer.size()):
            GetNtlResourceManager().SetColor(pTex2Edit, m_Opacity, vecPointBuffer[i])

        vecPointBuffer.clear()

    # update cursor
    CurPos: "POINT" = None
    CurPos.x = dGET_MOUSE().GetCusPos().x
    CurPos.y = dGET_MOUSE().GetCusPos().y

    recipCameraZ = 1.0 / RwCameraGetNearClipPlane(CNtlPLGlobal.m_RwCamera)

    RwIm2DVertexSetScreenX(m_PSTexBrush[0], CurPos.x - m_BrushRadius - 0.5)
    RwIm2DVertexSetScreenY(m_PSTexBrush[0], CurPos.y - m_BrushRadius - 0.5)
    RwIm2DVertexSetScreenZ(m_PSTexBrush[0], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_PSTexBrush[0], recipCameraZ)
    RwIm2DVertexSetU(m_PSTexBrush[0], 0, recipCameraZ)
    RwIm2DVertexSetV(m_PSTexBrush[0], 0, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_PSTexBrush[0], 255, 255, 255, 222)

    RwIm2DVertexSetScreenX(m_PSTexBrush[1], CurPos.x - m_BrushRadius - 0.5)
    RwIm2DVertexSetScreenY(m_PSTexBrush[1], CurPos.y + m_BrushRadius - 0.5)
    RwIm2DVertexSetScreenZ(m_PSTexBrush[1], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_PSTexBrush[1], recipCameraZ)
    RwIm2DVertexSetU(m_PSTexBrush[1], 0, recipCameraZ)
    RwIm2DVertexSetV(m_PSTexBrush[1], 1, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_PSTexBrush[1], 255, 255, 255, 222)

    RwIm2DVertexSetScreenX(m_PSTexBrush[2], CurPos.x + m_BrushRadius - 0.5)
    RwIm2DVertexSetScreenY(m_PSTexBrush[2], CurPos.y - m_BrushRadius - 0.5)
    RwIm2DVertexSetScreenZ(m_PSTexBrush[2], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_PSTexBrush[2], recipCameraZ)
    RwIm2DVertexSetU(m_PSTexBrush[2], 1, recipCameraZ)
    RwIm2DVertexSetV(m_PSTexBrush[2], 0, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_PSTexBrush[2], 255, 255, 255, 222)

    RwIm2DVertexSetScreenX(m_PSTexBrush[3], CurPos.x + m_BrushRadius - 0.5)
    RwIm2DVertexSetScreenY(m_PSTexBrush[3], CurPos.y + m_BrushRadius - 0.5)
    RwIm2DVertexSetScreenZ(m_PSTexBrush[3], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetRecipCameraZ(m_PSTexBrush[3], recipCameraZ)
    RwIm2DVertexSetU(m_PSTexBrush[3], 1, recipCameraZ)
    RwIm2DVertexSetV(m_PSTexBrush[3], 1, recipCameraZ)
    RwIm2DVertexSetIntRGBA(m_PSTexBrush[3], 255, 255, 255, 222)

    CreateUITex()
#
# VOID CNtlWorldShadowManager::CreateDoodadSPS(CNtlPLObject* _pNPObj, RwV3d& _Pos, sNTL_WORLD_SHADOW_PARAM& _NtlWorldShadowParam, CNtlWorldFieldManager* _pNWFManager)
# {
# ENTITY_ATOMIC_VEC*		_pEAV	= _pNPObj->GetAtomicList();
# ENTITY_ATOMIC_VEC_ITER	_The	= _pEAV->begin();
# while(_The != _pEAV->end())
# {
# RpAtomic*	pCurAtom	= (*_The)->pData;
# RwInt32		TexSize		= static_cast<RwInt32>(RpNtlAtomicGetMultiTextureSize(pCurAtom));
#
# if(!(RpNtlAtomicGetFlag(pCurAtom) & NTL_SHADOW_MAP))
# {
# _The++;
# continue;
# }
#
# // prepare stuff
# RwInt32 CamTexSize		= TexSize << 1;
# RwInt32 IPCamTexSize	= TexSize;
# CNtlWorldSector* pNWSec = &_pNWFManager->m_pSectors[_pNWFManager->GetSectorIdx(_Pos)];
#
# // create camera textures
# CreateShadowCamera(CamTexSize);
# CreateShadowCameraIP(IPCamTexSize);
#
# SetShadowCameraDir(pNWSec->m_pNtlWorldShadow->m_matLight);
#
# // extend a frustum to include the atomic properly
# SetShadowCameraFrustum(1.1f * pNWSec->m_pAtomic->boundingSphere.radius);
#
# // position the shadow camera to the proper position
# SetShadowCameraCenter(pNWSec->m_pAtomic->boundingSphere.center);
#
# // add the shadow camera to the world
# RpWorldAddCamera(CNtlPLGlobal::m_pRpWorld, m_pCam);
#
# // main raster
# m_pShadowCameraRaster = RwRasterCreate(CamTexSize, CamTexSize, 0, rwRASTERTYPECAMERATEXTURE);
# RwCameraSetRaster(m_pCam, m_pShadowCameraRaster);
#
# // create a render2surface; camera textures
# m_pR2S = RwTextureCreate(NULL);
# RwTextureSetRaster(m_pR2S, m_pShadowCameraRaster);
# RwTextureSetFilterMode(m_pR2S, rwFILTERLINEAR);
# RwTextureSetAddressing(m_pR2S, rwTEXTUREADDRESSCLAMP);
#
# // render all atomics at the sector including neighbors
# RenderAtR2S(_Pos, _NtlWorldShadowParam, _pNWFManager, static_cast<CNtlPLObject*>(RpNtlAtomicGetData(pCurAtom)));
#
# // image processing step
# RwRaster* ShadowRenderRaster;
#
# // 1. create rasters for processed images; anti-alias
# m_pShadowCameraRasterAA = RwRasterCreate(IPCamTexSize, IPCamTexSize, 0, rwRASTERTYPECAMERATEXTURE);
# CreateAA(m_pShadowCameraRasterAA, m_pShadowCameraRaster, m_pIPCam);
# ShadowRenderRaster = m_pShadowCameraRasterAA;
#
# // 2. blur
# if(_NtlWorldShadowParam._BlurPass)
# {
# m_pShadowCameraRasterBlur = RwRasterCreate(IPCamTexSize, IPCamTexSize, 0, rwRASTERTYPECAMERATEXTURE);
# CreateShadowRasterBlur(ShadowRenderRaster, m_pShadowCameraRasterBlur, m_pIPCam, _NtlWorldShadowParam._BlurPass);
# }
#
# // 3. fade effect
# RenderRasterFade(m_pIPCam, ShadowRenderRaster, pNWSec->m_pAtomic->boundingSphere.radius, pNWSec->m_pAtomic->boundingSphere.radius, _NtlWorldShadowParam._Fade, _NtlWorldShadowParam._RGBA);
# RwTextureSetRaster(m_pR2S, ShadowRenderRaster);
#
# // clone sector's shadow maps from camera textures
# RwTexture* pTex = CNtlPLResourceManager::GetInstance()->CreateTexture(Helper_AtomicName(pCurAtom), TexSize, TexSize, dNTL_SPLAT_ALPHA_SIZE, rwRASTERFORMAT8888);
# RwTextureSetAddressing(pTex, rwTEXTUREADDRESSCLAMP);
# RwTextureSetFilterMode(pTex, rwFILTERLINEAR);
# CNtlPLResourceManager::GetInstance()->CopyRaster(m_pR2S, pTex);
# RpNtlAtomicSetMultiTexture(pCurAtom, pTex);
#
# #ifdef dNTL_WORLD_TOOL_MODE
#
# pNWSec->m_pNtlWorldShadow->UpdateSParam4Doodads(_NtlWorldShadowParam);
#
# #endif
# // delete all shadow objects
# DeleteShadowObj();
#
# _The++;
# }
# }
def CreateDoodadSPS(self, _pNPObj, _Pos, _NtlWorldShadowParam, _pNWFManager) -> "VOID":
    _pEAV = _pNPObj.GetAtomicList()
    _The = _pEAV.begin()
    while _The != _pEAV.end():
        pCurAtom = (*_The).pData
        TexSize = RwInt32(RpNtlAtomicGetUserDatU16(pCurAtom))
        pPSUser = CNtlWorldShadow(RpNtlAtomicGetUserDat(pCurAtom))
        FScaleUser = RwReal(RpNtlAtomicGetUserDatReal(pCurAtom))

        if not (RpNtlAtomicGetFlag(pCurAtom) & NTL_SHADOW_MAP):
            _The += 1
            continue

        # destroy the user data and recreate if exists
        if pPSUser:
            NTL_DELETE(pPSUser)
            RpNtlAtomicSetUserDat(pCurAtom, None)

        pPSUser = NTL_NEW CNtlWorldShadow

        # prepare stuff
        CamTexSize = TexSize << 1
        IPCamTexSize = TexSize
        pNWSec = &_pNWFManager.m_pSectors[_pNWFManager.GetSectorIdx(_Pos)]

        # create camera textures
        CreateShadowCamera(CamTexSize)
        CreateShadowCameraIP(IPCamTexSize)

        # create light matrices
        pPSUser.Create(_NtlWorldShadowParam._LightDir)

        SetShadowCameraDir(pPSUser.m_matLight)

        # extend a frustum to include the atomic properly
        DBO_TRACE(FScaleUser > 0.0, "mest be positive.")

        SetShadowCameraFrustum(1.1 * pCurAtom.worldBoundingSphere.radius * FScaleUser)

        # position the shadow camera to the proper position
        SetShadowCameraCenter(pCurAtom.worldBoundingSphere.center)

        # add the shadow camera to the world
        RpWorldAddCamera(CNtlPLGlobal.m_pRpWorld, m_pCam)

        # main raster
        m_pShadowCameraRaster = RwRasterCreate(CamTexSize, CamTexSize, 0, rwRASTERTYPECAMERATEXTURE)
        RwCameraSetRaster(m_pCam, m_pShadowCameraRaster)

        # create a render2surface; camera textures
        m_pR2S = RwTextureCreate(None)
        DBO_ASSERT(m_pR2S, "Texture create failed.")

        RwTextureSetRaster(m_pR2S, m_pShadowCameraRaster)
        RwTextureSetFilterMode(m_pR2S, rwFILTERLINEAR)
        RwTextureSetAddressing(m_pR2S, rwTEXTUREADDRESSCLAMP)

        # render all atomics at the sector including neighbors
        RenderAtR2S(_Pos, _NtlWorldShadowParam, _pNWFManager, CNtlPLObject(RpNtlAtomicGetData(pCurAtom)))

        # image processing step
        ShadowRenderRaster: "RwRaster" = None

        # 1. create rasters for processed images; anti-alias
        m_pShadowCameraRasterAA = RwRasterCreate(IPCamTexSize, IPCamTexSize, 0, rwRASTERTYPECAMERATEXTURE)
        CreateAA(m_pShadowCameraRasterAA, m_pShadowCameraRaster, m_pIPCam)
        ShadowRenderRaster = m_pShadowCameraRasterAA

        # 2. blur
        if _NtlWorldShadowParam._BlurPass:
            m_pShadowCameraRasterBlur = RwRasterCreate(IPCamTexSize, IPCamTexSize, 0, rwRASTERTYPECAMERATEXTURE)
            CreateShadowRasterBlur(ShadowRenderRaster, m_pShadowCameraRasterBlur, m_pIPCam, _NtlWorldShadowParam._BlurPass)

        # 3. fade effect
        RenderRasterFade(m_pIPCam, ShadowRenderRaster, pCurAtom.worldBoundingSphere.radius, pCurAtom.worldBoundingSphere.radius, _NtlWorldShadowParam._Fade, _NtlWorldShadowParam._RGBA)
        RwTextureSetRaster(m_pR2S, ShadowRenderRaster)

        # clone sector's shadow maps from camera textures
        pPSUser.m_pTexShadow = CNtlPLResourceManager.GetInstance().CreateTexture(Helper_AtomicName(pCurAtom), TexSize, TexSize, dNTL_SPLAT_ALPHA_SIZE, rwRASTERFORMAT8888)
        RwTextureSetAddressing(pPSUser.m_pTexShadow, rwTEXTUREADDRESSCLAMP)
        RwTextureSetFilterMode(pPSUser.m_pTexShadow, rwFILTERLINEAR)
        CNtlPLResourceManager.GetInstance().CopyRaster(m_pR2S, pPSUser.m_pTexShadow)

        # camera view window x; radius
        pPSUser.m_CamViewWindowX = RwCameraGetViewWindow(m_pCam).x

        # light matrix
        RwMatrixCopy(pPSUser.m_matLight, RwFrameGetMatrix(RwCameraGetFrame(m_pCam)))

        RpNtlAtomicSetUserDat(pCurAtom, pPSUser)

        # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)

        pNWSec.m_pNtlWorldShadow.UpdateSParam4Doodads(_NtlWorldShadowParam)

        # #endif
        # delete all shadow objects
        DeleteShadowObj()

        _The += 1

def CreateDoodadShadow(self, _Pos, _NtlWorldShadowParam, _pNWFManager) -> "RwBool":
    pNeighborSecMap = [None] * 9  # was CNtlWorldSector[9]
    pNPObj: "CNtlPLObject" = None

    # get the doodads which's got shadow info.
    GetNeighborSecMap(_Pos, _pNWFManager, pNeighborSecMap)

    if pNeighborSecMap[0]:
        m_vecShadowDoodads.clear()

        for j in range(0, pNeighborSecMap[0].m_vecNtlPLEntityOrnament.size()):
            pNPObj = CNtlPLObject(pNeighborSecMap[0].m_vecNtlPLEntityOrnament[j])
            if pNPObj.GetEnableGenShadowMap():
                m_vecShadowDoodads.push_back(pNPObj)
    else:
        return True

    # create shadow for each doodad which's got a shoadow info
    for i in range(0, m_vecShadowDoodads.size()):
        Pos = m_vecShadowDoodads[i].GetPosition()
        CreateDoodadSPS(m_vecShadowDoodads[i], Pos, _NtlWorldShadowParam, _pNWFManager)

    return True

def DeleteDoodadShadow(self, _Pos, _NtlWorldShadowParam, _pNWFManager) -> "RwBool":
    SectorIdx = _pNWFManager.GetSectorIdx(_Pos)
    pCurSector = &_pNWFManager.m_pSectors[SectorIdx]

    for i in range(0, RwInt32(pCurSector.m_vecNtlPLEntityOrnament.size())):
        (CNtlPLObject(pCurSector.m_vecNtlPLEntityOrnament[i])).DeleteDoodadShadow()

    # #ifdef dNTL_WORLD_TOOL_MODE

    NTL_DELETE(pCurSector.m_pNtlWorldShadow.m_pNtlWorldShadowParam4Doodads)

    # #endif

    return True

def Create(self, _Pos, _NtlWorldShadowParam, _pNWFManager) -> "RwBool":
    CamTexSize = _NtlWorldShadowParam._TexSize << 1
    IPCamTexSize = _NtlWorldShadowParam._TexSize
    pNWSec = &_pNWFManager.m_pSectors[_pNWFManager.GetSectorIdx(_Pos)]

    # create camera textures
    CreateShadowCamera(CamTexSize)
    CreateShadowCameraIP(IPCamTexSize)

    # create a shadow light matrix
    pNWSec.m_pNtlWorldShadow.Create(_NtlWorldShadowParam._LightDir)

    # update the shadow camera to make the same direction of the light
    SetShadowCameraDir(pNWSec.m_pNtlWorldShadow.m_matLight)

    # extend a frustum to include the atomic properly
    SetShadowCameraFrustum(1.1 * pNWSec.m_pAtomic.boundingSphere.radius * 1.0)

    # position the shadow camera to the proper position
    SetShadowCameraCenter(pNWSec.m_pAtomic.boundingSphere.center)

    # add the shadow camera to the world
    RpWorldAddCamera(CNtlPLGlobal.m_pRpWorld, m_pCam)

    # main raster
    m_pShadowCameraRaster = RwRasterCreate(CamTexSize, CamTexSize, 0, rwRASTERTYPECAMERATEXTURE)
    RwCameraSetRaster(m_pCam, m_pShadowCameraRaster)

    # create a render2surface; camera textures
    m_pR2S = RwTextureCreate(None)
    DBO_ASSERT(m_pR2S, "Texture create failed.")

    RwTextureSetRaster(m_pR2S, m_pShadowCameraRaster)
    RwTextureSetFilterMode(m_pR2S, rwFILTERLINEAR)
    RwTextureSetAddressing(m_pR2S, rwTEXTUREADDRESSCLAMP)

    # render all atomics at the sector including neighbors
    RenderAtR2S(_Pos, _NtlWorldShadowParam, _pNWFManager)

    # image processing step
    ShadowRenderRaster: "RwRaster" = None

    # 1. create rasters for processed images; anti-alias
    m_pShadowCameraRasterAA = RwRasterCreate(IPCamTexSize, IPCamTexSize, 0, rwRASTERTYPECAMERATEXTURE)
    CreateAA(m_pShadowCameraRasterAA, m_pShadowCameraRaster, m_pIPCam)
    ShadowRenderRaster = m_pShadowCameraRasterAA

    # 2. blur
    if _NtlWorldShadowParam._BlurPass:
        m_pShadowCameraRasterBlur = RwRasterCreate(IPCamTexSize, IPCamTexSize, 0, rwRASTERTYPECAMERATEXTURE)
        CreateShadowRasterBlur(ShadowRenderRaster, m_pShadowCameraRasterBlur, m_pIPCam, _NtlWorldShadowParam._BlurPass)

    # 3. fade effect
    RenderRasterFade(m_pIPCam, ShadowRenderRaster, pNWSec.m_pAtomic.boundingSphere.radius * 1.0, pNWSec.m_pAtomic.boundingSphere.radius * 1.0, _NtlWorldShadowParam._Fade, _NtlWorldShadowParam._RGBA)
    RwTextureSetRaster(m_pR2S, ShadowRenderRaster)

    # clone sector's shadow maps from camera textures
    if pNWSec.m_pNtlWorldShadow.m_pTexShadow:
        RwTextureDestroy(pNWSec.m_pNtlWorldShadow.m_pTexShadow)
        pNWSec.m_pNtlWorldShadow.m_pTexShadow = None
    pNWSec.m_pNtlWorldShadow.m_pTexShadow = CNtlPLResourceManager.GetInstance().CreateTexture( "ShadowMap", IPCamTexSize, IPCamTexSize, 32, rwRASTERFORMAT8888)

    RwTextureSetFilterMode(pNWSec.m_pNtlWorldShadow.m_pTexShadow, rwFILTERLINEAR)
    RwTextureSetAddressing(pNWSec.m_pNtlWorldShadow.m_pTexShadow, rwTEXTUREADDRESSCLAMP)

    CNtlPLResourceManager.GetInstance().CopyRaster(m_pR2S, pNWSec.m_pNtlWorldShadow.m_pTexShadow)

    # camera view window x; radius
    pNWSec.m_pNtlWorldShadow.m_CamViewWindowX = RwCameraGetViewWindow(m_pCam).x

    # light matrix
    RwMatrixCopy(pNWSec.m_pNtlWorldShadow.m_matLight, RwFrameGetMatrix(RwCameraGetFrame(m_pCam)))

    # #ifdef dNTL_WORLD_TOOL_MODE

    pNWSec.m_pNtlWorldShadow.UpdateSParam(_NtlWorldShadowParam)

    # #endif

    # delete all shadow objects
    DeleteShadowObj()

    return True

def Delete(self, _Pos, _NtlWorldShadowParam, _pNWFManager) -> "RwBool":
    pNWSec = &_pNWFManager.m_pSectors[_pNWFManager.GetSectorIdx(_Pos)]

    pNWSec.DeleteShadow()

    return True

def DeleteShadowObj(self) -> "RwBool":
    if m_pCam:
        RpWorldRemoveCamera(CNtlPLGlobal.m_pRpWorld, m_pCam)
        DeleteShadowCamera(m_pCam)
        m_pCam = None

    if m_pIPCam:
        DeleteShadowCamera(m_pIPCam)
        m_pIPCam = None

    if m_pShadowCameraRaster:
        RwRasterDestroy(m_pShadowCameraRaster)
        m_pShadowCameraRaster = None

    if m_pShadowCameraRasterAA:
        RwRasterDestroy(m_pShadowCameraRasterAA)
        m_pShadowCameraRasterAA = None

    if m_pShadowCameraRasterBlur:
        RwRasterDestroy(m_pShadowCameraRasterBlur)
        m_pShadowCameraRasterBlur = None

    if m_pR2S:
        RwTextureSetRaster(m_pR2S, None)
        RwTextureDestroy(m_pR2S)
        m_pR2S = None

    return True

def RenderTexPanel(self, vecSectors, _pNWFManager) -> None:
    pNtlPLObj: "CNtlPLObject" = None
    PosSectorMid: "RwV3d" = None
    CurSecIdx: "RwInt32" = None

    pNtlPLObj = CNtlPLObject(vecSectors[0])
    PosSectorMid = pNtlPLObj.GetPosition()
    CurSecIdx = _pNWFManager.GetSectorIdx(PosSectorMid)

    UpdateAlphaState(True)

    RwD3D9SetTexture(_pNWFManager.m_pSectors[CurSecIdx].m_pNtlWorldShadow.m_pTexShadow, 0)
    RwIm2DRenderPrimitive(rwPRIMTYPETRISTRIP, m_UITex, 4)

    RwD3D9SetTexture(m_pPSTexBrush, 0)
    RwIm2DRenderPrimitive(rwPRIMTYPETRISTRIP, m_PSTexBrush, 4)

    UpdateAlphaState(False)

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def CreateShadowProp(self, _Pos, _NtlWorldShadowParam, _pNWFManager) -> "RwBool":
    pNWSec = &_pNWFManager.m_pSectors[_pNWFManager.GetSectorIdx(_Pos)]

    if not pNWSec.m_pNtlWorldShadow.m_pTexShadow:
        return False

    CamTexSize = dGET_WORLD_PARAM().WorldSectorSize
    pWorldShadow = pNWSec.m_pNtlWorldShadow

    CreateShadowCamera(CamTexSize)

    pfrmCam = RwCameraGetFrame(m_pCam)
    pmatCam = RwFrameGetMatrix(pfrmCam)
    CNtlMath.MathRwV3dAssign(RwMatrixGetAt(pmatCam), 0.0, -1.0, 0.0)
    CNtlMath.MathRwV3dAssign(RwMatrixGetRight(pmatCam), 1.0, 0.0, 0.0)
    CNtlMath.MathRwV3dAssign(RwMatrixGetUp(pmatCam), 0.0, 0.0, 1.0)
    RwFrameUpdateObjects(pfrmCam)

    SetShadowCameraFrustum(RwReal(dGET_WORLD_PARAM().WorldSectorSize / 2))
    SetShadowCameraCenter(pNWSec.m_pAtomic.worldBoundingSphere.center)

    RpWorldAddCamera(CNtlPLGlobal.m_pRpWorld, m_pCam)

    m_pShadowCameraRaster = RwRasterCreate(CamTexSize, CamTexSize, 0, rwRASTERTYPECAMERATEXTURE)
    RwCameraSetRaster(m_pCam, m_pShadowCameraRaster)

    m_pR2S = RwTextureCreate(None)
    DBO_ASSERT(m_pR2S, "Texture create failed.")

    RwTextureSetRaster(m_pR2S, m_pShadowCameraRaster)
    RwTextureSetFilterMode(m_pR2S, rwFILTERLINEAR)
    RwTextureSetAddressing(m_pR2S, rwTEXTUREADDRESSCLAMP)

    pCameraBK = CNtlPLGlobal.m_RwCamera
    CNtlPLGlobal.m_RwCamera = m_pCam

    bgColor = [255, 255, 255, 0]
    if RwCameraClear(m_pCam, bgColor, rwCAMERACLEARZ | rwCAMERACLEARIMAGE):
        if RwCameraBeginUpdate(m_pCam):
            # Shadow Map Render : Start
            if pNWSec.m_pAtomic:
                pNWSec.m_pNtlWorldShadow.Update()
                RxD3D9AllInOneSetLightingCallBack(g_pNodeWorld, None)
                RxD3D9AllInOneSetRenderCallBack(g_pNodeWorld, ShadowPropRenderCallback)
                RpAtomicRender(pNWSec.m_pAtomic)
            # ShadowMapEnd

            # Self Shadow Object : Start
            pNeighborSecMap = [None] * 9  # was CNtlWorldSector[9]
            removeFlags = rxGEOMETRY_PRELIT | rxGEOMETRY_MODULATE | rxGEOMETRY_TEXTURED | rxGEOMETRY_TEXTURED2
            GetNeighborSecMap(_Pos, _pNWFManager, pNeighborSecMap)

            for i in range(0, 1):
                if pNeighborSecMap[i]:
                    g_vecLightColorBK.clear()
                    g_vecLightColorBKCnt = 0

                    # All Light In Sector -> Color White
                    RpWorldSectorForAllLights(pNeighborSecMap[i].m_pWorldSector, WhiteLightCallback, None)
                        for j in range(0, pNeighborSecMap[i].m_vecNtlPLEntityOrnament.size()):
                            pNPObj = CNtlPLObject(pNeighborSecMap[i].m_vecNtlPLEntityOrnament[j])
                            if pNPObj.GetEnableGenShadowMap():
                                g_vecAtomicFlagsBK.clear()
                                g_vecAtomicFlagsBKCnt = 0

                                # Geometry Flag Set : rxGEOMETRY_PRELIT | rxGEOMETRY_TEXTURED
                                RpClumpForAllAtomics(pNPObj.GetClump(), RemoveAtomicFlags, removeFlags)
                                    iCullFlags = pNPObj.GetCullFlags()

                                    pNPObj.SetCullFlags(None)
                                    pNPObj.Render()
                                    pNPObj.SetCullFlags(iCullFlags)
                                # Geometry Flag Restore
                                RpClumpForAllAtomics(pNPObj.GetClump(), RestoreAtomicFlags, None)
                    # Restore Light Color
                    RpWorldSectorForAllLights(pNeighborSecMap[i].m_pWorldSector, RestoreLightCallback, None)
            # Self Shadow Object : End

            RwCameraEndUpdate(m_pCam)

    CNtlPLGlobal.m_RwCamera = pCameraBK

    #m_pR2S -> SetShadow Property
    vTilePos: "RwV3d" = None
    vTilePos.x = pNWSec.DatumPoint.x + RwReal(dGET_WORLD_PARAM().WorldSectorSize / 2) - RwReal(dGET_WORLD_PARAM().WorldSectorTileSize / 2)
    vTilePos.y = pNWSec.DatumPoint.y
    vTilePos.z = pNWSec.DatumPoint.z + RwReal(dGET_WORLD_PARAM().WorldSectorSize / 2) - RwReal(dGET_WORLD_PARAM().WorldSectorTileSize / 2)

    iIdx = 0
    vTempPos = vTilePos
    while True:  # was: for(RwReal z = vTilePos.z; z > pNWSec->DatumPoint.z - static_cast<RwReal>(dGET_WORLD_PARAM()->WorldSectorSize / 2); z -= static_cast<RwReal>(dGET_WORLD_PARAM()->WorldSectorTileSize))  TODO(snake): figure out what this loop does
        vTempPos.z = z
        while True:  # was: for(RwReal x = vTilePos.x; x > pNWSec->DatumPoint.x - static_cast<RwReal>(dGET_WORLD_PARAM()->WorldSectorSize / 2); x -= static_cast<RwReal>(dGET_WORLD_PARAM()->WorldSectorTileSize))  TODO(snake): figure out what this loop does
            vTempPos.x = x
            bIsShadow = CheckShadowFilter(m_pR2S, iIdx += 1, dGET_WORLD_PARAM().WorldSectorTileSize, _NtlWorldShadowParam._RGBA, 0.75)
            SetShadowProp(vTempPos, bIsShadow, _pNWFManager)

    # #ifdef dNTL_WORLD_TOOL_MODE

    pNWSec.m_pNtlWorldShadow.UpdateSParam(_NtlWorldShadowParam)

    # #endif

    DeleteShadowObj()
    return True

def DeleteShadowProp(self, _Pos, _NtlWorldShadowParam, _pNWFManager) -> "RwBool":
    pNWSec = &_pNWFManager.m_pSectors[_pNWFManager.GetSectorIdx(_Pos)]

    vTilePos: "RwV3d" = None
    vTilePos.x = pNWSec.DatumPoint.x + RwReal(dGET_WORLD_PARAM().WorldSectorSize / 2) - RwReal(dGET_WORLD_PARAM().WorldSectorTileSize / 2)
    vTilePos.y = pNWSec.DatumPoint.y
    vTilePos.z = pNWSec.DatumPoint.z + RwReal(dGET_WORLD_PARAM().WorldSectorSize / 2) - RwReal(dGET_WORLD_PARAM().WorldSectorTileSize / 2)

    vTempPos = vTilePos
    while True:  # was: for(RwReal z = vTilePos.z; z > pNWSec->DatumPoint.z - static_cast<RwReal>(dGET_WORLD_PARAM()->WorldSectorSize / 2); z -= static_cast<RwReal>(dGET_WORLD_PARAM()->WorldSectorTileSize))  TODO(snake): figure out what this loop does
        vTempPos.z = z
        while True:  # was: for(RwReal x = vTilePos.x; x > pNWSec->DatumPoint.x - static_cast<RwReal>(dGET_WORLD_PARAM()->WorldSectorSize / 2); x -= static_cast<RwReal>(dGET_WORLD_PARAM()->WorldSectorTileSize))  TODO(snake): figure out what this loop does
            vTempPos.x = x
            SetShadowProp(vTempPos, False, _pNWFManager)

    return True

def UpdateParam(self, _Pos, _NtlWorldShadowParam, _pNWFManager) -> "RwBool":
    pNWSec = &_pNWFManager.m_pSectors[_pNWFManager.GetSectorIdx(_Pos)]

    if not pNWSec.m_pNtlWorldShadow.m_pTexShadow:
        return False

    # #ifdef dNTL_WORLD_TOOL_MODE

    pNWSec.m_pNtlWorldShadow.UpdateSParam(_NtlWorldShadowParam)

    # #endif

    return True


def CheckShadowFilter(self, pTexture, iIdx, iSize, rgbaShadow, fShadowPer) -> "RwBool":
    iCase = 0

    if not pTexture:
        return False

    iRwTexW = RwRasterGetWidth(pTexture.raster)
    iRwTexH = RwRasterGetHeight(pTexture.raster)

    iNum = iRwTexW / iSize

    iPosY = (iIdx / iNum) * iSize
    iPosX = (iIdx % iNum) * iSize
    iCheck = 0

    pDest: "DWORD" = None
    texel: "DWORD" = None
    pBits = RwRasterLock(pTexture.raster, 0, rwRASTERLOCKREAD)
        for y in range(iPosY, iPosY + iSize):
            for x in range(iPosX, iPosX + iSize):
                pDest = pBits + iRwTexW * y + x
                texel = (*pDest)

                A = ((texel & 0xff000000) >> 24)
                R = ((texel & 0x00ff0000) >> 16)
                G = ((texel & 0x0000ff00) >> 8)
                B = ((texel & 0x000000ff) >> 0)

                fGrayOri = (RwReal(rgbaShadow.red) * 0.299) + (RwReal(rgbaShadow.green) * 0.587) + (RwReal(rgbaShadow.blue) * 0.114)
                fGrayTex = (RwReal(R) * 0.299) + (RwReal(G) * 0.587) + (RwReal(B) * 0.114)
                if fGrayOri + ((255.0 - fGrayOri) * 0.5) >= fGrayTex:
                    iCheck += 1
    RwRasterUnlock(pTexture.raster)

    # 위에서 그림자가 아닌 영역을 체크했으므로, 여기서는 그림자 아닌 영역 기준으로 바꾸서 체크한다.
    if RwReal(iCheck) / RwReal(iSize * iSize) >= fShadowPer:
        return True
    return False

def SetShadowProp(self, vTilePos, bIsShadow, _pNWFManager) -> None:
    pFields = CNtlWorldField(_pNWFManager.GetFields())
    iFieldIdx = _pNWFManager.GetFieldIdx(vTilePos)

    SPos = pFields[iFieldIdx].GetSPos()
    XMoveCnt = RwInt32(abs(vTilePos.x - SPos.x)) / dGET_WORLD_PARAM().WorldSectorTileSize
    ZMoveCnt = RwInt32(abs(vTilePos.z - SPos.z)) / dGET_WORLD_PARAM().WorldSectorTileSize
    PosBitFlag = XMoveCnt + (ZMoveCnt * (dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldFieldSectorNum))

    if bIsShadow:
        pFields[iFieldIdx].GetProp()._pBitProp[PosBitFlag] |= 0x00008000; /*15 Normal Prop*/
    else:
        pFields[iFieldIdx].GetProp()._pBitProp[PosBitFlag] &= ~0x00008000; /*15 Normal Prop*/
