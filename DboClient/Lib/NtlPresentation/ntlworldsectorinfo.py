# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/ntlworldsectorinfo.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/ntlworldsectorinfo.cpp` (9446 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# ntlworldsectorinfo.h
#
# copyright (c) 2005 ntl-inc Ltd.
#
# author : woody1019
#
# purpose :
#


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ntlworldsectorinfo import *  # noqa: F403 (it is fine)
from ntlworldinterface import *  # noqa: F403 (it is fine)
from NtlWorldMaterialPlugin import *  # noqa: F403 (it is fine)
from ntlplresourcemanager import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlWorldSLManger import *  # noqa: F403 (it is fine)
from NtlWorldSector import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPLWater import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlWorldShadow import *  # noqa: F403 (it is fine)
from NtlInstanceEffect import *  # noqa: F403 (it is fine)
from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)
from NtlPLSound import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)
from NtlPLSoftSpot import *  # noqa: F403 (it is fine)
from NtlPLShoreLine import *  # noqa: F403 (it is fine)
from NtlPLWorldDecal import *  # noqa: F403 (it is fine)
from NtlPLDecalVolume import *  # noqa: F403 (it is fine)
from NtlPLPlant import *  # noqa: F403 (it is fine)
from NtlPLWorldLight_Base import *  # noqa: F403 (it is fine)
from NtlPLWorldLight_Sphere import *  # noqa: F403 (it is fine)
from NtlPLWorldLight_Box import *  # noqa: F403 (it is fine)
from NtlPLOccluder_Base import *  # noqa: F403 (it is fine)
from NtlPLOccluder_Quad import *  # noqa: F403 (it is fine)
from NtlPLHeatHaze import *  # noqa: F403 (it is fine)
from NtlPLLightObject import *  # noqa: F403 (it is fine)
from NtlPLGameProperty import *  # noqa: F403 (it is fine)
from NtlPLDojo import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager4RwWorld import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

CNtlWorldSectorInfo* CNtlWorldSectorInfo.s_pInstance = None
RwBool CNtlWorldSectorInfo.s_bTrueFlag = True
RwBool CNtlWorldSectorInfo.s_bFalseFlag = False

def CreateInstance(self) -> "CNtlWorldSectorInfo":
    if s_pInstance == None:
        s_pInstance = NTL_NEW CNtlWorldSectorInfo
    return s_pInstance

def DestroyInstance(self) -> None:
    NTL_DELETE(s_pInstance)

def GetInstance(self) -> "CNtlWorldSectorInfo":
    return s_pInstance

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

# #ifdef dNTL_WORLD_TOOL_MODE
def NtlWorldSectorGeometryCreate(self, pNtlWorldSector) -> "RwBool":
    pGeometry: "RpGeometry" = None
    pMaterial: "RpMaterial" = None
    SurfProp: "RwSurfaceProperties" = None
    pMorphTarget: "RpMorphTarget" = None
    BoundingSphere: "RwSphere" = None
    pTexCoord: "RwTexCoords" = None
    pVList: "RwV3d" = None
    pTList: "RpTriangle" = None
    RwV2d SPos, EPos
    CurPtIndices = [None] * 4  # was RwInt16[4]
    pPrelights: "RwRGBA" = None
    RwInt32 m, n
    pDCPalette = pNtlWorldSector.m_pClrDiffusePalette

    # get sector pointer
    pNtlSector = dNTL_WORLD_LOCAL(pNtlWorldSector.m_pWorldSector, pNtlSector)

    # create geometry
    pGeometry = RpGeometryCreate(dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum, dGET_WORLD_PARAM().WorldSectorPolyNum, rpGEOMETRYPOSITIONS | rpGEOMETRYPRELIT | rpGEOMETRYTEXTURED)

    pPrelights = RpGeometryGetPreLightColors(pGeometry)

    # There's only one morph target, with index 0...
    pMorphTarget = RpGeometryGetMorphTarget(pGeometry, 0)

    # must be added 2 make a rw mesh
    pMaterial = RpMaterialCreate()
    SurfProp.ambient = 1.0
    SurfProp.diffuse = 1.0
    SurfProp.specular = 1.0
    RpMaterialSetSurfaceProperties(pMaterial, SurfProp)

    NtlWorldSectorMaterialExtensionCreate(pNtlSector, pMaterial)

    # create vertices & indices
    pVList = RpMorphTargetGetVertices(pMorphTarget)
    pTList = RpGeometryGetTriangles(pGeometry)
    pTexCoord = RpGeometryGetVertexTexCoords(pGeometry, rwTEXTURECOORDINATEINDEX0)

    SPos.x = pNtlWorldSector.m_pWorldSector.boundingBox.inf.x
    SPos.y = pNtlWorldSector.m_pWorldSector.boundingBox.inf.z
    EPos.x = pNtlWorldSector.m_pWorldSector.boundingBox.sup.x
    EPos.y = pNtlWorldSector.m_pWorldSector.boundingBox.sup.z

    # open default heightfield by 24bits raw file
    Result = [0,]
    strcpy_s(Result, dGET_WORLD_PARAM().CurWorkingFolderName)
    strcat_s(Result, NTL_MAX_DIR_PATH, "\\Tool\\SABER\\Texture\\Heightfield\\")
    strcat_s(Result, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldRAW)
    strcat_s(Result, NTL_MAX_DIR_PATH, ".raw")

    pFileNtlWorldHF: "FILE" = None
    .fopen_s(pFileNtlWorldHF, Result, "rb")

    DBO_ASSERT(pFileNtlWorldHF, "file open failed. (" << Result << ")")

    # 4 lod indexing
    NPosSXBy0 = (EPos.x + dGET_WORLD_PARAM().WorldSizeHalf)
    NPosEXBy0 = (SPos.x + dGET_WORLD_PARAM().WorldSizeHalf)
    CurRealPt: "RwInt32" = None

    # 占쏙옙占식억옙 占싼댐옙 占쏙옙占쏙옙占쏙옙 틀占쏙옙占쏙옙
    while True:  # was: for(int i = (RwInt32)SPos.y; i <= (RwInt32)EPos.y; i += dGET_WORLD_PARAM()->WorldSectorTileSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(int j = NPosSXBy0; j >= NPosEXBy0; j -= dGET_WORLD_PARAM()->WorldSectorTileSize)  TODO(snake): figure out what this loop does
            CurRealPt = (j - dGET_WORLD_PARAM().WorldSizeHalf)

            pVList.x = CurRealPt
            pVList.z = i

            dGET_WORLD_SLMGR().SetVert(*pPrelights, pDCPalette, None, pVList.x, pVList.z, pFileNtlWorldHF)

            if pFileNtlWorldHF:
                pVList.y = NtlWorldHFLoadFromFile(pFileNtlWorldHF, pVList.x, pVList.z)
            else:
                pVList.y = 0.0

            m = ((pVList.z - SPos.y) / dGET_WORLD_PARAM().WorldSectorTileSize)
            n = ((pVList.x - SPos.x) / dGET_WORLD_PARAM().WorldSectorTileSize)
            pTexCoord.u = NtlCommonTexCoord[n + m * dGET_WORLD_PARAM().WorldSectorVertNum].u
            pTexCoord.v = NtlCommonTexCoord[n + m * dGET_WORLD_PARAM().WorldSectorVertNum].v

            pDCPalette += 1
            pPrelights += 1
            pVList += 1
            pTexCoord += 1

    if pFileNtlWorldHF:
        fclose(pFileNtlWorldHF)

    #
    # <3>--<1>
    #  |  / |
    #  | /  |
    # <2>--<0>
    #

    #
    # <3>--<2>
    #  |  / |
    #  | /  |
    # <0>--<1>
    #

    for i in range(0, dGET_WORLD_PARAM().WorldSectorTileNum):
        for j in range(0, dGET_WORLD_PARAM().WorldSectorTileNum):
            CurPtIndices[0] = j + (i * dGET_WORLD_PARAM().WorldSectorVertNum)
            CurPtIndices[1] = CurPtIndices[0] + 1
            CurPtIndices[3] = CurPtIndices[0] + dGET_WORLD_PARAM().WorldSectorVertNum
            CurPtIndices[2] = CurPtIndices[3] + 1

            RpGeometryTriangleSetVertexIndices(pGeometry, pTList, CurPtIndices[0], CurPtIndices[2], CurPtIndices[3])
            RpGeometryTriangleSetMaterial(pGeometry, pTList += 1, pMaterial)

            RpGeometryTriangleSetVertexIndices(pGeometry, pTList, CurPtIndices[2], CurPtIndices[0], CurPtIndices[1])
            RpGeometryTriangleSetMaterial(pGeometry, pTList += 1, pMaterial)

    # Calculate a bounding sphere for the atomic
    RpMorphTargetCalcBoundingSphere(pMorphTarget, BoundingSphere)
    RpMorphTargetSetBoundingSphere(pMorphTarget, BoundingSphere)

    RpGeometryUnlock(pGeometry)

    # Create an atomic from this geometry
    pNtlWorldSector.m_pAtomic = RpAtomicCreate()

    # change pipeline
    RpAtomicSetPipeline(pNtlWorldSector.m_pAtomic, D3D9NtlWorldSectorAtomicPipeline)

    # set frame and geometry
    RpAtomicSetFrame(pNtlWorldSector.m_pAtomic, dNTL_WORLD_SECTOR_LOCAL(RpWorldSectorGetWorld(pNtlWorldSector.m_pWorldSector), pParentFrame))
    RpAtomicSetGeometry(pNtlWorldSector.m_pAtomic, pGeometry, 0)

    # Remove all local references to ref-counted objects
    RpGeometryDestroy(pGeometry)
    RpMaterialDestroy(pMaterial)

    return True
# #endif

def NtlWorldSectorGeometryDelete(self, pNtlWorldSector) -> "RwBool":
    NTL_FUNCTION("_RpNtlWorldSectorGeometryDelete")

    # 占싸듸옙占쏙옙
    match GetSceneManager().GetActiveWorldType():
        case AW_HEGITHFIELD:
            pNtlSector = dNTL_WORLD_LOCAL(pNtlWorldSector.m_pWorldSector, pNtlSector)
            if pNtlSector:
                pNtlWorldSector.MaterialDestructor()
                RwFreeListFree(dNTL_WORLD_GLOBAL(pSectorFreelist), pNtlSector)
                dNTL_WORLD_LOCAL(pNtlWorldSector.m_pWorldSector, pNtlSector) = None
        break
        case AW_RWWORLD:
            pNtlWorldSector.MaterialDestructor()

    NTL_RETURN(True)

def NtlWorldSectorGeometryDeleteWithoutSwapFileSaving(self, pNtlWorldSector) -> "RwBool":
    NTL_FUNCTION("_RpNtlWorldSectorGeometryDeleteWithoutSwapFileSaving")

    # 占싸듸옙占쏙옙
    match GetSceneManager().GetActiveWorldType():
        case AW_HEGITHFIELD:
            pNtlSector = dNTL_WORLD_LOCAL(pNtlWorldSector.m_pWorldSector, pNtlSector)
            if pNtlSector:
                pNtlWorldSector.MaterialDestructor(False)
                RwFreeListFree(dNTL_WORLD_GLOBAL(pSectorFreelist), pNtlSector)
                dNTL_WORLD_LOCAL(pNtlWorldSector.m_pWorldSector, pNtlSector) = None
        break
        case AW_RWWORLD:
            pNtlWorldSector.MaterialDestructor(False)
        break


    NTL_RETURN(True)

def NtlWorldSectorGeometryLoadFromFile(self, pNtlWorldSector, pFile, CurFieldTexInfo) -> "RwBool":
    return OutdoorSectorLoadFromFile(pFile, pNtlWorldSector, CurFieldTexInfo)

def NtlWorldSectorGeometrySaveIntoFile(self, pNtlWorldSector, pFile) -> "RwBool":
    return OutdoorSectorSaveIntoFile(pFile, pNtlWorldSector)

def NtlWorldSectorGeometryLoadFromFileIndoor(self, pNtlWorldSector, pFile) -> "RwBool":
    return IndoorSectorLoadFromFile(pFile, pNtlWorldSector)

def NtlWorldSectorGeometrySaveIntoFileIndoor(self, pNtlWorldSector, pFile) -> "RwBool":
    return IndoorSectorSaveIntoFile(pFile, pNtlWorldSector)



def NtlWorldSectorUpdateTexLyr(self, CurFieldTexInfo, pNtlWorldSector, IdxLyr, IdxMenu) -> "RwBool":
    match IdxMenu:
        case 0:
            if not IdxLyr:
                RwTextureDestroy(pNtlWorldSector.m_pTextureBase)
                pNtlWorldSector.m_pTextureBase = None
                pNtlWorldSector.m_pTextureBase = CNtlPLResourceManager.GetInstance().LoadTexture(CurFieldTexInfo.BLT.StrName, dGET_WORLD_PARAM().CurDefaultTexPath)
                DBO_ASSERT(pNtlWorldSector.m_pTextureBase, "Texture load failed.")

                NtlWorldSectorUpdateTexMat(CurFieldTexInfo, pNtlWorldSector, -1)
            else:
                IdxDTL = IdxLyr - 1

                if pNtlWorldSector.m_pTextureSplat[IdxDTL]:
                    RwTextureDestroy(pNtlWorldSector.m_pTextureSplat[IdxDTL])
                    pNtlWorldSector.m_pTextureSplat[IdxDTL] = None
                if pNtlWorldSector.m_pTextureAlpha[IdxDTL]:
                    RwTextureDestroy(pNtlWorldSector.m_pTextureAlpha[IdxDTL])
                    pNtlWorldSector.m_pTextureAlpha[IdxDTL] = None

                pNtlWorldSector.m_pTextureSplat[IdxDTL] = CNtlPLResourceManager.GetInstance().LoadTexture(CurFieldTexInfo.DLT[IdxDTL].StrName, dGET_WORLD_PARAM().CurDefaultTexPath)
                DBO_ASSERT(pNtlWorldSector.m_pTextureSplat[IdxDTL], "Texture load failed.")

                NtlWorldSectorUpdateTexMat(CurFieldTexInfo, pNtlWorldSector, IdxDTL)
        break

        case 1:
            if not IdxLyr:
                RwTextureDestroy(pNtlWorldSector.m_pTextureBase)
                pNtlWorldSector.m_pTextureBase = None
                pNtlWorldSector.m_pTextureBase = CNtlPLResourceManager.GetInstance().LoadTexture("NTL", dGET_WORLD_PARAM().CurDefaultTexPath)
                DBO_ASSERT(pNtlWorldSector.m_pTextureBase, "Texture load failed.")
            else:
                IdxDTL = IdxLyr - 1

                RwTextureDestroy(pNtlWorldSector.m_pTextureSplat[IdxDTL])
                pNtlWorldSector.m_pTextureSplat[IdxDTL] = None
        break

        case 2:
            if not IdxLyr:
                RwTextureDestroy(pNtlWorldSector.m_pTextureBase)
                pNtlWorldSector.m_pTextureBase = None
                pNtlWorldSector.m_pTextureBase = CNtlPLResourceManager.GetInstance().LoadTexture(CurFieldTexInfo.BLT.StrName, dGET_WORLD_PARAM().CurDefaultTexPath)
                DBO_ASSERT(pNtlWorldSector.m_pTextureBase, "Texture load failed.")

                NtlWorldSectorUpdateTexMat(CurFieldTexInfo, pNtlWorldSector, -1)
            else:
                IdxDTL = IdxLyr - 1

                if pNtlWorldSector.m_pTextureSplat[IdxDTL]:
                    RwTextureDestroy(pNtlWorldSector.m_pTextureSplat[IdxDTL]); pNtlWorldSector.m_pTextureSplat[IdxDTL] = None

                pNtlWorldSector.m_pTextureSplat[IdxDTL] = CNtlPLResourceManager.GetInstance().LoadTexture(CurFieldTexInfo.DLT[IdxDTL].StrName, dGET_WORLD_PARAM().CurDefaultTexPath)
                DBO_ASSERT(pNtlWorldSector.m_pTextureSplat[IdxDTL], "Texture load failed.")

                NtlWorldSectorUpdateTexMat(CurFieldTexInfo, pNtlWorldSector, IdxDTL)
        break

    return True

def NtlWorldSectorUpdateTexMat(self, CurFieldTexInfo, pNtlWorldSector, IdxLyr) -> "RwBool":
    # Base Layer
    if IdxLyr == -1:
        UVWrap = CurFieldTexInfo.BLT.AngTexAdd
        Temp: "D3DXMATRIXA16" = None

        D3DXMatrixIdentity(pNtlWorldSector.m_TextureMatBase[0])
        pNtlWorldSector.m_TextureMatBase[0]._11 *= UVWrap
        pNtlWorldSector.m_TextureMatBase[0]._22 *= UVWrap
        pNtlWorldSector.m_TextureMatBase[1] = pNtlWorldSector.m_TextureMatBase[0]

        Error = 0.5 * UVWrap
        D3DXMatrixTranslation(Temp, -Error, -Error, 0)
        D3DXMatrixMultiply(pNtlWorldSector.m_TextureMatBase[1], pNtlWorldSector.m_TextureMatBase[1], Temp)
        D3DXMatrixRotationZ(Temp, CurFieldTexInfo.BLT.AngTexMat)
        D3DXMatrixMultiply(pNtlWorldSector.m_TextureMatBase[1], pNtlWorldSector.m_TextureMatBase[1], Temp)
        D3DXMatrixTranslation(Temp, Error, Error, 0)
        D3DXMatrixMultiply(pNtlWorldSector.m_TextureMatBase[1], pNtlWorldSector.m_TextureMatBase[1], Temp)

        pNtlWorldSector.m_TextureMatBase[1].m[2][0] = pNtlWorldSector.m_TextureMatBase[1].m[3][0]
        pNtlWorldSector.m_TextureMatBase[1].m[2][1] = pNtlWorldSector.m_TextureMatBase[1].m[3][1]
        pNtlWorldSector.m_TextureMatBase[1].m[3][0] = 0.0
        pNtlWorldSector.m_TextureMatBase[1].m[3][1] = 0.0

        pNtlWorldSector.m_TextureMatAngBase = CurFieldTexInfo.BLT.AngTexMat
        pNtlWorldSector.m_TextureMatAddBase = CurFieldTexInfo.BLT.AngTexAdd
    else:
        UVWrap = CurFieldTexInfo.DLT[IdxLyr].AngTexAdd
        Temp: "D3DXMATRIXA16" = None

        D3DXMatrixIdentity(pNtlWorldSector.m_TextureMat[IdxLyr][0])
        pNtlWorldSector.m_TextureMat[IdxLyr][1] = pNtlWorldSector.m_TextureMat[IdxLyr][0]
        pNtlWorldSector.m_TextureMat[IdxLyr][1]._11 = UVWrap
        pNtlWorldSector.m_TextureMat[IdxLyr][1]._22 = UVWrap

        Error = 0.5 * UVWrap
        D3DXMatrixTranslation(Temp, -Error, -Error, 0)
        D3DXMatrixMultiply(pNtlWorldSector.m_TextureMat[IdxLyr][1], pNtlWorldSector.m_TextureMat[IdxLyr][1], Temp)
        D3DXMatrixRotationZ(Temp, CurFieldTexInfo.DLT[IdxLyr].AngTexMat)
        D3DXMatrixMultiply(pNtlWorldSector.m_TextureMat[IdxLyr][1], pNtlWorldSector.m_TextureMat[IdxLyr][1], Temp)
        D3DXMatrixTranslation(Temp, Error, Error, 0)
        D3DXMatrixMultiply(pNtlWorldSector.m_TextureMat[IdxLyr][1], pNtlWorldSector.m_TextureMat[IdxLyr][1], Temp)

        pNtlWorldSector.m_TextureMat[IdxLyr][1].m[2][0] = pNtlWorldSector.m_TextureMat[IdxLyr][1].m[3][0]
        pNtlWorldSector.m_TextureMat[IdxLyr][1].m[2][1] = pNtlWorldSector.m_TextureMat[IdxLyr][1].m[3][1]
        pNtlWorldSector.m_TextureMat[IdxLyr][1].m[3][0] = 0.0
        pNtlWorldSector.m_TextureMat[IdxLyr][1].m[3][1] = 0.0

        pNtlWorldSector.m_TextureMatAng[IdxLyr] = CurFieldTexInfo.DLT[IdxLyr].AngTexMat
        pNtlWorldSector.m_TextureMatAdd[IdxLyr] = CurFieldTexInfo.DLT[IdxLyr].AngTexAdd

    return True

def NtlWorldSectorMaterialExtensionCreate(self, pNtlSector, pMaterial) -> None:
    NTL_FUNCTION("_RpNtlWorldSectorMaterialExtensionCreate")

    pNtlWorldSector = pNtlSector.pNtlWorldSector

    # apply default textures 4 base layer
    pNtlWorldSector.m_pTextureBase = CNtlPLResourceManager.GetInstance().LoadTexture("NTL", dGET_WORLD_PARAM().CurDefaultTexPath)
    DBO_ASSERT(pNtlWorldSector.m_pTextureBase, "Texture load failed.")

    # initialize material plugin extension
    NtlWorlSectorSplat: "sRpNtlWorldSectorSplat" = None
    memset(NtlWorlSectorSplat, 0, len(sRpNtlWorldSectorSplat))
    NtlWorlSectorSplat.pNtlWorldSector = pNtlWorldSector
    RpNtlWorldSetSectorSplat(pMaterial, NtlWorlSectorSplat)

    NTL_RETURNVOID()

def NtlWorldHFLoadFromFile(self, pFile, PosX, PosY) -> "RwReal":
    NTL_FUNCTION("_RpNtlWorldHFLoadFromFile")

    Value = [None] * 3  # was RwUInt8[3]
    Result = 0
    RwInt32 WidthNum, DepthNum
    NPosX = RwInt32(PosX)
    NPosZ = RwInt32(PosY)
    XBasedOn0 = NPosX + dGET_WORLD_PARAM().WorldSizeHalf
    ZBasedOn0 = NPosZ + dGET_WORLD_PARAM().WorldSizeHalf
    WidthNum = dGET_WORLD_PARAM().WorldHeightfieldNum - XBasedOn0 / dGET_WORLD_PARAM().WorldSectorTileSize
    DepthNum = dGET_WORLD_PARAM().WorldHeightfieldNum - ZBasedOn0 / dGET_WORLD_PARAM().WorldSectorTileSize

    fseek(pFile, (len(RwUInt8) * 3) * (WidthNum + DepthNum * (dGET_WORLD_PARAM().WorldHeightfieldNum + 1)), SEEK_SET)
    fread(Value, len(RwUInt8), 3, pFile)

    NTL_RETURN((Value[0] + Value[1] + Value[2]) / 3.0 - 128.)

# void CNtlWorldSectorInfo::NtlWorldSectorMaterialExtensionRead(sCUR_FIELD_TEX_INFO& CurFieldTexInfo, CNtlWorldSector *pNtlWorldSector, RpMaterial *pMaterial, FILE* pFile)
# {
# 	NTL_FUNCTION("_RpNtlWorldSectorMaterialExtensionRead");
#
# 	if(pFile)
# 	{
# 		RwBool BoolFlag;
# 		BYTE *pAlphaValueArray = NTL_NEW BYTE [dGET_WORLD_PARAM()->WorldSectorTileNum * dGET_WORLD_PARAM()->WorldSectorTileNum];
#
# 		RwChar ReadBuff[rwTEXTUREBASENAMELENGTH] = {0,};
# 		::fread(ReadBuff, sizeof(RwChar) * rwTEXTUREBASENAMELENGTH, 1, pFile);
# 		pNtlWorldSector->m_pTextureBase	= CNtlPLResourceManager::GetInstance()->LoadTexture(ReadBuff, dGET_WORLD_PARAM()->CurDefaultTexPath);
# 		DBO_ASSERT(pNtlWorldSector->m_pTextureBase, "Texture load failed.");
#
# #ifdef dNTL_WORLD_COMBINE
# 		/*if (CNtlPLGlobal::m_bCombine)
# 		{
# 		RwInt32 WidthNum, DepthNum;
# 		RwReal XBasedOn0 = pNtlWorldSector->DatumPoint.x + dGET_WORLD_PARAM()->WorldSizeHalf;
# 		RwReal ZBasedOn0 = pNtlWorldSector->DatumPoint.z + dGET_WORLD_PARAM()->WorldSizeHalf;
# 		WidthNum = (int)(XBasedOn0 / (float)dGET_WORLD_PARAM()->WorldSectorSize);
# 		DepthNum = (int)(ZBasedOn0 / (float)dGET_WORLD_PARAM()->WorldSectorSize);
#
# 		RwInt32 iFieldIdx = WidthNum + (DepthNum * dGET_WORLD_PARAM()->WorldSectorNum);
#
# 		RwChar	acCombineTex[NTL_MAX_DIR_PATH];
# 		RwChar	acCombineTexPath[NTL_MAX_DIR_PATH];
#
# 		sprintf_s(acCombineTexPath, NTL_MAX_DIR_PATH, "%s\\cmap\\", dGET_WORLD_PARAM()->WorldProjectFolderName);
# 		sprintf_s(acCombineTex, NTL_MAX_DIR_PATH, "%.8d.png", iFieldIdx);
#
# 		pNtlWorldSector->m_pTextureCombine	= CNtlPLResourceManager::GetInstance()->LoadTexture(acCombineTex, acCombineTexPath);
# 		}*/
# #endif
#
# 		::fread(&pNtlWorldSector->m_TextureMatBase[0], sizeof(D3DXMATRIX), 1, pFile);
# 		::fread(&pNtlWorldSector->m_TextureMatBase[1], sizeof(D3DXMATRIX), 1, pFile);
# 		::fread(&pNtlWorldSector->m_TextureMatAngBase, sizeof(RwReal), 1, pFile);
# 		::fread(&pNtlWorldSector->m_TextureMatAddBase, sizeof(RwUInt8), 1, pFile);
#
#
# #ifdef dNTL_WORLD_TOOL_MODE
#
# 		CurFieldTexInfo.IdxCurLT		= 0;
# 		CurFieldTexInfo.BLT.AngTexMat	= pNtlWorldSector->m_TextureMatAngBase;
# 		CurFieldTexInfo.BLT.AngTexAdd	= pNtlWorldSector->m_TextureMatAddBase;
# 		strcpy_s(CurFieldTexInfo.BLT.StrName, rwTEXTUREBASENAMELENGTH, ReadBuff);
#
# #endif
#
# 		for(int i = 0; i < dNTL_SPLAT_LAYER_NUM; ++i)
# 		{
# 			fread(&BoolFlag, sizeof(RwBool), 1, pFile);
# 			if(BoolFlag)
# 			{
# 				fread(ReadBuff, sizeof(RwChar) * rwTEXTUREBASENAMELENGTH, 1, pFile);
# 				pNtlWorldSector->m_pTextureSplat[i] = CNtlPLResourceManager::GetInstance()->LoadTexture(ReadBuff, dGET_WORLD_PARAM()->CurDefaultTexPath);
# 				DBO_ASSERT(pNtlWorldSector->m_pTextureSplat[i], "Texture load failed.");
#
# #ifdef dNTL_WORLD_TOOL_MODE
#
# 				CurFieldTexInfo.IdxCurLT = i + 1;
# 				strcpy_s(CurFieldTexInfo.DLT[i].StrName, ReadBuff);
#
# #endif
#
# 				fread(&BoolFlag, sizeof(RwBool), 1, pFile);
# 				if(BoolFlag)
# 				{
# 					fread(ReadBuff, sizeof(RwChar) * rwTEXTUREBASENAMELENGTH, 1, pFile);
# 					pNtlWorldSector->m_pTextureAlpha[i] = \
# 						CNtlPLResourceManager::GetInstance()->CreateTexture(ReadBuff,
# 						dGET_WORLD_PARAM()->WorldSectorTileNum,
# 						dGET_WORLD_PARAM()->WorldSectorTileNum,
# 						dNTL_SPLAT_ALPHA_SIZE,
# 						rwRASTERFORMAT8888);
#
# 					// Renderware is weird
# 					RwTextureSetAddressing(pNtlWorldSector->m_pTextureAlpha[i], rwTEXTUREADDRESSCLAMP);
# 					RwTextureSetFilterMode(pNtlWorldSector->m_pTextureAlpha[i], rwFILTERLINEAR);
#
# 					fread(pAlphaValueArray, sizeof(BYTE) * dGET_WORLD_PARAM()->WorldSectorTileNum * dGET_WORLD_PARAM()->WorldSectorTileNum, 1, pFile);
# 					CNtlPLResourceManager::GetInstance()->LoadAlphaBits(pNtlWorldSector->m_pTextureAlpha[i], pAlphaValueArray);
# 				}
#
# 				fread(&pNtlWorldSector->m_TextureMat[i][0], sizeof(D3DXMATRIX), 1, pFile);
# 				fread(&pNtlWorldSector->m_TextureMat[i][1], sizeof(D3DXMATRIX), 1, pFile);
# 				fread(&pNtlWorldSector->m_TextureMatAng[i], sizeof(RwReal), 1, pFile);
# 				fread(&pNtlWorldSector->m_TextureMatAdd[i], sizeof(RwUInt8), 1, pFile);
#
# #ifdef dNTL_WORLD_TOOL_MODE
#
# 				CurFieldTexInfo.DLT[i].AngTexMat	= pNtlWorldSector->m_TextureMatAng[i];
# 				CurFieldTexInfo.DLT[i].AngTexAdd	= pNtlWorldSector->m_TextureMatAdd[i];
#
# #endif
# 			}
# 		}
#
# 		NTL_ARRAY_DELETE(pAlphaValueArray);
# 	}
#
# 	// set material extension info.
# 	sRpNtlWorldSectorSplat NtlWorlSectorSplat;
# 	memset(&NtlWorlSectorSplat, 0, sizeof(sRpNtlWorldSectorSplat));
# 	NtlWorlSectorSplat.pNtlWorldSector = pNtlWorldSector;
# 	RpNtlWorldSetSectorSplat(pMaterial, &NtlWorlSectorSplat);
#
# 	NTL_RETURNVOID();
# }

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def OutdoorSectorLoadFromFile(self, pFile, pNtlWorldSector, pCurFieldTexInfo) -> "RwBool":
    DBO_ASSERTE(pFile)
    DBO_ASSERTE(pNtlWorldSector)
    DBO_ASSERTE(pCurFieldTexInfo)

    SectorMeshLoadFromFile(pFile, pNtlWorldSector, pCurFieldTexInfo)
    SectorObjectLoadFromFile(pFile, pNtlWorldSector, AW_HEGITHFIELD)
    SectorWaterLoadFromFile(pFile, pNtlWorldSector)
    SectorShadowLoadFromFile(pFile, pNtlWorldSector)
    SectorEffectLoadFromFile(pFile, pNtlWorldSector)
    SectorSoundEffectLoadFromFile(pFile, pNtlWorldSector)
    SectorCullLoadFromFile(pFile, pNtlWorldSector)
    SectorTileTransparencyLoadFromFile(pFile, pNtlWorldSector)
    SectorShoreLineLoadFromFile(pFile, pNtlWorldSector)
    SectorDecalLoadFromFile(pFile, pNtlWorldSector)
    SectorPlantLoadFromFile(pFile, pNtlWorldSector)
    SectorWorldLightLoadFromFile(pFile, pNtlWorldSector)
    SectorOccluderLoadFromFile(pFile, pNtlWorldSector)
    SectorHeatHazeObjectLoadFromFile(pFile, pNtlWorldSector)
    SectorLightObjectLoadFromFile(pFile, pNtlWorldSector)
    SectorDojoLoadFromFile(pFile, pNtlWorldSector)

    return True

def OutdoorSectorSaveIntoFile(self, pFile, pNtlWorldSector) -> "RwBool":
    DBO_ASSERTE(pFile)
    DBO_ASSERTE(pNtlWorldSector)

    SectorMeshSaveIntoFile(pFile, pNtlWorldSector)
    SectorObjectSaveIntoFile(pFile, pNtlWorldSector, AW_HEGITHFIELD)
    SectorWaterSaveIntoFile(pFile, pNtlWorldSector)
    SectorShadowSaveIntoFile(pFile, pNtlWorldSector)
    SectorEffectSaveIntoFile(pFile, pNtlWorldSector)
    SectorSoundEffectSaveIntoFile(pFile, pNtlWorldSector)
    SectorCullSaveIntoFile(pFile, pNtlWorldSector)
    SectorTileTransparencySaveIntoFile(pFile, pNtlWorldSector)
    SectorShoreLineSaveIntoFile(pFile, pNtlWorldSector)
    SectorDecalSaveIntoFile(pFile, pNtlWorldSector)
    SectorPlantSaveIntoFile(pFile, pNtlWorldSector)
    SectorWorldLightSaveIntoFile(pFile, pNtlWorldSector)
    SectorOccluderSaveIntoFile(pFile, pNtlWorldSector)
    SectorHeatHazeObjectSaveIntoFile(pFile, pNtlWorldSector)
    SectorLightObjectSaveIntoFile(pFile, pNtlWorldSector)
    SectorDojoSaveIntoFile(pFile, pNtlWorldSector)

    return True

def OutdoorSectorSaveIntoFileFromFileMem(self, pFile, pFileMem) -> "BYTE":
    DBO_ASSERTE(pFile)
    DBO_ASSERTE(pFileMem)

    pFileMem = SectorMeshSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorObjectSaveIntoFileFromFileMem(pFile, pFileMem, AW_HEGITHFIELD)
    pFileMem = SectorWaterSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorShadowSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorEffectSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorSoundEffectSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorCullSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorTileTransparencySaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorShoreLineSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorDecalSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorPlantSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorWorldLightSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorOccluderSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorHeatHazeObjectSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorLightObjectSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorDojoSaveIntoFileFromFileMem(pFile, pFileMem)

    return pFileMem

def OutdoorSectorSkipToFile(self, pFile) -> "RwInt32":
    DBO_ASSERTE(pFile)

    SectorMeshSkipToFile(pFile)
    SectorObjectSkipToFile(pFile, AW_HEGITHFIELD)
    SectorWaterSkipToFile(pFile)
    SectorShadowSkipToFile(pFile)
    SectorEffectSkipToFile(pFile)
    SectorSoundEffectSkipToFile(pFile)
    SectorCullSkipToFile(pFile)
    SectorTileTransparencySkipToFile(pFile)
    SectorShoreLineSkipToFile(pFile)
    SectorDecalSkipToFile(pFile)
    SectorPlantSkipToFile(pFile)
    SectorWorldLightSkipToFile(pFile)
    SectorOccluderSkipToFile(pFile)
    SectorHeatHazeObjectSkipToFile(pFile)
    SectorLightObjectSkipToFile(pFile)
    SectorDojoSkipToFile(pFile)

    return ftell(pFile)

def OutdoorSectorSkipToFileMem(self, pFileMem) -> "BYTE":
    DBO_ASSERTE(pFileMem)

    pFileMem = SectorMeshSkipToFileMem(pFileMem)
    pFileMem = SectorObjectSkipToFileMem(pFileMem, AW_HEGITHFIELD)
    pFileMem = SectorWaterSkipToFileMem(pFileMem)
    pFileMem = SectorShadowSkipToFileMem(pFileMem)
    pFileMem = SectorEffectSkipToFileMem(pFileMem)
    pFileMem = SectorSoundEffectSkipToFileMem(pFileMem)
    pFileMem = SectorCullSkipToFileMem(pFileMem)
    pFileMem = SectorTileTransparencySkipToFileMem(pFileMem)
    pFileMem = SectorShoreLineSkipToFileMem(pFileMem)
    pFileMem = SectorDecalSkipToFileMem(pFileMem)
    pFileMem = SectorPlantSkipToFileMem(pFileMem)
    pFileMem = SectorWorldLightSkipToFileMem(pFileMem)
    pFileMem = SectorOccluderSkipToFileMem(pFileMem)
    pFileMem = SectorHeatHazeObjectSkipToFileMem(pFileMem)
    pFileMem = SectorLightObjectSkipToFileMem(pFileMem)
    pFileMem = SectorDojoSkipToFileMem(pFileMem)

    return pFileMem

def IndoorSectorLoadFromFile(self, pFile, pNtlWorldSector) -> "RwBool":
    DBO_ASSERTE(pFile)
    DBO_ASSERTE(pNtlWorldSector)

    SectorObjectLoadFromFile(pFile, pNtlWorldSector, AW_RWWORLD)
    SectorWaterLoadFromFile(pFile, pNtlWorldSector)
    SectorShadowLoadFromFile(pFile, pNtlWorldSector)  # 占쏙옙占쏙옙화占쏙옙 占쏙옙占쏙옙 占쌌니댐옙.
    SectorEffectLoadFromFile(pFile, pNtlWorldSector)
    SectorSoundEffectLoadFromFile(pFile, pNtlWorldSector)
    SectorCullLoadFromFile(pFile, pNtlWorldSector)  # 占쏙옙占쏙옙화占쏙옙 占쏙옙占쏙옙 占쌌니댐옙.
    SectorTileTransparencyLoadFromFile(pFile, pNtlWorldSector)  # 占쏙옙占쏙옙화占쏙옙 占쏙옙占쏙옙 占쌌니댐옙.
    SectorShoreLineLoadFromFile(pFile, pNtlWorldSector)
    SectorDecalLoadFromFile(pFile, pNtlWorldSector)
    SectorPlantLoadFromFile(pFile, pNtlWorldSector)
    SectorWorldLightLoadFromFile(pFile, pNtlWorldSector)
    SectorOccluderLoadFromFile(pFile, pNtlWorldSector)
    SectorHeatHazeObjectLoadFromFile(pFile, pNtlWorldSector)
    SectorLightObjectLoadFromFile(pFile, pNtlWorldSector)
    SectorDecalVolumeLoadFromFile(pFile, pNtlWorldSector)
    SectorGamePropertyLoadFromFile(pFile, pNtlWorldSector)
    SectorDojoLoadFromFile(pFile, pNtlWorldSector)

    return True

def IndoorSectorSaveIntoFile(self, pFile, pNtlWorldSector) -> "RwBool":
    DBO_ASSERTE(pFile)
    DBO_ASSERTE(pNtlWorldSector)

    SectorObjectSaveIntoFile(pFile, pNtlWorldSector, AW_RWWORLD)
    SectorWaterSaveIntoFile(pFile, pNtlWorldSector)
    SectorShadowSaveIntoFile(pFile, pNtlWorldSector)  # 占쏙옙占쏙옙화占쏙옙 占쏙옙占쏙옙 占쌌니댐옙.
    SectorEffectSaveIntoFile(pFile, pNtlWorldSector)
    SectorSoundEffectSaveIntoFile(pFile, pNtlWorldSector)
    SectorCullSaveIntoFile(pFile, pNtlWorldSector)  # 占쏙옙占쏙옙화 占쏙옙 占쏙옙占쏙옙 占쌌니댐옙.
    SectorTileTransparencySaveIntoFile(pFile, pNtlWorldSector)  # 占쏙옙占쏙옙화 占쏙옙 占쏙옙占쏙옙 占쌌니댐옙.
    SectorShoreLineSaveIntoFile(pFile, pNtlWorldSector)
    SectorDecalSaveIntoFile(pFile, pNtlWorldSector)
    SectorPlantSaveIntoFile(pFile, pNtlWorldSector)
    SectorWorldLightSaveIntoFile(pFile, pNtlWorldSector)
    SectorOccluderSaveIntoFile(pFile, pNtlWorldSector)
    SectorHeatHazeObjectSaveIntoFile(pFile, pNtlWorldSector)
    SectorLightObjectSaveIntoFile(pFile, pNtlWorldSector)
    SectorDecalVolumeSaveIntoFile(pFile, pNtlWorldSector)
    SectorGamePropertySaveIntoFile(pFile, pNtlWorldSector)
    SectorDojoSaveIntoFile(pFile, pNtlWorldSector)

    return True

def IndoorSectorSaveIntoFileFromFileMem(self, pFile, pFileMem) -> "BYTE":
    DBO_ASSERTE(pFile)
    DBO_ASSERTE(pFileMem)

    pFileMem = SectorObjectSaveIntoFileFromFileMem(pFile, pFileMem, AW_RWWORLD)
    pFileMem = SectorWaterSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorShadowSaveIntoFileFromFileMem(pFile, pFileMem)  # 占쏙옙占쏙옙화占쏙옙 占쏙옙占쏙옙 占쌌니댐옙.
    pFileMem = SectorEffectSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorSoundEffectSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorCullSaveIntoFileFromFileMem(pFile, pFileMem)  # 占쏙옙占쏙옙화 占쏙옙 占쏙옙占쏙옙 占쌌니댐옙.
    pFileMem = SectorTileTransparencySaveIntoFileFromFileMem(pFile, pFileMem)  # 占쏙옙占쏙옙화 占쏙옙 占쏙옙占쏙옙 占쌌니댐옙.
    pFileMem = SectorShoreLineSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorDecalSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorPlantSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorWorldLightSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorOccluderSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorHeatHazeObjectSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorLightObjectSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorDecalVolumeSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorGamePropertySaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorDojoSaveIntoFileFromFileMem(pFile, pFileMem)

    return pFileMem

def IndoorSectorSkipToFile(self, pFile) -> "RwInt32":
    DBO_ASSERTE(pFile)

    SectorObjectSkipToFile(pFile, AW_RWWORLD)
    SectorWaterSkipToFile(pFile)
    SectorShadowSkipToFile(pFile)  # 占쏙옙占쏙옙화占쏙옙 占쏙옙占쏙옙 占쌌니댐옙.
    SectorEffectSkipToFile(pFile)
    SectorSoundEffectSkipToFile(pFile)
    SectorCullSkipToFile(pFile)  # 占쏙옙占쏙옙화 占쏙옙 占쏙옙占쏙옙 占쌌니댐옙.
    SectorTileTransparencySkipToFile(pFile)  # 占쏙옙占쏙옙화 占쏙옙 占쏙옙占쏙옙 占쌌니댐옙.
    SectorShoreLineSkipToFile(pFile)
    SectorDecalSkipToFile(pFile)
    SectorPlantSkipToFile(pFile)
    SectorWorldLightSkipToFile(pFile)
    SectorOccluderSkipToFile(pFile)
    SectorHeatHazeObjectSkipToFile(pFile)
    SectorLightObjectSkipToFile(pFile)
    SectorDecalVolumeSkipToFile(pFile)
    SectorGamePropertySkipToFile(pFile)
    SectorDojoSkipToFile(pFile)

    return ftell(pFile)

def IndoorSectorSkipToFileMem(self, pFileMem) -> "BYTE":
    DBO_ASSERTE(pFileMem)

    pFileMem = SectorObjectSkipToFileMem(pFileMem, AW_RWWORLD)
    pFileMem = SectorWaterSkipToFileMem(pFileMem)
    pFileMem = SectorShadowSkipToFileMem(pFileMem)  # 占쏙옙占쏙옙화占쏙옙 占쏙옙占쏙옙 占쌌니댐옙.
    pFileMem = SectorEffectSkipToFileMem(pFileMem)
    pFileMem = SectorSoundEffectSkipToFileMem(pFileMem)
    pFileMem = SectorCullSkipToFileMem(pFileMem)  # 占쏙옙占쏙옙화 占쏙옙 占쏙옙占쏙옙 占쌌니댐옙.
    pFileMem = SectorTileTransparencySkipToFileMem(pFileMem)  # 占쏙옙占쏙옙화 占쏙옙 占쏙옙占쏙옙 占쌌니댐옙.
    pFileMem = SectorShoreLineSkipToFileMem(pFileMem)
    pFileMem = SectorDecalSkipToFileMem(pFileMem)
    pFileMem = SectorPlantSkipToFileMem(pFileMem)
    pFileMem = SectorWorldLightSkipToFileMem(pFileMem)
    pFileMem = SectorOccluderSkipToFileMem(pFileMem)
    pFileMem = SectorHeatHazeObjectSkipToFileMem(pFileMem)
    pFileMem = SectorLightObjectSkipToFileMem(pFileMem)
    pFileMem = SectorDecalVolumeSkipToFileMem(pFileMem)
    pFileMem = SectorGamePropertySkipToFileMem(pFileMem)
    pFileMem = SectorDojoSkipToFileMem(pFileMem)

    return pFileMem

def SectorMeshLoadFromFile(self, pFile, pNtlWorldSector, pCurFieldTexInfo) -> "RwBool":
    pGeometry = None
    pMaterial = None
    SurfProp: "RwSurfaceProperties" = None
    pMorphTarget = None
    pTexCoord = None
    pVertexList = None
    pTriangleList = None
    pPrelights = None

    pGeometry = RpGeometryCreate(dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum, dGET_WORLD_PARAM().WorldSectorPolyNum, rpGEOMETRYPOSITIONS | rpGEOMETRYPRELIT | rpGEOMETRYTEXTURED)
    pMorphTarget = RpGeometryGetMorphTarget(pGeometry, 0)
    pMaterial = RpMaterialCreate()

    SurfProp.ambient = 1.0
    SurfProp.diffuse = 1.0
    SurfProp.specular = 1.0
    RpMaterialSetSurfaceProperties(pMaterial, SurfProp)

    pPrelights = RpGeometryGetPreLightColors(pGeometry)
    pVertexList = RpMorphTargetGetVertices(pMorphTarget)
    pTriangleList = RpGeometryGetTriangles(pGeometry)
    pTexCoord = RpGeometryGetVertexTexCoords(pGeometry, rwTEXTURECOORDINATEINDEX0)

    SectorMaterialLoadFromFile(pFile, pNtlWorldSector, pMaterial, pCurFieldTexInfo)
    SectorHeightfieldLoadFromFile(pFile, pVertexList)
    SectorPrelightsLoadFromFile(pFile, pPrelights)

    RwV2d vSPos, vEPos
    vSPos.x = pNtlWorldSector.m_pWorldSector.boundingBox.inf.x
    vSPos.y = pNtlWorldSector.m_pWorldSector.boundingBox.inf.z
    vEPos.x = pNtlWorldSector.m_pWorldSector.boundingBox.sup.x
    vEPos.y = pNtlWorldSector.m_pWorldSector.boundingBox.sup.z

    # 4 lod indexing
    NPosSXBy0 = (vEPos.x + dGET_WORLD_PARAM().WorldSizeHalf)
    NPosEXBy0 = (vSPos.x + dGET_WORLD_PARAM().WorldSizeHalf)

    while True:  # was: for(int i = (RwInt32)vSPos.y; i <= (RwInt32)vEPos.y; i += dGET_WORLD_PARAM()->WorldSectorTileSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(int j = NPosSXBy0; j >= NPosEXBy0; j -= dGET_WORLD_PARAM()->WorldSectorTileSize)  TODO(snake): figure out what this loop does
            m = ((pVertexList.z - vSPos.y) / dGET_WORLD_PARAM().WorldSectorTileSize)
            n = ((pVertexList.x - vSPos.x) / dGET_WORLD_PARAM().WorldSectorTileSize)
            pTexCoord.u = NtlCommonTexCoord[n + m * dGET_WORLD_PARAM().WorldSectorVertNum].u
            pTexCoord.v = NtlCommonTexCoord[n + m * dGET_WORLD_PARAM().WorldSectorVertNum].v

            pPrelights += 1
            pVertexList += 1
            pTexCoord += 1

    CurPtIndices = [None] * 4  # was RwInt16[4]
    for i in range(0, dGET_WORLD_PARAM().WorldSectorTileNum):
        for j in range(0, dGET_WORLD_PARAM().WorldSectorTileNum):
            CurPtIndices[0] = j + (i * dGET_WORLD_PARAM().WorldSectorVertNum)
            CurPtIndices[1] = CurPtIndices[0] + 1
            CurPtIndices[3] = CurPtIndices[0] + dGET_WORLD_PARAM().WorldSectorVertNum
            CurPtIndices[2] = CurPtIndices[3] + 1

            RpGeometryTriangleSetVertexIndices(pGeometry, pTriangleList, CurPtIndices[0], CurPtIndices[2], CurPtIndices[3])
            RpGeometryTriangleSetMaterial(pGeometry, pTriangleList += 1, pMaterial)
            RpGeometryTriangleSetVertexIndices(pGeometry, pTriangleList, CurPtIndices[2], CurPtIndices[0], CurPtIndices[1])
            RpGeometryTriangleSetMaterial(pGeometry, pTriangleList += 1, pMaterial)

    boundingSphere: "RwSphere" = None
    RpMorphTargetCalcBoundingSphere(pMorphTarget, boundingSphere)
    RpMorphTargetSetBoundingSphere(pMorphTarget, boundingSphere)

    RpGeometryUnlock(pGeometry)

    pNtlWorldSector.m_pAtomic = RpAtomicCreate()

    RpAtomicSetPipeline(pNtlWorldSector.m_pAtomic, D3D9NtlWorldSectorAtomicPipeline)
    RpAtomicSetFrame(pNtlWorldSector.m_pAtomic, dNTL_WORLD_SECTOR_LOCAL(RpWorldSectorGetWorld(pNtlWorldSector.m_pWorldSector), pParentFrame))
    RpAtomicSetGeometry(pNtlWorldSector.m_pAtomic, pGeometry, 0)

    RpGeometryDestroy(pGeometry)
    RpMaterialDestroy(pMaterial)

    return True

def SectorMeshSaveIntoFile(self, pFile, pNtlWorldSector) -> "RwBool":
    SectorMaterialSaveIntoFile(pFile, pNtlWorldSector)
    SectorHeightfieldSaveIntoFile(pFile, pNtlWorldSector)
    SectorPrelightsSaveIntoFile(pFile, pNtlWorldSector)

    return True

def SectorMeshSaveIntoFileFromFileMem(self, pFile, pFileMem) -> "BYTE":
    pFileMem = SectorMaterialSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorHeightfieldSaveIntoFileFromFileMem(pFile, pFileMem)
    pFileMem = SectorPrelightsSaveIntoFileFromFileMem(pFile, pFileMem)

    return pFileMem

def SectorMeshSkipToFile(self, pFile) -> "RwInt32":
    SectorMaterialSkipToFile(pFile)
    SectorHeightfieldSkipToFile(pFile)
    SectorPrelightsSkipToFile(pFile)

    return ftell(pFile)

def SectorMeshSkipToFileMem(self, pFileMem) -> "BYTE":
    pFileMem = SectorMaterialSkipToFileMem(pFileMem)
    pFileMem = SectorHeightfieldSkipToFileMem(pFileMem)
    pFileMem = SectorPrelightsSkipToFileMem(pFileMem)

    return pFileMem

def SectorMaterialLoadFromFile(self, pFile, pNtlWorldSector, pMaterial, pCurFieldTexInfo) -> "RwBool":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        pAlphaValueArray = NTL_NEW BYTE [dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum]

        ReadBuff = [ 0, ]
        uiLength = 0

        fread(uiLength, len(RwUInt32), 1, pFile)

        fread(ReadBuff, len(RwChar) * uiLength, 1, pFile)
        ReadBuff[uiLength] = '\0'  # String Indicates the end.

        pNtlWorldSector.m_pTextureBase = CNtlPLResourceManager.GetInstance().LoadTexture(ReadBuff, dGET_WORLD_PARAM().CurDefaultTexPath)
        DBO_ASSERT(pNtlWorldSector.m_pTextureBase, "Texture load failed.")

        fread(pNtlWorldSector.m_TextureMatBase[0], len(D3DXMATRIX), 1, pFile)
        fread(pNtlWorldSector.m_TextureMatBase[1], len(D3DXMATRIX), 1, pFile)
        fread(pNtlWorldSector.m_TextureMatAngBase, len(RwReal), 1, pFile)
        fread(pNtlWorldSector.m_TextureMatAddBase, len(RwUInt8), 1, pFile)

        # #ifdef dNTL_WORLD_TOOL_MODE
        pCurFieldTexInfo.IdxCurLT = 0
        pCurFieldTexInfo.BLT.AngTexMat = pNtlWorldSector.m_TextureMatAngBase
        pCurFieldTexInfo.BLT.AngTexAdd = pNtlWorldSector.m_TextureMatAddBase
        strcpy_s(pCurFieldTexInfo.BLT.StrName, rwTEXTUREBASENAMELENGTH, ReadBuff)
        # #endif

        bBool = False
        for i in range(0, dNTL_SPLAT_LAYER_NUM):
            fread(bBool, len(RwBool), 1, pFile)
            if bBool:
                fread(uiLength, len(RwUInt32), 1, pFile)
                fread(ReadBuff, len(RwChar) * uiLength, 1, pFile)
                ReadBuff[uiLength] = '\0'  # String 占쏙옙占쏙옙 표占쏙옙占쏙옙占쌔댐옙.

                pNtlWorldSector.m_pTextureSplat[i] = CNtlPLResourceManager.GetInstance().LoadTexture(ReadBuff, dGET_WORLD_PARAM().CurDefaultTexPath)
                DBO_ASSERT(pNtlWorldSector.m_pTextureSplat[i], "Texture load failed.")

                # #ifdef dNTL_WORLD_TOOL_MODE
                pCurFieldTexInfo.IdxCurLT = i + 1
                strcpy_s(pCurFieldTexInfo.DLT[i].StrName, 32, ReadBuff)
                # #endif

                fread(bBool, len(RwBool), 1, pFile)
                if bBool:
                    sprintf_s(ReadBuff, rwTEXTUREBASENAMELENGTH, "NTL")
                    pNtlWorldSector.m_pTextureAlpha[i] = CNtlPLResourceManager.GetInstance().CreateTexture(ReadBuff, dGET_WORLD_PARAM().WorldSectorTileNum, dGET_WORLD_PARAM().WorldSectorTileNum, dNTL_SPLAT_ALPHA_SIZE, rwRASTERFORMAT8888)

                    # Renderware is weird
                    RwTextureSetAddressing(pNtlWorldSector.m_pTextureAlpha[i], rwTEXTUREADDRESSCLAMP)
                    RwTextureSetFilterMode(pNtlWorldSector.m_pTextureAlpha[i], rwFILTERLINEAR)

                    fread(pAlphaValueArray, len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum, 1, pFile)
                    CNtlPLResourceManager.GetInstance().LoadAlphaBits(pNtlWorldSector.m_pTextureAlpha[i], pAlphaValueArray)

                fread(pNtlWorldSector.m_TextureMat[i][0], len(D3DXMATRIX), 1, pFile)
                fread(pNtlWorldSector.m_TextureMat[i][1], len(D3DXMATRIX), 1, pFile)
                fread(pNtlWorldSector.m_TextureMatAng[i], len(RwReal), 1, pFile)
                fread(pNtlWorldSector.m_TextureMatAdd[i], len(RwUInt8), 1, pFile)

                # #ifdef dNTL_WORLD_TOOL_MODE
                pCurFieldTexInfo.DLT[i].AngTexMat = pNtlWorldSector.m_TextureMatAng[i]
                pCurFieldTexInfo.DLT[i].AngTexAdd = pNtlWorldSector.m_TextureMatAdd[i]
                # #endif

        NTL_ARRAY_DELETE(pAlphaValueArray)

        # set material extension info.
        NtlWorlSectorSplat: "sRpNtlWorldSectorSplat" = None
        memset(NtlWorlSectorSplat, 0, len(sRpNtlWorldSectorSplat))
        NtlWorlSectorSplat.pNtlWorldSector = pNtlWorldSector
        RpNtlWorldSetSectorSplat(pMaterial, NtlWorlSectorSplat)

    return True

def SectorMaterialSaveIntoFile(self, pFile, pNtlWorldSector) -> "RwBool":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION):
        uiLength = 0

        # texture base layer
        uiLength = strlen(pNtlWorldSector.m_pTextureBase.name)
        fwrite(uiLength, len(RwUInt32), 1, pFile)
        fwrite(pNtlWorldSector.m_pTextureBase.name, len(RwChar) * uiLength, 1, pFile)
        fwrite(pNtlWorldSector.m_TextureMatBase[0], len(D3DXMATRIX), 1, pFile)
        fwrite(pNtlWorldSector.m_TextureMatBase[1], len(D3DXMATRIX), 1, pFile)
        fwrite(pNtlWorldSector.m_TextureMatAngBase, len(RwReal), 1, pFile)
        fwrite(pNtlWorldSector.m_TextureMatAddBase, len(RwUInt8), 1, pFile)

        for i in range(0, dNTL_SPLAT_LAYER_NUM):
            if pNtlWorldSector.m_pTextureSplat[i]:
                fwrite(s_bTrueFlag, len(RwBool), 1, pFile)

                uiLength = strlen(pNtlWorldSector.m_pTextureSplat[i].name)
                fwrite(uiLength, len(RwUInt32), 1, pFile)
                fwrite(pNtlWorldSector.m_pTextureSplat[i].name, len(RwChar) * uiLength, 1, pFile)

                if pNtlWorldSector.m_pTextureAlpha[i]:
                    fwrite(s_bTrueFlag, len(RwBool), 1, pFile)
                    CNtlPLResourceManager.GetInstance().SaveAlphaBits(pNtlWorldSector.m_pTextureAlpha[i], pFile)
                else:
                    fwrite(s_bFalseFlag, len(RwBool), 1, pFile)

                # texture matrix info; [0] 4 alpha map, [1] 4 detail map
                fwrite(pNtlWorldSector.m_TextureMat[i][0], len(D3DXMATRIX), 1, pFile)
                fwrite(pNtlWorldSector.m_TextureMat[i][1], len(D3DXMATRIX), 1, pFile)
                fwrite(pNtlWorldSector.m_TextureMatAng[i], len(RwReal), 1, pFile)
                fwrite(pNtlWorldSector.m_TextureMatAdd[i], len(RwUInt8), 1, pFile)
            else:

                fwrite(s_bFalseFlag, len(RwBool), 1, pFile)

    return True

def SectorMaterialSaveIntoFileFromFileMem(self, pFile, pFileMem) -> "BYTE":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        LenCopy = (len(RwChar) * rwTEXTUREBASENAMELENGTH) + (len(D3DXMATRIX) * 2) + (len(RwReal)) + (len(RwUInt8))

        fwrite(pFileMem, LenCopy, 1, pFile)
        pFileMem += LenCopy

        # texture detail layer
        for i in range(0, dNTL_SPLAT_LAYER_NUM):
            bBooleanFlag: "RwBool" = None
            CopyMemory(bBooleanFlag, pFileMem, len(RwBool))
            fwrite(bBooleanFlag, len(RwBool), 1, pFile)
            pFileMem += len(RwBool)

            if bBooleanFlag:
                fwrite(pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, pFile)
                pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

                CopyMemory(bBooleanFlag, pFileMem, len(RwBool))
                fwrite(bBooleanFlag, len(RwBool), 1, pFile)
                pFileMem += len(RwBool)

                if bBooleanFlag:
                    fwrite(pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, pFile)
                    pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

                    fwrite(pFileMem, len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum, 1, pFile)
                    pFileMem += len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum

                LenCopy = (len(D3DXMATRIX) * 2) + len(RwReal) + len(RwUInt8)
                fwrite(pFileMem, LenCopy, 1, pFile)
                pFileMem += LenCopy
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0
        CopyMemory(uiLength, pFileMem, len(RwUInt32))

        LenCopy = len(RwUInt32) + (len(RwChar) * uiLength) + (len(D3DXMATRIX) * 2) + (len(RwReal)) + (len(RwUInt8))

        fwrite(pFileMem, LenCopy, 1, pFile)
        pFileMem += LenCopy

        # texture detail layer
        for i in range(0, dNTL_SPLAT_LAYER_NUM):
            bBooleanFlag: "RwBool" = None
            CopyMemory(bBooleanFlag, pFileMem, len(RwBool))
            fwrite(bBooleanFlag, len(RwBool), 1, pFile)
            pFileMem += len(RwBool)

            if bBooleanFlag:
                CopyMemory(uiLength, pFileMem, len(RwUInt32))
                fwrite(pFileMem, len(RwUInt32) + (len(RwChar) * uiLength), 1, pFile)
                pFileMem += len(RwUInt32) + (len(RwChar) * uiLength)

                CopyMemory(bBooleanFlag, pFileMem, len(RwBool))
                fwrite(bBooleanFlag, len(RwBool), 1, pFile)
                pFileMem += len(RwBool)

                if bBooleanFlag:
                    fwrite(pFileMem, len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum, 1, pFile)
                    pFileMem += len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum

                LenCopy = (len(D3DXMATRIX) * 2) + len(RwReal) + len(RwUInt8)
                fwrite(pFileMem, LenCopy, 1, pFile)
                pFileMem += LenCopy

    return pFileMem

def SectorMaterialSaveIntoFileFromFileMemSplatTexMaxBlend(self, pFile, pFileMem, iStartIdx2Del) -> "BYTE":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        LenCopy = (len(RwChar) * rwTEXTUREBASENAMELENGTH) + (len(D3DXMATRIX) * 2) + (len(RwReal)) + (len(RwUInt8))

        fwrite(pFileMem, LenCopy, 1, pFile)
        pFileMem += LenCopy

        # temporary variables
        SplatTexExists = False
        SplatTexName = [0,]
        SplatATexExists = False
        SplatATexName = [0,]
        pSplatAlphaTex = NTL_NEW BYTE [dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum]
        SplatTexMat = [None] * 2  # was D3DXMATRIX[2]
        SplatAng: "RwReal" = None
        SplatAdd: "RwUInt8" = None

        # texture detail layer
        for i in range(0, dNTL_SPLAT_LAYER_NUM):
            CopyMemory(SplatTexExists, pFileMem, len(RwBool))
            pFileMem += len(RwBool)

            if SplatTexExists:
                CopyMemory(SplatTexName, pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH)
                pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

                CopyMemory(SplatATexExists, pFileMem, len(RwBool))
                pFileMem += len(RwBool)

                if SplatATexExists:
                    CopyMemory(SplatATexName, pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH)
                    pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

                    CopyMemory(pSplatAlphaTex, pFileMem, len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum)
                    pFileMem += len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum

                CopyMemory(SplatTexMat[0], pFileMem, len(D3DXMATRIX))
                pFileMem += len(D3DXMATRIX)

                CopyMemory(SplatTexMat[1], pFileMem, len(D3DXMATRIX))
                pFileMem += len(D3DXMATRIX)

                CopyMemory(SplatAng, pFileMem, len(RwReal))
                pFileMem += len(RwReal)

                CopyMemory(SplatAdd, pFileMem, len(RwUInt8))
                pFileMem += len(RwUInt8)

            if i <= iStartIdx2Del:
                fwrite(SplatTexExists, len(RwBool), 1, pFile)
                if SplatTexExists:
                    fwrite(SplatTexName, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, pFile)

                    fwrite(s_bFalseFlag, len(RwBool), 1, pFile)

                    fwrite(SplatTexMat[0], len(D3DXMATRIX), 1, pFile)
                    fwrite(SplatTexMat[1], len(D3DXMATRIX), 1, pFile)
                    fwrite(SplatAng, len(RwReal), 1, pFile)
                    fwrite(SplatAdd, len(RwUInt8), 1, pFile)
            else:
                fwrite(SplatTexExists, len(RwBool), 1, pFile)

                if SplatTexExists:
                    fwrite(SplatTexName, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, pFile)
                    fwrite(SplatATexExists, len(RwBool), 1, pFile)

                    if SplatATexExists:
                        fwrite(SplatATexName, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, pFile)
                        fwrite(pSplatAlphaTex, len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum, 1, pFile)

                    fwrite(SplatTexMat[0], len(D3DXMATRIX), 1, pFile)
                    fwrite(SplatTexMat[1], len(D3DXMATRIX), 1, pFile)
                    fwrite(SplatAng, len(RwReal), 1, pFile)
                    fwrite(SplatAdd, len(RwUInt8), 1, pFile)

        NTL_ARRAY_DELETE(pSplatAlphaTex)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0
        CopyMemory(uiLength, pFileMem, len(RwUInt32))

        LenCopy = len(RwUInt32) + (len(RwChar) * uiLength) + (len(D3DXMATRIX) * 2) + (len(RwReal)) + (len(RwUInt8))

        fwrite(pFileMem, LenCopy, 1, pFile)
        pFileMem += LenCopy

        # temporary variables
        SplatTexExists = False
        SplatTexName = [0,]
        SplatTexNameLength = 0
        SplatATexExists = False
        SplatATexName = [0,]
        pSplatAlphaTex = NTL_NEW BYTE [dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum]
        SplatTexMat = [None] * 2  # was D3DXMATRIX[2]
        SplatAng: "RwReal" = None
        SplatAdd: "RwUInt8" = None

        # texture detail layer
        for i in range(0, dNTL_SPLAT_LAYER_NUM):
            CopyMemory(SplatTexExists, pFileMem, len(RwBool))
            pFileMem += len(RwBool)

            if SplatTexExists:
                CopyMemory(SplatTexNameLength, pFileMem, len(RwUInt32))
                pFileMem += len(RwUInt32)

                CopyMemory(SplatTexName, pFileMem, len(RwChar) * SplatTexNameLength)
                pFileMem += len(RwChar) * SplatTexNameLength

                CopyMemory(SplatATexExists, pFileMem, len(RwBool))
                pFileMem += len(RwBool)

                if SplatATexExists:
                    CopyMemory(pSplatAlphaTex, pFileMem, len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum)
                    pFileMem += len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum

                CopyMemory(SplatTexMat[0], pFileMem, len(D3DXMATRIX))
                pFileMem += len(D3DXMATRIX)

                CopyMemory(SplatTexMat[1], pFileMem, len(D3DXMATRIX))
                pFileMem += len(D3DXMATRIX)

                CopyMemory(SplatAng, pFileMem, len(RwReal))
                pFileMem += len(RwReal)

                CopyMemory(SplatAdd, pFileMem, len(RwUInt8))
                pFileMem += len(RwUInt8)

            if i <= iStartIdx2Del:
                fwrite(SplatTexExists, len(RwBool), 1, pFile)
                if SplatTexExists:

                    fwrite(SplatTexNameLength, len(RwUInt32), 1, pFile)
                    fwrite(SplatTexName, len(RwChar) * SplatTexNameLength, 1, pFile)

                    fwrite(s_bFalseFlag, len(RwBool), 1, pFile)

                    fwrite(SplatTexMat[0], len(D3DXMATRIX), 1, pFile)
                    fwrite(SplatTexMat[1], len(D3DXMATRIX), 1, pFile)
                    fwrite(SplatAng, len(RwReal), 1, pFile)
                    fwrite(SplatAdd, len(RwUInt8), 1, pFile)
            else:
                fwrite(SplatTexExists, len(RwBool), 1, pFile)

                if SplatTexExists:
                    fwrite(SplatTexNameLength, len(RwUInt32), 1, pFile)
                    fwrite(SplatTexName, len(RwChar) * SplatTexNameLength, 1, pFile)

                    fwrite(SplatATexExists, len(RwBool), 1, pFile)

                    if SplatATexExists:
                        fwrite(pSplatAlphaTex, len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum, 1, pFile)

                    fwrite(SplatTexMat[0], len(D3DXMATRIX), 1, pFile)
                    fwrite(SplatTexMat[1], len(D3DXMATRIX), 1, pFile)
                    fwrite(SplatAng, len(RwReal), 1, pFile)
                    fwrite(SplatAdd, len(RwUInt8), 1, pFile)

        NTL_ARRAY_DELETE(pSplatAlphaTex)

    return pFileMem

def SectorMaterialSaveIntoFileFromFileMemSplatTexMinBlend(self, pFile, pFileMem, iIndices2Del) -> "BYTE":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        LenCopy = (len(RwChar) * rwTEXTUREBASENAMELENGTH) + (len(D3DXMATRIX) * 2) + (len(RwReal)) + (len(RwUInt8))

        fwrite(pFileMem, LenCopy, 1, pFile)
        pFileMem += LenCopy

        # temporary variables
        SplatTexExists = False
        SplatTexName = [0,]
        SplatATexExists = False
        SplatATexName = [0,]
        pSplatAlphaTex = NTL_NEW BYTE [dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum]
        SplatTexMat = [None] * 2  # was D3DXMATRIX[2]
        SplatAng: "RwReal" = None
        SplatAdd: "RwUInt8" = None

        # texture detail layer
        for i in range(0, dNTL_SPLAT_LAYER_NUM):
            CopyMemory(SplatTexExists, pFileMem, len(RwBool))
            pFileMem += len(RwBool)

            if SplatTexExists:
                CopyMemory(SplatTexName, pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH)
                pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

                CopyMemory(SplatATexExists, pFileMem, len(RwBool))
                pFileMem += len(RwBool)

                if SplatATexExists:
                    CopyMemory(SplatATexName, pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH)
                    pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

                    CopyMemory(pSplatAlphaTex, pFileMem, len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum)
                    pFileMem += len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum

                CopyMemory(SplatTexMat[0], pFileMem, len(D3DXMATRIX))
                pFileMem += len(D3DXMATRIX)

                CopyMemory(SplatTexMat[1], pFileMem, len(D3DXMATRIX))
                pFileMem += len(D3DXMATRIX)

                CopyMemory(SplatAng, pFileMem, len(RwReal))
                pFileMem += len(RwReal)

                CopyMemory(SplatAdd, pFileMem, len(RwUInt8))
                pFileMem += len(RwUInt8)

            if iIndices2Del[i]:
                fwrite(SplatTexExists, len(RwBool), 1, pFile)

                if SplatTexExists:
                    fwrite(SplatTexName, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, pFile)

                    fwrite(s_bFalseFlag, len(RwBool), 1, pFile)

                    fwrite(SplatTexMat[0], len(D3DXMATRIX), 1, pFile)
                    fwrite(SplatTexMat[1], len(D3DXMATRIX), 1, pFile)
                    fwrite(SplatAng, len(RwReal), 1, pFile)
                    fwrite(SplatAdd, len(RwUInt8), 1, pFile)
            else:
                fwrite(SplatTexExists, len(RwBool), 1, pFile)

                if SplatTexExists:
                    fwrite(SplatTexName, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, pFile)
                    fwrite(SplatATexExists, len(RwBool), 1, pFile)

                    if SplatATexExists:
                        fwrite(SplatATexName, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, pFile)
                        fwrite(pSplatAlphaTex, len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum, 1, pFile)

                    fwrite(SplatTexMat[0], len(D3DXMATRIX), 1, pFile)
                    fwrite(SplatTexMat[1], len(D3DXMATRIX), 1, pFile)
                    fwrite(SplatAng, len(RwReal), 1, pFile)
                    fwrite(SplatAdd, len(RwUInt8), 1, pFile)

        NTL_ARRAY_DELETE(pSplatAlphaTex)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0
        CopyMemory(uiLength, pFileMem, len(RwUInt32))

        LenCopy = len(RwUInt32) + (len(RwChar) * uiLength) + (len(D3DXMATRIX) * 2) + (len(RwReal)) + (len(RwUInt8))

        fwrite(pFileMem, LenCopy, 1, pFile)
        pFileMem += LenCopy

        # temporary variables
        SplatTexExists = False
        SplatTexName = [0,]
        SplatTexNameLength = 0
        SplatATexExists = False
        SplatATexName = [0,]
        pSplatAlphaTex = NTL_NEW BYTE [dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum]
        SplatTexMat = [None] * 2  # was D3DXMATRIX[2]
        SplatAng: "RwReal" = None
        SplatAdd: "RwUInt8" = None

        # texture detail layer
        for i in range(0, dNTL_SPLAT_LAYER_NUM):
            CopyMemory(SplatTexExists, pFileMem, len(RwBool))
            pFileMem += len(RwBool)

            if SplatTexExists:
                CopyMemory(SplatTexNameLength, pFileMem, len(RwUInt32))
                pFileMem += len(RwUInt32)

                CopyMemory(SplatTexName, pFileMem, len(RwChar) * SplatTexNameLength)
                pFileMem += len(RwChar) * SplatTexNameLength

                CopyMemory(SplatATexExists, pFileMem, len(RwBool))
                pFileMem += len(RwBool)

                if SplatATexExists:
                    CopyMemory(pSplatAlphaTex, pFileMem, len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum)
                    pFileMem += len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum

                CopyMemory(SplatTexMat[0], pFileMem, len(D3DXMATRIX))
                pFileMem += len(D3DXMATRIX)

                CopyMemory(SplatTexMat[1], pFileMem, len(D3DXMATRIX))
                pFileMem += len(D3DXMATRIX)

                CopyMemory(SplatAng, pFileMem, len(RwReal))
                pFileMem += len(RwReal)

                CopyMemory(SplatAdd, pFileMem, len(RwUInt8))
                pFileMem += len(RwUInt8)

            if iIndices2Del[i]:
                fwrite(SplatTexExists, len(RwBool), 1, pFile)

                if SplatTexExists:
                    fwrite(SplatTexNameLength, len(RwUInt32), 1, pFile)
                    fwrite(SplatTexName, len(RwChar) * SplatTexNameLength, 1, pFile)

                    fwrite(s_bFalseFlag, len(RwBool), 1, pFile)

                    fwrite(SplatTexMat[0], len(D3DXMATRIX), 1, pFile)
                    fwrite(SplatTexMat[1], len(D3DXMATRIX), 1, pFile)
                    fwrite(SplatAng, len(RwReal), 1, pFile)
                    fwrite(SplatAdd, len(RwUInt8), 1, pFile)
            else:
                fwrite(SplatTexExists, len(RwBool), 1, pFile)

                if SplatTexExists:
                    fwrite(SplatTexNameLength, len(RwUInt32), 1, pFile)
                    fwrite(SplatTexName, len(RwChar) * SplatTexNameLength, 1, pFile)

                    fwrite(SplatATexExists, len(RwBool), 1, pFile)

                    if SplatATexExists:
                        fwrite(pSplatAlphaTex, len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum, 1, pFile)

                    fwrite(SplatTexMat[0], len(D3DXMATRIX), 1, pFile)
                    fwrite(SplatTexMat[1], len(D3DXMATRIX), 1, pFile)
                    fwrite(SplatAng, len(RwReal), 1, pFile)
                    fwrite(SplatAdd, len(RwUInt8), 1, pFile)

        NTL_ARRAY_DELETE(pSplatAlphaTex)

    return pFileMem


def SectorMaterialSkipToFile(self, pFile) -> "RwInt32":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        TmpBool: "RwBool" = None
        uiLength = 0

        .fread(uiLength, len(RwUInt32), 1, pFile)
        .fseek(pFile, (len(RwChar) * uiLength) + (len(D3DXMATRIX) * 2) + len(RwReal) + len(RwUInt8), SEEK_CUR)

        for i in range(0, dNTL_SPLAT_LAYER_NUM):
            .fread(TmpBool, len(RwBool), 1, pFile)

            if TmpBool:
                .fread(uiLength, len(RwUInt32), 1, pFile)
                .fseek(pFile, len(RwChar) * uiLength, SEEK_CUR)
                .fread(TmpBool, len(RwBool), 1, pFile)

                if TmpBool:
                    .fseek(pFile, (len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum), SEEK_CUR)

                .fseek(pFile, (len(D3DXMATRIX) * 2) + len(RwReal) + len(RwUInt8), SEEK_CUR)

    return .ftell(pFile)

def SectorMaterialSkipToFileMem(self, pFileMem) -> "BYTE":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        LenCopy = (len(RwChar) * rwTEXTUREBASENAMELENGTH) + (len(D3DXMATRIX) * 2) + (len(RwReal)) + (len(RwUInt8))

        pFileMem += LenCopy

        # texture detail layer
        for i in range(0, dNTL_SPLAT_LAYER_NUM):
            bBooleanFlag: "RwBool" = None
            CopyMemory(bBooleanFlag, pFileMem, len(RwBool))
            pFileMem += len(RwBool)

            if bBooleanFlag:
                pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

                CopyMemory(bBooleanFlag, pFileMem, len(RwBool))
                pFileMem += len(RwBool)

                if bBooleanFlag:
                    pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH
                    pFileMem += len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum

                LenCopy = (len(D3DXMATRIX) * 2) + len(RwReal) + len(RwUInt8)
                pFileMem += LenCopy
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0
        CopyMemory(uiLength, pFileMem, len(RwUInt32))

        LenCopy = len(RwUInt32) + (len(RwChar) * uiLength) + (len(D3DXMATRIX) * 2) + (len(RwReal)) + (len(RwUInt8))

        pFileMem += LenCopy

        # texture detail layer
        for i in range(0, dNTL_SPLAT_LAYER_NUM):
            bBooleanFlag: "RwBool" = None
            CopyMemory(bBooleanFlag, pFileMem, len(RwBool))
            pFileMem += len(RwBool)

            if bBooleanFlag:
                CopyMemory(uiLength, pFileMem, len(RwUInt32))
                pFileMem += len(RwUInt32) + (len(RwChar) * uiLength)

                CopyMemory(bBooleanFlag, pFileMem, len(RwBool))
                pFileMem += len(RwBool)

                if bBooleanFlag:
                    pFileMem += len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum

                LenCopy = (len(D3DXMATRIX) * 2) + len(RwReal) + len(RwUInt8)
                pFileMem += LenCopy

    return pFileMem

def SectorHeightfieldLoadFromFile(self, pFile, pVertexList) -> "RwBool":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        vBasedPos: "RwV3d" = None
        fread(vBasedPos,len(RwV3d), 1, pFile)

        for z in range(0, dGET_WORLD_PARAM().WorldSectorVertNum):
            for x in range(0, dGET_WORLD_PARAM().WorldSectorVertNum):
                pVertexList.x = vBasedPos.x - x * RwReal(dGET_WORLD_PARAM().WorldSectorTileSize)
                pVertexList.z = vBasedPos.z + z * RwReal(dGET_WORLD_PARAM().WorldSectorTileSize)
                fread(pVertexList.y,len(RwReal), 1, pFile)
                pVertexList += 1

    return True

def SectorHeightfieldSaveIntoFile(self, pFile, pNtlWorldSector) -> "RwBool":
    pVertexList = RpMorphTargetGetVertices(pNtlWorldSector.m_pAtomic.geometry.morphTarget)

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION_OLD):
        fwrite(pVertexList, len(RwV3d) * dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum, 1, pFile)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION):
        fwrite(pVertexList, len(RwV3d), 1, pFile)
        for z in range(0, dGET_WORLD_PARAM().WorldSectorVertNum):
            for x in range(0, dGET_WORLD_PARAM().WorldSectorVertNum):
                fwrite(pVertexList.y, len(RwReal), 1, pFile)
                pVertexList += 1

    return True

def SectorHeightfieldSaveIntoFileFromFileMem(self, pFile, pFileMem) -> "BYTE":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        LenHeightfieldFileSize = (len(RwV3d) * dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum)

        fwrite(pFileMem, LenHeightfieldFileSize, 1, pFile)
        pFileMem += LenHeightfieldFileSize
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        LenHeightfieldFileSize = len(RwV3d) + (len(RwReal) * dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum)

        fwrite(pFileMem, LenHeightfieldFileSize, 1, pFile)
        pFileMem += LenHeightfieldFileSize

    return pFileMem

def SectorHeightfieldSaveIntoFileFromFileMemDiff(self, pFile, pFileMemDst, pFileMemSrc) -> None:
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        NumVert = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum
        RwV3d PosDst, PosSrc
        pBufVert = NTL_NEW RwV3d [NumVert]

        for i in range(0, NumVert):
            CopyMemory(PosSrc, pFileMemSrc, len(RwV3d))
            CopyMemory(PosDst, pFileMemDst, len(RwV3d))
            pFileMemSrc += len(RwV3d)
            pFileMemDst += len(RwV3d)

            PosDst.y = PosSrc.y
            CopyMemory(pBufVert[i], PosDst, len(RwV3d))

        fwrite(pBufVert, len(RwV3d) * NumVert, 1, pFile)

        NTL_ARRAY_DELETE(pBufVert)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        fwrite(pFileMemDst, len(RwV3d), 1, pFile)
        pFileMemDst += len(RwV3d)
        pFileMemSrc += len(RwV3d)

        fwrite(pFileMemSrc, len(RwReal) * dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum, 1, pFile)

def SectorHeightfieldSkipToFile(self, pFile) -> "RwInt32":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        .fseek(pFile, len(RwV3d) + (len(RwReal) * dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum), SEEK_CUR)

    return .ftell(pFile)

def SectorHeightfieldSkipToFileGetVertex(self, pFile, iStartIdx, iCount, pResult) -> "RwInt32":
    iPostSkipCnt = (dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum) - (iStartIdx + iCount)

    DBO_ASSERTE(iPostSkipCnt >= 0)
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        vBasedPos: "RwV3d" = None
        .fread(vBasedPos,len(RwV3d), 1, pFile)
        .fseek(pFile, len(RwReal) * iStartIdx, SEEK_CUR)
        for z in range(iStartIdx / dGET_WORLD_PARAM().WorldSectorVertNum, dGET_WORLD_PARAM().WorldSectorVertNum):
            if iCount <= 0:
                break
            for x in range(iStartIdx % dGET_WORLD_PARAM().WorldSectorVertNum, dGET_WORLD_PARAM().WorldSectorVertNum):
                if iCount -= 1 <= 0:
                    break

                pResult.x = vBasedPos.x - x * RwReal(dGET_WORLD_PARAM().WorldSectorTileSize)
                pResult.z = vBasedPos.z + z * RwReal(dGET_WORLD_PARAM().WorldSectorTileSize)
                fread(pResult.y,len(RwReal), 1, pFile)
                pResult += 1
        .fseek(pFile, len(RwReal) * iPostSkipCnt, SEEK_CUR)
    return .ftell(pFile)

def SectorHeightfieldSkipToFileMem(self, pFileMem) -> "BYTE":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        pFileMem += (len(RwV3d) * dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        pFileMem += len(RwV3d) + (len(RwReal) * dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum)

    return pFileMem

def SectorHeightfieldSkipToFileMemGetVertex(self, pFileMem, iStartIdx, iCount, pResult) -> "BYTE":
    iPostSkipCnt = (dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum) - (iStartIdx + iCount)

    DBO_ASSERTE(iPostSkipCnt >= 0)
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        pFileMem += len(RwV3d) * iStartIdx
        CopyMemory(pResult, pFileMem, len(RwV3d) * iCount)
        pFileMem += len(RwV3d) * iCount
        pFileMem += len(RwV3d) * iPostSkipCnt
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        vBasedPos: "RwV3d" = None
        CopyMemory(vBasedPos, pFileMem, len(RwV3d))
        pFileMem += len(RwV3d)

        pFileMem += len(RwReal) * iStartIdx
        for z in range(iStartIdx / dGET_WORLD_PARAM().WorldSectorVertNum, dGET_WORLD_PARAM().WorldSectorVertNum):
            if iCount <= 0:
                break
            for x in range(iStartIdx % dGET_WORLD_PARAM().WorldSectorVertNum, dGET_WORLD_PARAM().WorldSectorVertNum):
                if iCount -= 1 <= 0:
                    break

                pResult.x = vBasedPos.x - x * RwReal(dGET_WORLD_PARAM().WorldSectorTileSize)
                pResult.z = vBasedPos.z + z * RwReal(dGET_WORLD_PARAM().WorldSectorTileSize)
                CopyMemory(pResult.y, pFileMem, len(RwReal))
                pFileMem += len(RwReal)
                pResult += 1

        pFileMem += len(RwReal) * iPostSkipCnt
    return pFileMem

def SectorPrelightsLoadFromFile(self, pFile, pPrelights) -> "RwBool":
    # load prelight color
    fread(pPrelights, len(RwRGBA) * dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum, 1, pFile)

    return True

def SectorPrelightsSaveIntoFile(self, pFile, pNtlWorldSector) -> "RwBool":
    pPrelights = RpGeometryGetPreLightColors(pNtlWorldSector.m_pAtomic.geometry)
    fwrite(pPrelights, len(RwRGBA) * dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum, 1, pFile)

    return True

def SectorPrelightsSaveIntoFileFromFileMem(self, pFile, pFileMem) -> "BYTE":
    NumVert = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum

    fwrite(pFileMem, len(RwRGBA) * NumVert, 1, pFile)
    pFileMem += (len(RwRGBA) * NumVert)

    return pFileMem

def SectorPrelightsSkipToFile(self, pFile) -> "RwInt32":
    .fseek(pFile, len(RwRGBA) * dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum, SEEK_CUR)

    return .ftell(pFile)

def SectorPrelightsSkipToFileMem(self, pFileMem) -> "BYTE":
    NumVert = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum

    pFileMem += (len(RwRGBA) * NumVert)

    return pFileMem

def SectorObjectLoadFromFile(self, pFile, pNtlWorldSector, eActiveWorldType) -> "RwBool":
    # a sector that still holds its objects keeps them; the objects in the file are skipped so the
    # rest of the field is read from the right place (returning without reading them broke every
    # following read of the field: empty texture and shoreline names)
    if not pNtlWorldSector.m_vecNtlPLEntityOrnament.empty():
        SectorObjectSkipToFile(pFile, eActiveWorldType)
        return False

    iNum = 0

    fread(iNum, len(RwInt32), 1, pFile)
    # #ifndef dNTL_WORLD_TOOL_MODE
    NtlEventTriDoodads: "sNTL_EVENT_TRI_DOODADS" = None
    if iNum:
        NtlEventTriDoodads.FlgTriDoodads = 0
        NtlEventTriDoodads.vecDat.reserve(10)
    # #endif
    for i in range(0, iNum):
        pNtlPLObject = ObjectLoadFromFile(pFile, eActiveWorldType)
        if pNtlPLObject:
            # #ifndef dNTL_WORLD_TOOL_MODE
            if (pNtlPLObject.GetFlags() & NTL_PLEFLAG_TRIGGER) == NTL_PLEFLAG_TRIGGER:
                NtlEventTriDoodads.vecDat.push_back(pNtlPLObject)
            # #endif

            pNtlWorldSector.m_vecNtlPLEntityOrnament.push_back(pNtlPLObject)

    # #ifndef dNTL_WORLD_TOOL_MODE
    if NtlEventTriDoodads.vecDat.size():
        CNtlPLEventGenerator.OnTriDoodadsEvent(NtlEventTriDoodads)
        NtlEventTriDoodads.vecDat.clear()
    # #endif

    # #ifdef dNTL_WORLD_TOOL_MODE
    CNtlPLObject.LoadSwapFile(pNtlWorldSector.DatumPoint.x, pNtlWorldSector.DatumPoint.y, pNtlWorldSector.DatumPoint.z)
    # #endif

    return True

def SectorObjectSaveIntoFile(self, pFile, pNtlWorldSector, eActiveWorldType) -> "RwBool":
    iNum = 0

    iNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityOrnament.size())
    fwrite(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLObject = CNtlPLObject(pNtlWorldSector.m_vecNtlPLEntityOrnament.at(i))

        ObjectSaveIntoFile(pFile, pNtlPLObject, eActiveWorldType)

    return True

def SectorObjectSaveIntoFileFromFileMem(self, pFile, pFileMem, eActiveWorldType, iIdxSrcField=-1 */, iIdxDstField=-1 */, pWorldFieldMgr=None */) -> "BYTE":
    iNum = 0

    vOffset: "RwV3d" = None
    if pWorldFieldMgr:
        vOffset = pWorldFieldMgr.GetFieldRelativeCoord(iIdxSrcField, iIdxDstField)
    else:
        vOffset.z = vOffset.x = 0.0
    vOffset.y = 0.0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    .fwrite(iNum, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = ObjectSaveIntoFileFromFileMem(pFile, pFileMem, eActiveWorldType, vOffset)

    return pFileMem

def SectorObjectSaveIntoFileFromFileMemRevisionPos(self, pFile, pFileMem, eActiveWorldType, pBBox) -> "BYTE":
    iNum = 0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    .fwrite(iNum, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = ObjectSaveIntoFileFromFileMemRevisionPos(pFile, pFileMem, eActiveWorldType, pBBox)

    return pFileMem

def SectorObjectSaveIntoFileFromFileMemPEC(self, pFile, pFileMem, eActiveWorldType) -> "BYTE":
    iNum = 0
    iPECCnt = 0

    pRewind = pFileMem

    CopyMemory(iNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        bResult = False
        pFileMem = ObjectSkipToFileMemGetEnabledPEC(pFileMem, eActiveWorldType, bResult)
        if bResult:
            iPECCnt += 1

    fwrite(iPECCnt, len(RwInt32), 1, pFile)

    pFileMem = pRewind
    CopyMemory(iNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = ObjectSaveIntoFileFromFileMemPEC(pFile, pFileMem, eActiveWorldType)

    return pFileMem

def SectorObjectSaveIntoFileFromFileMemVisibilityDistance(self, pFile, pFileMem, eActiveWorldType, fVD, fMinVD, fMaxVD) -> "BYTE":
    iNum = 0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    .fwrite(iNum, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = ObjectSaveIntoFileFromFileMemVisibilityDistance(pFile, pFileMem, eActiveWorldType, fVD, fMinVD, fMaxVD)

    return pFileMem

def SectorObjectSkipToFile(self, pFile, eActiveWorldType) -> "RwInt32":
    iNum = 0

    fread(iNum, len(RwInt32), 1, pFile)

    for i in range(0, iNum):
        ObjectSkipToFile(pFile, eActiveWorldType)

    return ftell(pFile)

def SectorObjectSkipToFileMem(self, pFileMem, eActiveWorldType) -> "BYTE":
    iNum = 0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = ObjectSkipToFileMem(pFileMem, eActiveWorldType)

    return pFileMem

def ObjectLoadFromFile(self, pFile, eActiveWorldType) -> "CNtlPLObject":
    acName = [None] * 128  # was RwChar[128]
    avSRT = [None] * 3  # was RwV3d[3]
    uiObjectType = EPL_OBJECT_TYPE_OUTDOOR_OBJECT

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        uiLength = 0

        fread(uiLength, len(RwUInt32), 1, pFile)
        fread(acName, len(RwChar) * uiLength, 1, pFile)
        acName[uiLength] = '\0'

    fread(avSRT[0], len(RwV3d), 1, pFile)
    fread(avSRT[1], len(RwV3d), 1, pFile)
    fread(avSRT[2], len(RwV3d), 1, pFile)
    fread(uiObjectType, len(RwUInt32), 1, pFile)

    sCreateParam: "SPLObjectCreateParam" = None
    sCreateParam.pPos = avSRT[2]
    sCreateParam.bLoadMap = dGET_WORLD_PARAM().Loading

    bLoadScheduling = CNtlPLResourceManager.GetInstance().IsLoadScheduling()
    if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
        sCreateParam.bLoadMap = True
        CNtlPLResourceManager.GetInstance().SetLoadScheduling(False)

    pNtlPLObject = CNtlPLObject(GetSceneManager().CreateEntity(PLENTITY_OBJECT, acName, sCreateParam))
    DBO_ASSERT(pNtlPLObject, "Entity create failed.")

    CNtlPLResourceManager.GetInstance().SetLoadScheduling(bLoadScheduling)

    pNtlPLObject.SetScale(avSRT[0])
    pNtlPLObject.SetRotate(avSRT[1].x, avSRT[1].y, avSRT[1].z)
    pNtlPLObject.SetPosition(avSRT[2])

    pNtlPLObject.SetObjectType(uiObjectType)

    if pNtlPLObject.GetPlayAnim():
        pNtlPLObject.SetPlayAnimTime(NtlRandomNumber(0.0, 1.0))

    # #ifdef dNTL_WORLD_TOOL_MODE
    # doodads visibility distance culling mode setting
    pNtlPLObject.SetFadeEnable(True)
    # #endif

    pNtlPLObject.LoadFromFile(pFile, eActiveWorldType)

    return pNtlPLObject

def ObjectSaveIntoFile(self, pFile, pNtlPLObject, eActiveWorldType) -> "RwBool":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION):
        acName = [None] * 128  # was RwChar[128]
        uiLength = 0

        strcpy_s(acName, 128, RwChar(pNtlPLObject.GetName()))
        uiLength = strlen(acName)

        fwrite(uiLength, len(RwUInt32), 1, pFile)
        fwrite(acName, len(RwChar) * uiLength, 1, pFile)

    avSRT = [None] * 3  # was RwV3d[3]
    avSRT[0] = *pNtlPLObject.GetScale()
    avSRT[1] = *pNtlPLObject.GetRotate()
    avSRT[2] = pNtlPLObject.GetPosition()
    fwrite(avSRT[0], len(RwV3d), 1, pFile)
    fwrite(avSRT[1], len(RwV3d), 1, pFile)
    fwrite(avSRT[2], len(RwV3d), 1, pFile)

    uiObjectType = pNtlPLObject.GetObjectType()
    fwrite(uiObjectType, len(RwUInt32), 1, pFile)

    return pNtlPLObject.SaveIntoFile(pFile, eActiveWorldType)

def ObjectSaveIntoFileFromFileMem(self, pFile, pFileMem, eActiveWorldType, pvOffset) -> "BYTE":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        # Obj. name
        .fwrite(pFileMem, len(RwChar) * 128, 1, pFile)
        pFileMem += len(RwChar) * 128
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        # Obj. name
        uiLength = 0
        CopyMemory(uiLength, pFileMem, len(RwUInt32))
        .fwrite(uiLength, len(RwUInt32), 1, pFile)
        pFileMem += len(RwUInt32)

        .fwrite(pFileMem, (len(RwChar) * uiLength), 1, pFile)
        pFileMem += (len(RwChar) * uiLength)

    # Scaling, Rotation, Translation
    .fwrite(pFileMem, len(RwV3d), 1, pFile)
    pFileMem += len(RwV3d)

    .fwrite(pFileMem, len(RwV3d), 1, pFile)
    pFileMem += len(RwV3d)

    vPos: "RwV3d" = None
    CopyMemory(vPos, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    if pvOffset:
        vPos.x += pvOffset.x
        vPos.y += pvOffset.y
        vPos.z += pvOffset.z
    .fwrite(vPos, len(RwV3d), 1, pFile)

    uiObjectType: "RwUInt32" = None
    CopyMemory(uiObjectType, pFileMem, len(RwUInt32))
    .fwrite(uiObjectType, len(RwUInt32), 1, pFile)
    pFileMem += len(RwUInt32)

    return CNtlPLObject.SaveIntoFileFromFileMem(pFile, pFileMem, eActiveWorldType, uiObjectType)

def ObjectSaveIntoFileFromFileMemRevisionPos(self, pFile, pFileMem, eActiveWorldType, pBBox) -> "BYTE":
    acName = [None] * 128  # was RwChar[128]
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        # Obj. name
        .fwrite(pFileMem, len(RwChar) * 128, 1, pFile)
        CopyMemory(acName, pFileMem, len(RwChar) * 128)
        pFileMem += len(RwChar) * 128
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        # Obj. name
        uiLength = 0

        CopyMemory(uiLength, pFileMem, len(RwUInt32))
        .fwrite(uiLength, len(RwUInt32), 1, pFile)
        pFileMem += len(RwUInt32)

        CopyMemory(acName, pFileMem, len(RwChar) * 128)
        acName[uiLength] = '\0'

        .fwrite(acName, (len(RwChar) * uiLength), 1, pFile)
        pFileMem += (len(RwChar) * uiLength)

    # Scaling, Rotation, Translation
    .fwrite(pFileMem, len(RwV3d), 1, pFile)
    pFileMem += len(RwV3d)

    .fwrite(pFileMem, len(RwV3d), 1, pFile)
    pFileMem += len(RwV3d)

    vPos: "RwV3d" = None
    CopyMemory(vPos, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    if not (vPos.x >= pBBox.inf.x and vPos.z >= pBBox.inf.z and vPos.x < pBBox.sup.x and vPos.z < pBBox.sup.z):
        vPos.x = pBBox.inf.x + (dGET_WORLD_PARAM().WorldSectorSize / 2)
        vPos.z = pBBox.inf.z + (dGET_WORLD_PARAM().WorldSectorSize / 2)

        DBO_TRACE((False), "InvalidSectorLink : " << acName << "(" << vPos.x << "," << vPos.y << "," << vPos.z << ")")
    .fwrite(vPos, len(RwV3d), 1, pFile)

    uiObjectType: "RwUInt32" = None
    CopyMemory(uiObjectType, pFileMem, len(RwUInt32))
    .fwrite(uiObjectType, len(RwUInt32), 1, pFile)
    pFileMem += len(RwUInt32)

    return CNtlPLObject.SaveIntoFileFromFileMem(pFile, pFileMem, eActiveWorldType, uiObjectType)

def ObjectSaveIntoFileFromFileMemPEC(self, pFile, pFileMem, eActiveWorldType) -> "BYTE":
    acName = [ 0, ]
    avSRT = [None] * 3  # was RwV3d[3]

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        CopyMemory(acName, pFileMem, (len(RwChar) * 128))
        pFileMem += (len(RwChar) * 128)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0

        CopyMemory(uiLength, pFileMem, len(RwUInt32))
        pFileMem += len(RwUInt32)

        CopyMemory(acName, pFileMem, (len(RwChar) * uiLength))
        pFileMem += (len(RwChar) * uiLength)
        acName[uiLength] = '\0'

    CopyMemory(avSRT[0], pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)

    CopyMemory(avSRT[1], pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)

    CopyMemory(avSRT[2], pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)

    uiObjectType: "RwUInt32" = None
    CopyMemory(uiObjectType, pFileMem, len(RwUInt32))
    pFileMem += len(RwUInt32)

    bResult = False
    pFileMem = CNtlPLObject.SkipToFileMemGetEnabledPEC(pFileMem, eActiveWorldType, uiObjectType, bResult)
    if bResult:
        fwrite(acName, (len(RwChar) * 128), 1, pFile)
        fwrite(avSRT[0], len(RwV3d), 1, pFile)
        fwrite(avSRT[1], len(RwV3d), 1, pFile)
        fwrite(avSRT[2], len(RwV3d), 1, pFile)

    return pFileMem

def ObjectSaveIntoFileFromFileMemVisibilityDistance(self, pFile, pFileMem, eActiveWorldType, fVD, fMinVD, fMaxVD) -> "BYTE":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        # Obj. name
        .fwrite(pFileMem, len(RwChar) * 128, 1, pFile)
        pFileMem += len(RwChar) * 128
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0
        CopyMemory(uiLength, pFileMem, len(RwUInt32))
        .fwrite(uiLength, len(RwUInt32), 1, pFile)
        pFileMem += len(RwUInt32)

        .fwrite(pFileMem, len(RwChar) * uiLength, 1, pFile)
        pFileMem += len(RwChar) * uiLength

    # Scaling, Rotation, Translation
    .fwrite(pFileMem, len(RwV3d), 1, pFile)
    pFileMem += len(RwV3d)

    .fwrite(pFileMem, len(RwV3d), 1, pFile)
    pFileMem += len(RwV3d)

    vPos: "RwV3d" = None
    CopyMemory(vPos, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    .fwrite(vPos, len(RwV3d), 1, pFile)

    uiObjectType: "RwUInt32" = None
    CopyMemory(uiObjectType, pFileMem, len(RwUInt32))
    .fwrite(uiObjectType, len(RwUInt32), 1, pFile)
    pFileMem += len(RwUInt32)

    return CNtlPLObject.SaveIntoFileFromFileMemVisibilityDistance(pFile, pFileMem, eActiveWorldType, uiObjectType, fVD, fMinVD, fMaxVD)

def ObjectSkipToFile(self, pFile, eActiveWorldType) -> "RwInt32":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        uiLength = 0
        fread(uiLength, len(RwUInt32), 1, pFile)
        .fseek(pFile, (len(RwChar) * uiLength), SEEK_CUR)  # Obj. Name

    .fseek(pFile, (len(RwV3d) * 3), SEEK_CUR)  # Scaling, Rotation, Translation

    uiObjectType: "RwUInt32" = None
    .fread(uiObjectType, len(RwUInt32), 1,pFile)

    return CNtlPLObject.SkipToFile(pFile, eActiveWorldType, uiObjectType)

def ObjectSkipToFileMem(self, pFileMem, eActiveWorldType) -> "BYTE":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        # Obj. name
        pFileMem += len(RwChar) * 128
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0
        CopyMemory(uiLength, pFileMem, len(RwUInt32))
        pFileMem +=len(RwUInt32)

        # Obj. name
        pFileMem += len(RwChar) * uiLength

    # Scaling, Rotation, Translation
    pFileMem += len(RwV3d) * 3

    uiObjectType: "RwUInt32" = None
    CopyMemory(uiObjectType, pFileMem, len(RwUInt32))
    pFileMem += len(RwUInt32)

    return CNtlPLObject.SkipToFileMem(pFileMem, eActiveWorldType, uiObjectType)

def ObjectSkipToFileMemGetEnabledTrigger(self, pFileMem, eActiveWorldType, pResult) -> "BYTE":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        # Obj. name
        pFileMem += len(RwChar) * 128
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0
        CopyMemory(uiLength, pFileMem, len(RwUInt32))
        pFileMem +=len(RwUInt32)

        # Obj. name
        pFileMem += len(RwChar) * uiLength

    # Scaling, Rotation, Translation
    pFileMem += len(RwV3d) * 3

    uiObjectType: "RwUInt32" = None
    CopyMemory(uiObjectType, pFileMem, len(RwUInt32))
    pFileMem += len(RwUInt32)

    return CNtlPLObject.SkipToFileMemGetEnabledTrigger(pFileMem, eActiveWorldType, uiObjectType, pResult)

def ObjectSkipToFileMemGetEnabledPEC(self, pFileMem, eActiveWorldType, pResult) -> "BYTE":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        # Obj. name
        pFileMem += len(RwChar) * 128
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0
        CopyMemory(uiLength, pFileMem, len(RwUInt32))
        pFileMem +=len(RwUInt32)

        # Obj. name
        pFileMem += len(RwChar) * uiLength

    # Scaling, Rotation, Translation
    pFileMem += len(RwV3d) * 3

    uiObjectType: "RwUInt32" = None
    CopyMemory(uiObjectType, pFileMem, len(RwUInt32))
    pFileMem += len(RwUInt32)

    return CNtlPLObject.SkipToFileMemGetEnabledPEC(pFileMem, eActiveWorldType, uiObjectType, pResult)

def SectorObjectSaveIntoFileFromFileMemDiff(self, pFile, pFileMemDst, pFileMemSrc, eActiveWorldType, iIdxSrcField=-1 */, iIdxDstField=-1 */, pWorldFieldMgr=None */) -> None:
    iNum = 0
    pFileMem = None

    iDstTriggerCnt = 0
    iSrcNonTriggerCnt = 0

    vOffset: "RwV3d" = None
    if pWorldFieldMgr:
        vOffset = pWorldFieldMgr.GetFieldRelativeCoord(iIdxSrcField, iIdxDstField)
    else:
        vOffset.z = vOffset.x = 0.0
    vOffset.y = 0.0

    pFileMem = pFileMemDst
    CopyMemory(iNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        bEnabled = False
        pFileMem = ObjectSkipToFileMemGetEnabledTrigger(pFileMem, eActiveWorldType, bEnabled)
        if bEnabled:
            iDstTriggerCnt += 1

    pFileMem = pFileMemSrc
    CopyMemory(iNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        bEnabled = False
        pFileMem = ObjectSkipToFileMemGetEnabledTrigger(pFileMem, eActiveWorldType, bEnabled)
        if not bEnabled:
            iSrcNonTriggerCnt += 1

    # Merge 占쏙옙 占쏙옙 占쏙옙占쏙옙占쏙옙 fwrite 占싼댐옙.
    iNum = iDstTriggerCnt + iSrcNonTriggerCnt
    fwrite(iNum, len(RwInt32), 1, pFile)

    # dest trigger save
    pFileMem = pFileMemDst
    CopyMemory(iNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        bEnabled: "RwBool" = None
        pRewind = pFileMem

        pFileMem = ObjectSkipToFileMemGetEnabledTrigger(pFileMem, eActiveWorldType, bEnabled)
        if bEnabled:
            # Trigger ��� �����Ѵ�. pFileMem�� �̹� file pos�� Skip �� �����̹Ƿ� rewind pos�� �ذ�����.
            pFileMem = ObjectSaveIntoFileFromFileMem(pFile, pRewind, eActiveWorldType)

    pFileMem = pFileMemSrc
    CopyMemory(iNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        bEnabled: "RwBool" = None
        pRewind = pFileMem

        pFileMem = ObjectSkipToFileMemGetEnabledTrigger(pFileMem, eActiveWorldType, bEnabled)
        if not bEnabled:
            # Trigger �ƴ϶�� �����Ѵ�. pFileMem�� �̹� file pos�� Skip �� �����̹Ƿ� rewind pos�� �ذ�����.
            # FieldIdx�� �ٸ� ��� vOffset���� Object�� ��ġ�� �ٸ��� �����ؾ� �Ѵ�.
            pFileMem = ObjectSaveIntoFileFromFileMem(pFile, pRewind, eActiveWorldType, vOffset)

def SectorWaterLoadFromFile(self, pFile, pNtlWorldSector) -> "RwBool":
    bBooleanFlag: "RwBool" = None
    fread(bBooleanFlag, len(RwBool), 1, pFile)

    if bBooleanFlag:
        SectorWaterAttr: "sSECTOR_WATER_ATTR" = None
        fread(SectorWaterAttr._Height, len(RwReal), 1, pFile)
        fread(SectorWaterAttr._RGBA, len(RwRGBA), 1, pFile)
        fread(SectorWaterAttr._RenderstateSrc, len(DWORD), 1, pFile)
        fread(SectorWaterAttr._RenderstateDst, len(DWORD), 1, pFile)
        fread(SectorWaterAttr._RotTrans, len(RwReal), 1, pFile)
        fread(SectorWaterAttr._SclTrans, len(RwReal), 1, pFile)
        fread(SectorWaterAttr._DepthMapSize, len(RwInt32),1, pFile)
        fread(SectorWaterAttr._DepthMapHeightVariation[0], len(RwReal), 1, pFile)
        fread(SectorWaterAttr._DepthMapHeightVariation[1], len(RwReal), 1, pFile)
        fread(SectorWaterAttr._IdxSequence, len(RwInt32),1, pFile)

        pSceneManager = CNtlPLVisualManager(GetSceneManager())
        pSceneManager.GetWater().OnCreate(pNtlWorldSector, SectorWaterAttr)

        .fread(bBooleanFlag, len(RwBool), 1, pFile)
        if bBooleanFlag:
            pNtlWorldSector.m_pWater._pDepthMap = CNtlPLResourceManager.GetInstance().CreateTexture("DepthMap", SectorWaterAttr._DepthMapSize, SectorWaterAttr._DepthMapSize, 32, rwRASTERFORMAT8888)

            RwTextureSetAddressing(pNtlWorldSector.m_pWater._pDepthMap, rwTEXTUREADDRESSCLAMP)
            RwTextureSetFilterMode(pNtlWorldSector.m_pWater._pDepthMap, rwFILTERLINEAR)

            pTmp = NTL_NEW BYTE [SectorWaterAttr._DepthMapSize * SectorWaterAttr._DepthMapSize]
            .fread(pTmp, len(BYTE) * SectorWaterAttr._DepthMapSize * SectorWaterAttr._DepthMapSize, 1, pFile)
            CNtlPLResourceManager.GetInstance().LoadAlphaBits(pNtlWorldSector.m_pWater._pDepthMap, pTmp)
            NTL_ARRAY_DELETE(pTmp)

    return True

def SectorWaterSaveIntoFile(self, pFile, pNtlWorldSector) -> "RwBool":
    pSectorWaterAttr = pNtlWorldSector.m_pWater

    if pSectorWaterAttr:
        fwrite(s_bTrueFlag, len(RwBool), 1, pFile)
        fwrite(pSectorWaterAttr._Height, len(RwReal), 1, pFile)
        fwrite(pSectorWaterAttr._RGBA, len(RwRGBA), 1, pFile)
        fwrite(pSectorWaterAttr._RenderstateSrc, len(DWORD), 1, pFile)
        fwrite(pSectorWaterAttr._RenderstateDst, len(DWORD), 1, pFile)
        fwrite(pSectorWaterAttr._RotTrans, len(RwReal), 1, pFile)
        fwrite(pSectorWaterAttr._SclTrans, len(RwReal), 1, pFile)
        fwrite(pSectorWaterAttr._DepthMapSize, len(RwInt32), 1, pFile)
        fwrite(pSectorWaterAttr._DepthMapHeightVariation[0], len(RwReal), 1, pFile)
        fwrite(pSectorWaterAttr._DepthMapHeightVariation[1], len(RwReal), 1, pFile)
        fwrite(pSectorWaterAttr._IdxSequence, len(RwInt32), 1, pFile)

        if pSectorWaterAttr._pDepthMap:
            fwrite(s_bTrueFlag, len(RwBool), 1, pFile)
            CNtlPLResourceManager.GetInstance().SaveAlphaBits(pSectorWaterAttr._pDepthMap, pFile)
        else:
            fwrite(s_bFalseFlag, len(RwBool), 1, pFile)
    else:
        fwrite(s_bFalseFlag, len(RwBool), 1, pFile)

    return True

def SectorWaterSaveIntoFileFromFileMem(self, pFile, pFileMem) -> "BYTE":
    # water existence
    bBooleanFlag: "RwInt32" = None
    CopyMemory(bBooleanFlag, pFileMem, len(RwBool))
    .fwrite(bBooleanFlag, len(RwBool), 1, pFile)
    pFileMem += len(RwBool)

    if bBooleanFlag:
        SizMemBlock = len(RwReal) +  # height
        len(RwRGBA) +  # RGBA
        (len(DWORD) * 2) +  # renderstate source, dst
        (len(RwReal) * 2)  # rotate, scale

        .fwrite(pFileMem, SizMemBlock, 1, pFile)
        pFileMem += SizMemBlock

        # depth map size
        iSize = 0
        CopyMemory(iSize, pFileMem, len(RwInt32))
        .fwrite(iSize, len(RwInt32), 1, pFile)
        pFileMem += len(RwInt32)

        # depth map height variation, texture squence index
        .fwrite(pFileMem, (len(RwReal) * 2) + len(RwInt32), 1, pFile)
        pFileMem += (len(RwReal) * 2) + len(RwInt32)

        # depth map existence
        CopyMemory(bBooleanFlag, pFileMem, len(RwBool))
        .fwrite(bBooleanFlag, len(RwBool), 1, pFile)
        pFileMem += len(RwBool)

        if bBooleanFlag:
            # depth map alpha bits
            .fwrite(pFileMem, (len(BYTE) * iSize * iSize), 1, pFile)
            pFileMem += (len(BYTE) * iSize * iSize)

    return pFileMem

def SectorWaterSkipToFile(self, pFile) -> "RwInt32":
    BooleanFlag: "RwBool" = None
    .fread(BooleanFlag, len(RwBool), 1, pFile)

    if BooleanFlag:
        .fseek(pFile, len(RwReal) + len(RwRGBA) + (len(DWORD) * 2) + (len(RwReal) * 2), SEEK_CUR)

        Size: "RwInt32" = None
        .fread(Size, len(RwInt32), 1, pFile)
        .fseek(pFile, (len(RwReal) * 2) + len(RwInt32), SEEK_CUR)

        .fread(BooleanFlag, len(RwBool), 1, pFile)
        if BooleanFlag:
            .fseek(pFile, len(BYTE) * Size * Size, SEEK_CUR)

    return .ftell(pFile)

def SectorWaterSkipToFileMem(self, pFileMem) -> "BYTE":
    # water existence
    bBooleanFlag: "RwInt32" = None
    CopyMemory(bBooleanFlag, pFileMem, len(RwBool))
    pFileMem += len(RwBool)

    if bBooleanFlag:
        SizMemBlock = len(RwReal) +  # height
        len(RwRGBA) +  # RGBA
        (len(DWORD) * 2) +  # renderstate source, dst
        (len(RwReal) * 2)  # rotate, scale
        pFileMem += SizMemBlock

        # depth map size
        iSize = 0
        CopyMemory(iSize, pFileMem, len(RwInt32))
        pFileMem += len(RwInt32)

        # depth map height variation, texture squence index
        pFileMem += (len(RwReal) * 2) + len(RwInt32)

        # depth map existence
        CopyMemory(bBooleanFlag, pFileMem, len(RwBool))
        pFileMem += len(RwBool)

        if bBooleanFlag:
            # depth map alpha bits
            pFileMem += (len(BYTE) * iSize * iSize)

    return pFileMem

def SectorShadowLoadFromFile(self, pFile, pNtlWorldSector) -> "RwBool":
    bBooleanFlag: "RwBool" = None
    fread(bBooleanFlag, len(RwBool), 1, pFile)

    if bBooleanFlag:
        pNtlWorldShadow = pNtlWorldSector.m_pNtlWorldShadow

        fread(pNtlWorldShadow.m_rgbaShadow, len(RwRGBA), 1, pFile)
        fread(pNtlWorldShadow.m_CamViewWindowX, len(RwReal), 1, pFile)
        fread(pNtlWorldShadow.m_matLight, len(RwMatrix), 1, pFile)

        iSize: "RwInt32" = None
        fread(iSize, len(RwInt32), 1, pFile)

        pNtlWorldShadow.m_pTexShadow = CNtlPLResourceManager.GetInstance().CreateTexture("ShadowMap", iSize, iSize, 32, rwRASTERFORMAT8888)
        DBO_ASSERT(pNtlWorldShadow.m_pTexShadow, "Texture load failed.")

        RwTextureSetFilterMode(pNtlWorldShadow.m_pTexShadow, rwFILTERLINEAR)
        RwTextureSetAddressing(pNtlWorldShadow.m_pTexShadow, rwTEXTUREADDRESSCLAMP)

        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION_OLD):
            # 占쏙옙占싸울옙占쏙옙 8888 占쏙옙占싯곤옙 888 占쏙옙占싯울옙 占쏙옙占쏙옙 Load占쏙옙 占쌕몌옙占쏙옙.
            CNtlPLResourceManager.GetInstance().LoadTexture(pNtlWorldShadow.m_pTexShadow, pFile)
        elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
            # 占쏙옙占싸울옙占쏙옙 8888 占쏙옙占싯곤옙 888 占쏙옙占싯울옙 占쏙옙占쏙옙 Load占쏙옙 占쌕몌옙占쏙옙.
            CNtlPLResourceManager.GetInstance().LoadTextureShadowMap(pNtlWorldShadow.m_pTexShadow, pFile)

    return True

def SectorShadowSaveIntoFile(self, pFile, pNtlWorldSector) -> "RwBool":
    pNtlWorldShadow = pNtlWorldSector.m_pNtlWorldShadow

    if pNtlWorldShadow.m_pTexShadow:
        .fwrite(s_bTrueFlag, len(RwBool), 1, pFile)
        .fwrite(pNtlWorldShadow.m_rgbaShadow, len(RwRGBA), 1, pFile)
        .fwrite(pNtlWorldShadow.m_CamViewWindowX, len(RwReal), 1, pFile)
        .fwrite(pNtlWorldShadow.m_matLight, len(RwMatrix), 1, pFile)

        Size = RwRasterGetWidth(pNtlWorldShadow.m_pTexShadow.raster)
        .fwrite(Size, len(RwInt32), 1, pFile)

        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION_OLD):
            CNtlPLResourceManager.GetInstance().SaveTexture(pNtlWorldShadow.m_pTexShadow, pFile)
        elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION):
            CNtlPLResourceManager.GetInstance().SaveTextureShadowMap(pNtlWorldShadow.m_pTexShadow, pFile)
    else:
        .fwrite(s_bFalseFlag, len(RwBool), 1, pFile)

    return True

def SectorShadowSaveIntoFileFromFileMem(self, pFile, pFileMem) -> "BYTE":
    bBooleanFlag: "RwBool" = None
    # shadow existence
    CopyMemory(bBooleanFlag, pFileMem, len(RwBool))
    .fwrite(bBooleanFlag, len(RwBool), 1, pFile)
    pFileMem += len(RwBool)

    if bBooleanFlag:
        fwrite(pFileMem, len(RwRGBA), 1, pFile)
        pFileMem += len(RwRGBA)

        # camera view window x
        .fwrite(pFileMem, len(RwReal), 1, pFile)
        pFileMem += len(RwReal)

        .fwrite(pFileMem, len(RwMatrix), 1, pFile)
        pFileMem += len(RwMatrix)

        # render2texture size
        iSize = 0
        CopyMemory(iSize, pFileMem, len(RwInt32))
        .fwrite(iSize, len(RwInt32), 1, pFile)
        pFileMem += len(RwInt32)

        # argb bits
        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
            .fwrite(pFileMem, (len(DWORD) * iSize * iSize), 1, pFile)
            pFileMem += (len(DWORD) * iSize * iSize)
        elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
            .fwrite(pFileMem, (len(RwUInt8) * 3 * iSize * iSize), 1, pFile)
            pFileMem += (len(RwUInt8) * 3 * iSize * iSize)

    return pFileMem

def SectorShadowSkipToFile(self, pFile) -> "RwInt32":
    BooleanFlag: "RwBool" = None
    .fread(BooleanFlag, len(RwBool), 1, pFile)

    if BooleanFlag:
        .fseek(pFile, len(RwRGBA), SEEK_CUR)

        .fseek(pFile, len(RwReal) + len(RwMatrix), SEEK_CUR)

        Size: "RwInt32" = None
        .fread(Size, len(RwInt32), 1, pFile)
        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
            .fseek(pFile, len(RwUInt8) * 3 * Size * Size, SEEK_CUR)

    return .ftell(pFile)

def SectorShadowSkipToFileMem(self, pFileMem) -> "BYTE":
    bBooleanFlag: "RwBool" = None
    # shadow existence
    CopyMemory(bBooleanFlag, pFileMem, len(RwBool))
    pFileMem += len(RwBool)

    if bBooleanFlag:
        pFileMem += len(RwRGBA)

        # camera view window x
        pFileMem += len(RwReal)

        pFileMem += len(RwMatrix)

        # render2texture size
        iSize = 0
        CopyMemory(iSize, pFileMem, len(RwInt32))
        pFileMem += len(RwInt32)

        # argb bits
        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
            pFileMem += (len(DWORD) * iSize * iSize)
        elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
            pFileMem += (len(RwUInt8) * 3 * iSize * iSize)

    return pFileMem

# RwBool CNtlWorldSectorInfo::SectorShadowLoadFromFile(FILE* pFile, CNtlWorldSector* pNtlWorldSector)
# {
# 	RwBool bBooleanFlag;
# 	fread(&bBooleanFlag, sizeof(RwBool), 1, pFile);
#
# 	if(bBooleanFlag)
# 	{
# 		CNtlWorldShadow* pNtlWorldShadow = pNtlWorldSector->m_pNtlWorldShadow;
#
# 		fread(&pNtlWorldShadow->m_rgbaShadow, sizeof(RwRGBA), 1, pFile);
# 		fread(&pNtlWorldShadow->m_CamViewWindowX, sizeof(RwReal), 1, pFile);
# 		fread(&pNtlWorldShadow->m_matLight, sizeof(RwMatrix), 1, pFile);
#
# 		RwInt32 iSize;
# 		fread(&iSize, sizeof(RwInt32), 1, pFile);
#
# 		pNtlWorldShadow->m_pTexShadow = CNtlPLResourceManager::GetInstance()->CreateTexture("ShadowMap", iSize, iSize, 32, rwRASTERFORMAT8888);
# 		DBO_ASSERT(pNtlWorldShadow->m_pTexShadow, "Texture load failed.");
#
# 		RwTextureSetFilterMode(pNtlWorldShadow->m_pTexShadow, rwFILTERLINEAR);
# 		RwTextureSetAddressing(pNtlWorldShadow->m_pTexShadow, rwTEXTUREADDRESSCLAMP);
#
# 		if (dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM()->WorldLoadVer, dNTL_WORLD_VERSION_OLD))
# 		{
# 			CNtlPLResourceManager::GetInstance()->LoadTexture(pNtlWorldShadow->m_pTexShadow, pFile);
# 		}
# 		else if (dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM()->WorldLoadVer, dNTL_WORLD_VERSION))
# 		{
# 			CNtlPLResourceManager::GetInstance()->LoadAlphaBitsShadowMap(pNtlWorldShadow->m_pTexShadow, pFile, &pNtlWorldShadow->m_rgbaShadow);
# 		}
# 	}
#
# 	return TRUE;
# }
#
# RwBool CNtlWorldSectorInfo::SectorShadowSaveIntoFile(FILE* pFile, CNtlWorldSector* pNtlWorldSector)
# {
# 	CNtlWorldShadow* pNtlWorldShadow = pNtlWorldSector->m_pNtlWorldShadow;
#
# 	if(pNtlWorldShadow->m_pTexShadow)
# 	{
# 		::fwrite(&s_bTrueFlag, sizeof(RwBool), 1, pFile);
# 		::fwrite(&pNtlWorldShadow->m_rgbaShadow, sizeof(RwRGBA), 1, pFile);
# 		::fwrite(&pNtlWorldShadow->m_CamViewWindowX, sizeof(RwReal), 1, pFile);
# 		::fwrite(&pNtlWorldShadow->m_matLight, sizeof(RwMatrix), 1, pFile);
#
# 		RwInt32 Size = RwRasterGetWidth(pNtlWorldShadow->m_pTexShadow->raster);
# 		::fwrite(&Size, sizeof(RwInt32), 1, pFile);
#
# 		if (dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM()->WorldSaveVer, dNTL_WORLD_VERSION_OLD))
# 		{
# 			CNtlPLResourceManager::GetInstance()->SaveTexture(pNtlWorldShadow->m_pTexShadow, pFile);
# 		}
# 		else if (dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM()->WorldSaveVer, dNTL_WORLD_VERSION))
# 		{
# 			CNtlPLResourceManager::GetInstance()->SaveAlphaBitsShadowMap(pNtlWorldShadow->m_pTexShadow, pFile);
# 		}
# 	}
# 	else
# 	{
# 		::fwrite(&s_bFalseFlag, sizeof(RwBool), 1, pFile);
# 	}
#
# 	return TRUE;
# }
#
# BYTE* CNtlWorldSectorInfo::SectorShadowSaveIntoFileFromFileMem(FILE* pFile, BYTE* pFileMem)
# {
# 	RwBool bBooleanFlag;
# 	// shadow existence
# 	CopyMemory(&bBooleanFlag, pFileMem, sizeof(RwBool));
# 	::fwrite(&bBooleanFlag, sizeof(RwBool), 1, pFile);
# 	pFileMem += sizeof(RwBool);
#
# 	if (bBooleanFlag)
# 	{
# 		fwrite(pFileMem, sizeof(RwRGBA), 1, pFile);
# 		pFileMem += sizeof(RwRGBA);
#
# 		// camera view window x
# 		::fwrite(pFileMem, sizeof(RwReal), 1, pFile);
# 		pFileMem += sizeof(RwReal);
#
# 		::fwrite(pFileMem, sizeof(RwMatrix), 1, pFile);
# 		pFileMem += sizeof(RwMatrix);
#
# 		// render2texture size
# 		RwInt32 iSize = 0;
# 		CopyMemory(&iSize, pFileMem, sizeof(RwInt32));
# 		::fwrite(&iSize, sizeof(RwInt32), 1, pFile);
# 		pFileMem += sizeof(RwInt32);
#
# 		// argb bits
# 		if (dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM()->WorldVer, dNTL_WORLD_VERSION_OLD))
# 		{
# 			::fwrite(pFileMem, (sizeof(DWORD) * iSize * iSize), 1, pFile);
# 			pFileMem += (sizeof(DWORD) * iSize * iSize);
# 		}
# 		else if (dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM()->WorldVer, dNTL_WORLD_VERSION))
# 		{
# 			::fwrite(pFileMem, (sizeof(RwUInt8) * iSize * iSize), 1, pFile);
# 			pFileMem += (sizeof(RwUInt8) * iSize * iSize);
# 		}
# 	}
#
# 	return pFileMem;
# }
#
# RwInt32 CNtlWorldSectorInfo::SectorShadowSkipToFile(FILE* pFile)
# {
# 	RwBool BooleanFlag;
# 	::fread(&BooleanFlag, sizeof(RwBool), 1, pFile);
# 	if(BooleanFlag)
# 	{
# 		::fseek(pFile, sizeof(RwRGBA), SEEK_CUR);
#
# 		::fseek(pFile, sizeof(RwReal) + sizeof(RwMatrix), SEEK_CUR);
#
# 		RwInt32 Size;
# 		::fread(&Size, sizeof(RwInt32), 1, pFile);
#
# 		if (dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM()->WorldLoadVer, dNTL_WORLD_VERSION_OLD))
# 		{
# 			::fseek(pFile, sizeof(DWORD) * Size * Size, SEEK_CUR);
# 		}
# 		else if (dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM()->WorldLoadVer, dNTL_WORLD_VERSION))
# 		{
# 			::fseek(pFile, sizeof(RwUInt8) * Size * Size, SEEK_CUR);
# 		}
# 	}
#
# 	return ::ftell(pFile);
# }
#
# BYTE* CNtlWorldSectorInfo::SectorShadowSkipToFileMem(BYTE* pFileMem)
# {
# 	RwBool bBooleanFlag;
# 	// shadow existence
# 	CopyMemory(&bBooleanFlag, pFileMem, sizeof(RwBool));
# 	pFileMem += sizeof(RwBool);
#
# 	if (bBooleanFlag)
# 	{
# 		pFileMem += sizeof(RwRGBA);
#
# 		// camera view window x
# 		pFileMem += sizeof(RwReal);
#
# 		pFileMem += sizeof(RwMatrix);
#
# 		// render2texture size
# 		RwInt32 iSize = 0;
# 		CopyMemory(&iSize, pFileMem, sizeof(RwInt32));
# 		pFileMem += sizeof(RwInt32);
#
# 		// argb bits
# 		if (dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM()->WorldVer, dNTL_WORLD_VERSION_OLD))
# 		{
# 			pFileMem += (sizeof(DWORD) * iSize * iSize);
# 		}
# 		else if (dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM()->WorldVer, dNTL_WORLD_VERSION))
# 		{
# 			pFileMem += (sizeof(RwUInt8) * iSize * iSize);
# 		}
# 	}
#
# 	return pFileMem;
# }

def SectorEffectLoadFromFile(self, pFile, pNtlWorldSector) -> "RwBool":
    iNum = 0

    fread(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlInstanceEffect = EffectLoadFromFile(pFile)
        if pNtlInstanceEffect:
            pNtlWorldSector.m_vecNtlPLEntityEffect.push_back(pNtlInstanceEffect)

    # #ifdef dNTL_WORLD_TOOL_MODE
    CNtlInstanceEffect.LoadSwapFile(pNtlWorldSector.DatumPoint.x, pNtlWorldSector.DatumPoint.y, pNtlWorldSector.DatumPoint.z)
    # #endif

    return True

def SectorEffectSaveIntoFile(self, pFile, pNtlWorldSector) -> "RwBool":
    iNum = 0

    iNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityEffect.size())
    fwrite(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlInstanceEffect = CNtlInstanceEffect(pNtlWorldSector.m_vecNtlPLEntityEffect.at(i))

        EffectSaveIntoFile(pFile, pNtlInstanceEffect)

    return True

def SectorEffectSaveIntoFileFromFileMem(self, pFile, pFileMem, iIdxSrcField=-1 */, iIdxDstField=-1 */, pWorldFieldMgr=None */) -> "BYTE":
    iNum = 0

    vOffset: "RwV3d" = None
    if pWorldFieldMgr:
        vOffset = pWorldFieldMgr.GetFieldRelativeCoord(iIdxSrcField, iIdxDstField)
    else:
        vOffset.z = vOffset.x = 0.0
    vOffset.y = 0.0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    .fwrite(iNum, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = EffectSaveIntoFileFromFileMem(pFile, pFileMem, vOffset)

    return pFileMem

def SectorEffectSkipToFile(self, pFile) -> "RwInt32":
    iNum = 0

    fread(iNum, len(RwInt32), 1, pFile)

    for i in range(0, iNum):
        EffectSkipToFile(pFile)

    return .ftell(pFile)

def SectorEffectSkipToFileMem(self, pFileMem) -> "BYTE":
    iNum = 0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = EffectSkipToFileMem(pFileMem)

    return pFileMem

def EffectLoadFromFile(self, pFile) -> "CNtlInstanceEffect":
    acName = [None] * 128  # was RwChar[128]
    avSRT = [None] * 3  # was RwV3d[3]

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        uiLength = 0

        fread(uiLength, len(RwUInt32), 1, pFile)
        fread(acName, len(RwChar) * uiLength, 1, pFile)
        acName[uiLength] = '\0'

    fread(avSRT[0], len(RwV3d), 1, pFile)
    fread(avSRT[1], len(RwV3d), 1, pFile)
    fread(avSRT[2], len(RwV3d), 1, pFile)

    sCreateParam: "SPLEntityCreateParam" = None
    sCreateParam.pPos = avSRT[2]
    #	DBO_WARNING_MESSAGE("acName: " << acName);
    pNtlInstanceEffect = CNtlInstanceEffect(GetSceneManager().CreateEntity(PLENTITY_EFFECT, acName, sCreateParam))
    DBO_ASSERT(pNtlInstanceEffect, "Entity create failed.")

    # #ifdef dNTL_WORLD_TOOL_MODE
    pNtlInstanceEffect.SetVisible(CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_EFFECTS))

    if dGET_CUR_PALETTE() == ePM_EFFECT:
        pNtlInstanceEffect.SetVisibleBoundingVolume(True)
    else:
        pNtlInstanceEffect.SetVisibleBoundingVolume(False)
    # #endif

    pNtlInstanceEffect.SetScale(avSRT[0].x)
    pNtlInstanceEffect.SetRotate(avSRT[1].x, avSRT[1].y, avSRT[1].z)
    pNtlInstanceEffect.SetPosition(avSRT[2])

    pNtlInstanceEffect.LoadFromFile(pFile)

    return pNtlInstanceEffect

def EffectSaveIntoFile(self, pFile, pNtlInstanceEffect) -> "RwBool":
    acName = [None] * 128  # was RwChar[128]
    .strcpy_s(acName, RwChar(pNtlInstanceEffect.GetName()))

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION_OLD):
        fwrite(acName, len(RwChar) * 128, 1, pFile)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION):
        uiLength = strlen(acName)

        fwrite(uiLength, len(RwUInt32), 1, pFile)
        fwrite(acName, len(RwChar) * uiLength, 1, pFile)

    avSRT = [None] * 3  # was RwV3d[3]
    avSRT[0].x = avSRT[0].y = avSRT[0].z = pNtlInstanceEffect.GetScale()
    avSRT[1] = *pNtlInstanceEffect.GetRotate()
    avSRT[2] = pNtlInstanceEffect.GetPosition()
    fwrite(avSRT[0], len(RwV3d), 1, pFile)
    fwrite(avSRT[1], len(RwV3d), 1, pFile)
    fwrite(avSRT[2], len(RwV3d), 1, pFile)

    return pNtlInstanceEffect.SaveIntoFile(pFile)

def EffectSaveIntoFileFromFileMem(self, pFile, pFileMem, pvOffset=None */) -> "BYTE":
    # Obj. Name
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        fwrite(pFileMem, (len(RwChar) * 128), 1, pFile)
        pFileMem += (len(RwChar) * 128)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0

        CopyMemory(uiLength, pFileMem, len(RwUInt32))
        fwrite(uiLength, len(RwUInt32), 1, pFile)
        pFileMem += len(RwUInt32)

        fwrite(pFileMem, (len(RwChar) * uiLength), 1, pFile)
        pFileMem += len(RwChar) * uiLength

    SizMemBlock = len(RwV3d) + len(RwV3d)  # Scaling, Rotation

    fwrite(pFileMem, SizMemBlock, 1, pFile)
    pFileMem += SizMemBlock

    vPos: "RwV3d" = None
    CopyMemory(vPos, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    if pvOffset:
        vPos.x += pvOffset.x
        vPos.y += pvOffset.y
        vPos.z += pvOffset.z
    .fwrite(vPos, len(RwV3d), 1, pFile)

    return CNtlInstanceEffect.SaveIntoFileFromFileMem(pFile, pFileMem)


def EffectSkipToFile(self, pFile) -> "RwInt32":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        uiLength = 0

        .fread(uiLength, len(RwUInt32), 1, pFile)

        .fseek(pFile, (len(RwChar) * uiLength), SEEK_CUR)

    SkipRange = (len(RwV3d) * 3)  # Scaling, Rotation, Translation

    .fseek(pFile, SkipRange, SEEK_CUR)

    return CNtlInstanceEffect.SkipToFile(pFile)

def EffectSkipToFileMem(self, pFileMem) -> "BYTE":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        # Obj. Name
        pFileMem += (len(RwChar) * 128)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0

        CopyMemory(uiLength, pFileMem, len(RwUInt32))
        pFileMem += len(RwUInt32)

        # Obj. Name
        pFileMem += len(RwChar) * uiLength

    SizMemBlock = len(RwV3d) +  # Scaling
    len(RwV3d) +  # Rotation
    len(RwV3d)  # Translation

    pFileMem += SizMemBlock

    return CNtlInstanceEffect.SkipToFileMem(pFileMem)

def SectorSoundEffectLoadFromFile(self, pFile, pNtlWorldSector) -> "RwBool":
    iNum = 0

    fread(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLSound = SoundEffectLoadFromFile(pFile)
        if pNtlPLSound:
            pNtlWorldSector.m_vecNtlPLEntitySound.push_back(pNtlPLSound)

    fread(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLSoundBGM = SoundEffectBGMLoadFromFile(pFile)
        if pNtlPLSoundBGM:
            pNtlWorldSector.m_vecNtlPLEntitySoundBGM.push_back(pNtlPLSoundBGM)

    return True

def SectorSoundEffectSaveIntoFile(self, pFile, pNtlWorldSector) -> "RwBool":
    iNum = 0

    iNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntitySound.size())
    fwrite(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLSound = CNtlPLSound(pNtlWorldSector.m_vecNtlPLEntitySound.at(i))

        SoundEffectSaveIntoFile(pFile, pNtlPLSound)

    iNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntitySoundBGM.size())
    fwrite(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLSoundBGM = CNtlPLSoundBGM(pNtlWorldSector.m_vecNtlPLEntitySoundBGM.at(i))

        SoundEffectBGMSaveIntoFile(pFile, pNtlPLSoundBGM)

    return True

def SectorSoundEffectSaveIntoFileFromFileMem(self, pFile, pFileMem, iIdxSrcField=-1 */, iIdxDstField=-1 */, pWorldFieldMgr=None */) -> "BYTE":
    iNum = 0

    vOffset: "RwV3d" = None
    if pWorldFieldMgr:
        vOffset = pWorldFieldMgr.GetFieldRelativeCoord(iIdxSrcField, iIdxDstField)
    else:
        vOffset.z = vOffset.x = 0.0
    vOffset.y = 0.0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    .fwrite(iNum, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = SoundEffectSaveIntoFileFromFileMem(pFile, pFileMem, vOffset)

    CopyMemory(iNum, pFileMem, len(RwInt32))
    .fwrite(iNum, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = SoundEffectBGMSaveIntoFileFromFileMem(pFile, pFileMem, vOffset)

    return pFileMem

def SectorSoundEffectSkipToFile(self, pFile) -> "RwInt32":
    iNum = 0

    .fread(iNum, len(RwInt32), 1, pFile)

    for i in range(0, iNum):
        SoundEffectSkipToFile(pFile)

    .fread(iNum, len(RwInt32), 1, pFile)

    for i in range(0, iNum):
        SoundEffectBGMSkipToFile(pFile)

    return .ftell(pFile)

def SectorSoundEffectSkipToFileMem(self, pFileMem) -> "BYTE":
    iNum = 0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = SoundEffectSkipToFileMem(pFileMem)

    CopyMemory(iNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = SoundEffectBGMSkipToFileMem(pFileMem)

    return pFileMem

def SoundEffectLoadFromFile(self, pFile) -> "CNtlPLSound":
    vPos: "RwV3d" = None
    fVolume: "RwReal" = None
    fRadiusMin: "RwReal" = None
    fRadiusMax: "RwReal" = None
    acName = [0,]

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        uiLength = 0
        fread(uiLength, len(RwUInt32), 1, pFile)
        fread(acName, len(RwChar) * uiLength, 1, pFile)
        acName[uiLength] = '\0'

    fread(fVolume, len(RwReal), 1, pFile)
    fread(fRadiusMin, len(RwReal), 1, pFile)
    fread(fRadiusMax, len(RwReal), 1, pFile)
    fread(vPos, len(RwV3d), 1, pFile)

    sCreateParam: "SPLEntityCreateParam" = None
    sCreateParam.pPos = vPos

    pNtlPLSound = CNtlPLSound(GetSceneManager().CreateEntity(PLENTITY_SOUND, "NULL", sCreateParam))
    DBO_ASSERT(pNtlPLSound, "Entity create failed.")

    pNtlPLSound.GetVolume() = fVolume
    pNtlPLSound.GetRadius(True) = fRadiusMin
    pNtlPLSound.GetRadius(False) = fRadiusMax
    pNtlPLSound.PlaySound(acName)

    return pNtlPLSound

def SoundEffectSaveIntoFile(self, pFile, pNtlPLSound) -> "RwBool":
    acName = [0,]
    strcpy_s(acName, 32, pNtlPLSound.GetName())

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION_OLD):
        fwrite(acName, len(RwChar) * 32, 1, pFile)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION):
        uiLength = strlen(acName)
        fwrite(uiLength, len(RwUInt32), 1, pFile)
        fwrite(acName, len(RwChar) * uiLength, 1, pFile)

    fVolume = pNtlPLSound.GetVolume()
    fwrite(fVolume, len(RwReal), 1, pFile)

    fRadiusMin = pNtlPLSound.GetRadius(True)
    fwrite(fRadiusMin, len(RwReal), 1, pFile)

    fRadiusMax = pNtlPLSound.GetRadius(False)
    fwrite(fRadiusMax, len(RwReal), 1, pFile)

    vPos = pNtlPLSound.GetPosition()
    fwrite(vPos, len(RwV3d), 1, pFile)

    return True

def SoundEffectSaveIntoFileFromFileMem(self, pFile, pFileMem, pvOffset=None */) -> "BYTE":
    # Obj. Name
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        fwrite(pFileMem, (len(RwChar) * 32), 1, pFile)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0

        CopyMemory(uiLength, pFileMem, len(RwUInt32))
        fwrite(uiLength, len(RwUInt32), 1, pFile)
        pFileMem += len(RwUInt32)

        fwrite(pFileMem, (len(RwChar) * uiLength), 1, pFile)
        pFileMem += (len(RwChar) * uiLength)

    SizMemBlock = len(RwReal) +  # Vol
    len(RwReal) +  # RadiusMin
    len(RwReal)  # RadiusMax

    fwrite(pFileMem, SizMemBlock, 1, pFile)
    pFileMem += SizMemBlock

    vPos: "RwV3d" = None
    CopyMemory(vPos, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    if pvOffset:
        vPos.x += pvOffset.x
        vPos.y += pvOffset.y
        vPos.z += pvOffset.z
    .fwrite(vPos, len(RwV3d), 1, pFile)

    return pFileMem

def SoundEffectSkipToFile(self, pFile) -> "RwInt32":
    # Obj. Name
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION_OLD):
        fseek(pFile, (len(RwChar) * 32), SEEK_CUR)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        uiLength = 0

        fread(uiLength, len(RwUInt32), 1, pFile)
        fseek(pFile, (len(RwChar) * uiLength), SEEK_CUR)

    SkipRange = (len(RwReal) * 3) +  # Vol, Radius Min, Max
    (len(RwV3d))  # Translation

    .fseek(pFile, SkipRange, SEEK_CUR)

    return .ftell(pFile)

def SoundEffectSkipToFileMem(self, pFileMem) -> "BYTE":
    # Obj. Name
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        pFileMem += (len(RwChar) * 32)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0

        CopyMemory(uiLength, pFileMem, len(RwUInt32))
        pFileMem += len(RwUInt32)

        pFileMem += (len(RwChar) * uiLength)

    SizMemBlock = len(RwReal) +  # Vol
    len(RwReal) +  # RadiusMin
    len(RwReal) +  # RadiusMax
    len(RwV3d)  # Translation

    pFileMem += SizMemBlock

    return pFileMem

def SoundEffectBGMLoadFromFile(self, pFile) -> "CNtlPLSoundBGM":
    vPos: "RwV3d" = None
    fRadius: "RwReal" = None
    acName = [0,]

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        uiLength = 0
        fread(uiLength, len(RwUInt32), 1, pFile)
        fread(acName, len(RwChar) * uiLength, 1, pFile)
        acName[uiLength] = '\0'

    fread(fRadius, len(RwReal), 1, pFile)
    fread(vPos, len(RwV3d), 1, pFile)

    sCreateParam: "SPLEntityCreateParam" = None
    sCreateParam.pPos = vPos

    pNtlPLSoundBGM = CNtlPLSoundBGM(GetSceneManager().CreateEntity(PLENTITY_SOUND_BGM, "NULL", sCreateParam))
    DBO_ASSERT(pNtlPLSoundBGM, "Entity create failed.")

    pNtlPLSoundBGM.GetRadius() = fRadius
    pNtlPLSoundBGM.PlaySound(acName)

    return pNtlPLSoundBGM

def SoundEffectBGMSaveIntoFile(self, pFile, pNtlPLSoundBGM) -> "RwBool":
    acName = [0,]
    strcpy_s(acName, 32, pNtlPLSoundBGM.GetName())

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION_OLD):
        fwrite(acName, len(RwChar) * 32, 1, pFile)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION):
        uiLength = strlen(acName)
        fwrite(uiLength, len(RwUInt32), 1, pFile)
        fwrite(acName, len(RwChar) * uiLength, 1, pFile)

    fRadius = pNtlPLSoundBGM.GetRadius()
    fwrite(fRadius, len(RwReal), 1, pFile)

    vPos = pNtlPLSoundBGM.GetPosition()
    fwrite(vPos, len(RwV3d), 1, pFile)

    return True

def SoundEffectBGMSaveIntoFileFromFileMem(self, pFile, pFileMem, pvOffset=None */) -> "BYTE":
    # Obj. Name
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        fwrite(pFileMem, (len(RwChar) * 32), 1, pFile)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0

        CopyMemory(uiLength, pFileMem, len(RwUInt32))
        fwrite(uiLength, len(RwUInt32), 1, pFile)
        pFileMem += len(RwUInt32)

        fwrite(pFileMem, (len(RwChar) * uiLength), 1, pFile)
        pFileMem += (len(RwChar) * uiLength)

    # Radius
    fwrite(pFileMem, len(RwReal), 1, pFile)
    pFileMem += len(RwReal)

    vPos: "RwV3d" = None
    CopyMemory(vPos, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    if pvOffset:
        vPos.x += pvOffset.x
        vPos.y += pvOffset.y
        vPos.z += pvOffset.z
    .fwrite(vPos, len(RwV3d), 1, pFile)

    return pFileMem

def SoundEffectBGMSkipToFile(self, pFile) -> "RwInt32":
    # Obj. Name
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION_OLD):
        fseek(pFile, (len(RwChar) * 32), SEEK_CUR)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        uiLength = 0

        fread(uiLength, len(RwUInt32), 1, pFile)
        fseek(pFile, (len(RwChar) * uiLength), SEEK_CUR)

    SkipRange = (len(RwReal)) +  # Radius
    (len(RwV3d))  # Translation

    .fseek(pFile, SkipRange, SEEK_CUR)

    return .ftell(pFile)

def SoundEffectBGMSkipToFileMem(self, pFileMem) -> "BYTE":
    # Obj. Name
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        pFileMem += (len(RwChar) * 32)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0

        CopyMemory(uiLength, pFileMem, len(RwUInt32))
        pFileMem += len(RwUInt32)

        pFileMem += (len(RwChar) * uiLength)

    SizMemBlock = len(RwReal) +  # Radius
    len(RwV3d)  # Translation

    pFileMem += SizMemBlock

    return pFileMem

def SectorCullLoadFromFile(self, pFile, pNtlWorldSector) -> "RwBool":
    fread(pNtlWorldSector.m_IsCulled, len(RwBool), 1, pFile)

    return True

def SectorCullSaveIntoFile(self, pFile, pNtlWorldSector) -> "RwBool":
    fwrite(pNtlWorldSector.m_IsCulled, len(RwBool), 1, pFile)

    return True

def SectorCullSaveIntoFileFromFileMem(self, pFile, pFileMem) -> "BYTE":
    fwrite(pFileMem, len(RwBool), 1, pFile)
    pFileMem += len(RwBool)

    return pFileMem

def SectorCullSkipToFile(self, pFile) -> "RwInt32":
    .fseek(pFile, len(RwBool), SEEK_CUR)

    return .ftell(pFile)

def SectorCullSkipToFileMem(self, pFileMem) -> "BYTE":
    pFileMem += len(RwBool)

    return pFileMem

def SectorTileTransparencyLoadFromFile(self, pFile, pNtlWorldSector) -> "RwBool":
    fread(pNtlWorldSector.m_IsTileTransparency, len(RwBool), 1, pFile)

    return True

def SectorTileTransparencySaveIntoFile(self, pFile, pNtlWorldSector) -> "RwBool":
    fwrite(pNtlWorldSector.m_IsTileTransparency, len(RwBool), 1, pFile)

    return True

def SectorTileTransparencySaveIntoFileFromFileMem(self, pFile, pFileMem) -> "BYTE":
    fwrite(pFileMem, len(RwBool), 1, pFile)
    pFileMem += len(RwBool)

    return pFileMem

def SectorTileTransparencySkipToFile(self, pFile) -> "RwInt32":
    .fseek(pFile, len(RwBool), SEEK_CUR)

    return .ftell(pFile)

def SectorTileTransparencySkipToFileMem(self, pFileMem) -> "BYTE":
    pFileMem += len(RwBool)

    return pFileMem

def SectorShoreLineLoadFromFile(self, pFile, pNtlWorldSector) -> "RwBool":
    bIsThereShoreLine = False

    fread(bIsThereShoreLine, len(RwBool), 1, pFile)
    if bIsThereShoreLine:
        vPos: "RwV3d" = None
        vPos.x = pNtlWorldSector.DatumPoint.x
        vPos.y = pNtlWorldSector.DatumPoint.y
        vPos.z = pNtlWorldSector.DatumPoint.z

        pNtlWorldSector.m_pNtlPLEntityShoreLine = ShoreLineLoadFromFile(pFile, vPos)

    return True

def SectorShoreLineSaveIntoFile(self, pFile, pNtlWorldSector) -> "RwBool":
    pNtlPLShoreLine = CNtlPLShoreLine(pNtlWorldSector.m_pNtlPLEntityShoreLine)

    if pNtlPLShoreLine and pNtlPLShoreLine.IsValidShoreline():
        fwrite(s_bTrueFlag, len(RwBool), 1, pFile)

        ShoreLineSaveIntoFile(pFile, pNtlPLShoreLine)
    else:
        fwrite(s_bFalseFlag, len(RwBool), 1, pFile)

    return True

def SectorShoreLineSaveIntoFileFromFileMem(self, pFile, pFileMem, iIdxSrcField=-1 */, iIdxDstField=-1 */, pWorldFieldMgr=None */) -> "BYTE":
    bIsThereShoreLine: "RwBool" = None

    vOffset: "RwV3d" = None
    if pWorldFieldMgr:
        vOffset = pWorldFieldMgr.GetFieldRelativeCoord(iIdxSrcField, iIdxDstField)
    else:
        vOffset.z = vOffset.x = 0.0
    vOffset.y = 0.0

    CopyMemory(bIsThereShoreLine, pFileMem, len(RwBool))
    .fwrite(bIsThereShoreLine, len(RwBool), 1, pFile)
    pFileMem += len(RwBool)
    if bIsThereShoreLine:
        pFileMem = ShoreLineSaveIntoFileFromFileMem(pFile, pFileMem, vOffset)

    return pFileMem

def SectorShoreLineSkipToFile(self, pFile) -> "RwInt32":
    bIsThereShoreLine = False

    fread(bIsThereShoreLine, len(RwBool), 1, pFile)
    if bIsThereShoreLine:
        return ShoreLineSkipToFile(pFile)
    return .ftell(pFile)

def SectorShoreLineSkipToFileMem(self, pFileMem) -> "BYTE":
    bIsThereShoreLine: "RwBool" = None

    CopyMemory(bIsThereShoreLine, pFileMem, len(RwBool))
    pFileMem += len(RwBool)
    if bIsThereShoreLine:
        pFileMem = ShoreLineSkipToFileMem(pFileMem)

    return pFileMem

def ShoreLineLoadFromFile(self, pFile, pvPos) -> "CNtlPLShoreLine":
    sCreateParam: "SPLEntityCreateParam" = None
    sCreateParam.pPos = pvPos

    pNtlPLShoreLine = CNtlPLShoreLine(GetSceneManager().CreateEntity(PLENTITY_SHORELINE, NTL_PLEN_SHORELINE, sCreateParam))
    DBO_ASSERT(pNtlPLShoreLine, "Entity create failed.")

    pNtlPLShoreLine.LoadFromFile(pFile)

    return pNtlPLShoreLine

def ShoreLineSaveIntoFile(self, pFile, pNtlPLShoreLine) -> "RwBool":
    return pNtlPLShoreLine.SaveIntoFile(pFile)

def ShoreLineSaveIntoFileFromFileMem(self, pFile, pFileMem, pvOffset=None */) -> "BYTE":
    return CNtlPLShoreLine.SaveIntoFileFromFileMem(pFile, pFileMem, pvOffset)

def ShoreLineSkipToFile(self, pFile) -> "RwBool":
    return CNtlPLShoreLine.SkipToFile(pFile)

def ShoreLineSkipToFileMem(self, pFileMem) -> "BYTE":
    return CNtlPLShoreLine.SkipToFileMem(pFileMem)

def SectorDecalLoadFromFile(self, pFile, pNtlWorldSector) -> "RwBool":
    iNum = 0

    fread(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLWorldDecal = DecalLoadFromFile(pFile)
        if pNtlPLWorldDecal:
            pNtlWorldSector.m_vecNtlPLEntityDecal.push_back(pNtlPLWorldDecal)

    return True

def SectorDecalSaveIntoFile(self, pFile, pNtlWorldSector) -> "RwBool":
    iNum = 0

    iNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityDecal.size())
    fwrite(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLWorldDecal = CNtlPLWorldDecal(pNtlWorldSector.m_vecNtlPLEntityDecal.at(i))

        DecalSaveIntoFile(pFile, pNtlPLWorldDecal)

    return True

def SectorDecalSaveIntoFileFromFileMem(self, pFile, pFileMem, iIdxSrcField=-1 */, iIdxDstField=-1 */, pWorldFieldMgr=None */) -> "BYTE":
    iNum = 0

    vOffset: "RwV3d" = None
    if pWorldFieldMgr:
        vOffset = pWorldFieldMgr.GetFieldRelativeCoord(iIdxSrcField, iIdxDstField)
    else:
        vOffset.z = vOffset.x = 0.0
    vOffset.y = 0.0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    .fwrite(iNum, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = DecalSaveIntoFileFromFileMem(pFile, pFileMem, vOffset)
    return pFileMem

def SectorDecalSkipToFile(self, pFile) -> "RwInt32":
    iNum = 0

    fread(iNum, len(RwInt32), 1, pFile)

    for i in range(0, iNum):
        DecalSkipToFile(pFile)

    return .ftell(pFile)

def SectorDecalSkipToFileMem(self, pFileMem) -> "BYTE":
    iNum = 0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = DecalSkipToFileMem(pFileMem)
    return pFileMem

def DecalLoadFromFile(self, pFile) -> "CNtlPLWorldDecal":
    sDecalPropParam: "sDECAL_PROP_PARAM" = None

    CNtlPLWorldDecal.Load(sDecalPropParam, pFile)

    sCreateParam: "SPLDecalCreateParam" = None
    sCreateParam.pTexName = sDecalPropParam._TexName
    sCreateParam.pTexPath = ".\\Texture\\NtlWe\\Decal\\"
    sCreateParam.nTexNameLen = sDecalPropParam._TexNameLen

    fWidth = sDecalPropParam._SizeX
    fHeight = sDecalPropParam._SizeZ
    if fWidth > fHeight:
        sCreateParam.fIntersectionRadius = fWidth
    else:
        sCreateParam.fIntersectionRadius = fHeight

    sCreateParam.vSize.x = sDecalPropParam._SizeX
    sCreateParam.vSize.z = sDecalPropParam._SizeZ
    sCreateParam.fScale = sDecalPropParam._TexScale
    sCreateParam.fVisibleSquaredDist= sDecalPropParam._VisibilityDist

    CurTexName = sDecalPropParam._TexName
    string W_Prefix("w_")
    string C_Prefix("c_")

    if -1 == CurTexName.find_first_of(W_Prefix) and -1 == CurTexName.find_first_of(C_Prefix):
        DBO_TRACE(False, "Decal textures should've got prefix; w_, c_")
    else:
        IdxWPrefix = CurTexName.find_first_of(W_Prefix)
        IdxCPrefix = CurTexName.find_first_of(C_Prefix)

        if not IdxWPrefix:
            sCreateParam.rwWrapType = rwTEXTUREADDRESSWRAP
        elif not IdxCPrefix:
            sCreateParam.rwWrapType = rwTEXTUREADDRESSCLAMP
        else:
            DBO_TRACE(False, "Decal textures should've got prefix; w_, c_")

    if sDecalPropParam._DecalMode == 0:
        sCreateParam.nFlagEffect = E_FLAG_DECAL_RENDER_WORLD
    elif sDecalPropParam._DecalMode == 1:
        sCreateParam.nFlagEffect = E_FLAG_DECAL_RENDER_OBJECT
    elif sDecalPropParam._DecalMode == 2:
        sCreateParam.nFlagEffect = E_FLAG_DECAL_RENDER_WORLD | E_FLAG_DECAL_RENDER_OBJECT
    elif sDecalPropParam._DecalMode == 3:
        sCreateParam.nFlagEffect = E_FLAG_DECAL_RENDER_OBJECT | E_FLAG_DECAL_WATER

    sCreateParam.eDecalType = DECAL_TERRAIN

    pNtlPLWorldDecal = CNtlPLWorldDecal(GetSceneManager().CreateEntity(PLENTITY_DECAL, "NULL", sCreateParam))
    DBO_ASSERT(pNtlPLWorldDecal, "Entity create failed.")

    pNtlPLWorldDecal.SetRotate(sDecalPropParam._TexAngle)
    pNtlPLWorldDecal.SetColor(sDecalPropParam._RGBA.red, sDecalPropParam._RGBA.green, sDecalPropParam._RGBA.blue)
    pNtlPLWorldDecal.SetAlpha(sDecalPropParam._RGBA.alpha)
    pNtlPLWorldDecal.SetAlphaBlend(True, rwBLENDSRCALPHA, rwBLENDINVSRCALPHA)
    pNtlPLWorldDecal.SetPosition(sDecalPropParam._Pos)
    pNtlPLWorldDecal.SetName(sDecalPropParam._TexName)
    pNtlPLWorldDecal.SetNameLen(sDecalPropParam._TexNameLen)

    if sDecalPropParam._UVAniCheck:
        if sDecalPropParam._UVAniPatternIdx == 0:
            EmitterUVAnim: "SNtlPrtStdEmitterPrtUVAnim" = None
            EmitterUVAnim.vDir.x = 0.0
            EmitterUVAnim.vDir.y = 0.0
            EmitterUVAnim.vDir.z = 1.0
            EmitterUVAnim.fVelocity = sDecalPropParam._UVAniSpeed
            EmitterUVAnim.fMaxOffset = 0.0
            pNtlPLWorldDecal.SetUVAnimAction(EmitterUVAnim)
        elif sDecalPropParam._UVAniPatternIdx == 1:
            EmitterUVAnim: "SNtlPrtStdEmitterPrtUVAnim" = None
            EmitterUVAnim.vDir.x = 0.0
            EmitterUVAnim.vDir.y = 0.0
            EmitterUVAnim.vDir.z = 1.0
            EmitterUVAnim.fVelocity = sDecalPropParam._UVAniSpeed
            EmitterUVAnim.fMaxOffset = sDecalPropParam._UVAniOffset
            pNtlPLWorldDecal.SetUVAnimAction(EmitterUVAnim)
        elif sDecalPropParam._UVAniPatternIdx == 2:
            pNtlPLWorldDecal.Set2DRoateAction(sDecalPropParam._UVAniOffset, sDecalPropParam._UVAniSpeed)
        elif sDecalPropParam._UVAniPatternIdx == 3:
            pNtlPLWorldDecal.SetSizeAction(sDecalPropParam._TexScale, sDecalPropParam._UVAniOffset, sDecalPropParam._UVAniSpeed)

    return pNtlPLWorldDecal

def DecalSaveIntoFile(self, pFile, pNtlPLWorldDecal) -> "RwBool":
    return pNtlPLWorldDecal.SaveIntoFile(pFile)

def DecalSaveIntoFileFromFileMem(self, pFile, pFileMem, pvOffset=None */) -> "BYTE":
    return CNtlPLWorldDecal.SaveIntoFileFromFileMem(pFile, pFileMem, pvOffset)

def DecalSkipToFile(self, pFile) -> "RwInt32":
    return CNtlPLWorldDecal.SkipToFile(pFile)

def DecalSkipToFileMem(self, pFileMem) -> "BYTE":
    return CNtlPLWorldDecal.SkipToFileMem(pFileMem)

def SectorPlantLoadFromFile(self, pFile, pNtlWorldSector) -> "RwBool":
    iNum = 0

    fread(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pPlantSet = NTL_NEW sSECTOR_PLANT_SET_ATTR
        iPlantObjNum: "RwInt32" = None

        fread(pPlantSet.iSetIdx, len(RwInt32), 1, pFile)  # Set Index
        fread(iPlantObjNum, len(RwInt32), 1, pFile)  # Obj Num

        for j in range(0, iPlantObjNum):
            pPlantObj = NTL_NEW sSECTOR_PLANT_SET_ATTR.sSECTOR_PLANT_OBJ_ATTR

            fread(pPlantObj.iTileIdx, len(RwInt32), 1, pFile)  # Tile Index

            pPlantSet.vecPlantObj.push_back(pPlantObj)
        pNtlWorldSector.m_vecPlantSet.push_back(pPlantSet)

    GetSceneManager().GetPlant().OnLoad(pNtlWorldSector)

    return True

def SectorPlantSaveIntoFile(self, pFile, pNtlWorldSector) -> "RwBool":
    iNum = 0

    iNum = RwInt32(pNtlWorldSector.m_vecPlantSet.size())
    fwrite(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pPlantSet = pNtlWorldSector.m_vecPlantSet.at(i)
        iPlantObjNum = RwInt32(pPlantSet.vecPlantObj.size())

        fwrite(pPlantSet.iSetIdx, len(RwInt32), 1, pFile)  # Set Index
        fwrite(iPlantObjNum, len(RwInt32), 1, pFile)  # Obj Num

        for j in range(0, iPlantObjNum):
            fwrite(pPlantSet.vecPlantObj.at(j).iTileIdx, len(RwInt32), 1, pFile)  # Tile Index

    return True

def SectorPlantSaveIntoFileFromFileMem(self, pFile, pFileMem) -> "BYTE":
    iNum: "RwInt32" = None
    CopyMemory(iNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    fwrite(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        iPlnatSet: "RwInt32" = None
        CopyMemory(iPlnatSet, pFileMem, len(RwInt32))
        pFileMem += len(RwInt32)
        fwrite(iPlnatSet, len(RwInt32), 1, pFile)

        iPlantObjNum: "RwInt32" = None
        CopyMemory(iPlantObjNum, pFileMem, len(RwInt32))
        pFileMem += len(RwInt32)
        fwrite(iPlantObjNum, len(RwInt32), 1, pFile)

        for j in range(0, iPlantObjNum):
            iTileIdx: "RwInt32" = None
            CopyMemory(iTileIdx, pFileMem, len(RwInt32))
            pFileMem += len(RwInt32)
            fwrite(iTileIdx, len(RwInt32), 1, pFile)

    return pFileMem

def SectorPlantSkipToFile(self, pFile) -> "RwBool":
    iNum = 0

    .fread(iNum, len(RwInt32), 1, pFile)

    for i in range(0, iNum):
        # skip set id
        .fseek(pFile, len(RwInt32), SEEK_CUR)

        # skip set num
        iPlantObjNum: "RwInt32" = None
        .fread(iPlantObjNum, len(RwInt32), 1, pFile)
        .fseek(pFile, len(RwInt32) * iPlantObjNum, SEEK_CUR)

    return .ftell(pFile)

def SectorPlantSkipToFileMem(self, pFileMem) -> "BYTE":
    iNum: "RwInt32" = None
    CopyMemory(iNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem += len(RwInt32)

        iPlantObjNum: "RwInt32" = None
        CopyMemory(iPlantObjNum, pFileMem, len(RwInt32))
        pFileMem += len(RwInt32)

        for j in range(0, iPlantObjNum):
            pFileMem += len(RwInt32)

    return pFileMem

def SectorWorldLightLoadFromFile(self, pFile, pNtlWorldSector) -> "RwBool":
    iNum = 0

    fread(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLWorldLight_Sphere = WorldLightSphereLoadFromFile(pFile)
        if pNtlPLWorldLight_Sphere:
            pNtlWorldSector.m_vecNtlPLEntityWorldLight_Sphere.push_back(pNtlPLWorldLight_Sphere)

    fread(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLWorldLight_Box = WorldLightBoxLoadFromFile(pFile)
        if pNtlPLWorldLight_Box:
            pNtlWorldSector.m_vecNtlPLEntityWorldLight_Box.push_back(pNtlPLWorldLight_Box)

    return True

def SectorWorldLightSaveIntoFile(self, pFile, pNtlWorldSector) -> "RwBool":
    iNum = 0

    iNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityWorldLight_Sphere.size())
    fwrite(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLWorldLight_Sphere = CNtlPLWorldLight_Sphere(pNtlWorldSector.m_vecNtlPLEntityWorldLight_Sphere.at(i))

        WorldLightSphereSaveIntoFile(pFile, pNtlPLWorldLight_Sphere)

    iNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityWorldLight_Box.size())
    fwrite(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLWorldLight_Box = CNtlPLWorldLight_Box(pNtlWorldSector.m_vecNtlPLEntityWorldLight_Box.at(i))

        WorldLightBoxSaveIntoFile(pFile, pNtlPLWorldLight_Box)

    return True

def SectorWorldLightSaveIntoFileFromFileMem(self, pFile, pFileMem, iIdxSrcField=-1 */, iIdxDstField=-1 */, pWorldFieldMgr=None */) -> "BYTE":
    iNum = 0

    vOffset: "RwV3d" = None
    if pWorldFieldMgr:
        vOffset = pWorldFieldMgr.GetFieldRelativeCoord(iIdxSrcField, iIdxDstField)
    else:
        vOffset.z = vOffset.x = 0.0
    vOffset.y = 0.0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    .fwrite(iNum, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = WorldLightSphereSaveIntoFileFromFileMem(pFile, pFileMem, vOffset)

    CopyMemory(iNum, pFileMem, len(RwInt32))
    .fwrite(iNum, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = WorldLightBoxSaveIntoFileFromFileMem(pFile, pFileMem, vOffset)

    return pFileMem

def SectorWorldLightSkipToFile(self, pFile) -> "RwInt32":
    iNum = 0

    fread(iNum, len(RwInt32), 1, pFile)

    for i in range(0, iNum):
        WorldLightSphereSkipToFile(pFile)

    fread(iNum, len(RwInt32), 1, pFile)

    for i in range(0, iNum):
        WorldLightBoxSkipToFile(pFile)

    return .ftell(pFile)

def SectorWorldLightSkipToFileMem(self, pFileMem) -> "BYTE":
    iNum = 0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = WorldLightSphereSkipToFileMem(pFileMem)

    CopyMemory(iNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = WorldLightBoxSkipToFileMem(pFileMem)

    return pFileMem

def WorldLightSphereLoadFromFile(self, pFile) -> "CNtlPLWorldLight_Sphere":
    vPos: "RwV3d" = None
    clr: "RwRGBA" = None
    fRadius: "RwReal" = None
    eType = EPLWORLDLIGHT_SPHERE

    fread(vPos, len(RwV3d), 1, pFile)
    fread(clr, len(RwRGBA), 1, pFile)
    fread(fRadius, len(RwReal), 1, pFile)

    createParam: "SPLWorldLightCreateParam_Sphere" = None
    createParam.pPos = vPos
    createParam._pUserData = eType
    createParam.uiRed = clr.red
    createParam.uiGreen = clr.green
    createParam.uiBlue = clr.blue
    createParam.fRadius = fRadius

    pNtlPLWorldLight_Sphere = CNtlPLWorldLight_Sphere(GetSceneManager().CreateEntity(PLENTITY_WORLD_LIGHT, "NULL", createParam))
    DBO_ASSERT(pNtlPLWorldLight_Sphere, "Entity create failed.")

    return pNtlPLWorldLight_Sphere

def WorldLightSphereSaveIntoFile(self, pFile, pNtlPLWorldLightSphere) -> "RwBool":
    vPos = pNtlPLWorldLightSphere.GetPosition()
    clr = pNtlPLWorldLightSphere.GetColor()
    fRadius = pNtlPLWorldLightSphere.GetRadius()

    fwrite(vPos, len(RwV3d), 1, pFile)
    fwrite(clr, len(RwRGBA), 1, pFile)
    fwrite(fRadius, len(RwReal), 1, pFile)

    return True

def WorldLightSphereSaveIntoFileFromFileMem(self, pFile, pFileMem, pvOffset=None */) -> "BYTE":
    vPos: "RwV3d" = None
    CopyMemory(vPos, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    if pvOffset:
        vPos.x += pvOffset.x
        vPos.y += pvOffset.y
        vPos.z += pvOffset.z
    .fwrite(vPos, len(RwV3d), 1, pFile)

    clr: "RwRGBA" = None
    CopyMemory(clr, pFileMem, len(RwRGBA))
    pFileMem += len(RwRGBA)
    fwrite(clr, len(RwRGBA), 1, pFile)

    fRadius: "RwReal" = None
    CopyMemory(fRadius, pFileMem, len(RwReal))
    pFileMem += len(RwReal)
    fwrite(fRadius, len(RwReal), 1, pFile)

    return pFileMem

def WorldLightSphereSkipToFile(self, pFile) -> "RwInt32":
    SkipRange = len(RwV3d) + len(RwRGBA) + len(RwReal)

    # skip set id
    .fseek(pFile, SkipRange, SEEK_CUR)

    return .ftell(pFile)

def WorldLightSphereSkipToFileMem(self, pFileMem) -> "BYTE":
    pFileMem += len(RwV3d)
    pFileMem += len(RwRGBA)
    pFileMem += len(RwReal)

    return pFileMem

def WorldLightBoxLoadFromFile(self, pFile) -> "CNtlPLWorldLight_Box":
    vPos: "RwV3d" = None
    clr: "RwRGBA" = None
    vRot: "RwV3d" = None
    vScale: "RwV3d" = None
    eType = EPLWORLDLIGHT_BOX

    fread(vPos, len(RwV3d), 1, pFile)
    fread(clr, len(RwRGBA), 1, pFile)
    fread(vRot, len(RwV3d), 1, pFile)
    fread(vScale, len(RwV3d), 1, pFile)

    createParam: "SPLWorldLightCreateParam_Box" = None
    createParam.pPos = vPos
    createParam._pUserData = eType
    createParam.uiRed = clr.red
    createParam.uiGreen = clr.green
    createParam.uiBlue = clr.blue
    createParam.vScale = vScale
    createParam.vRotate = vRot

    pNtlPLWorldLight_Box = CNtlPLWorldLight_Box(GetSceneManager().CreateEntity(PLENTITY_WORLD_LIGHT, "NULL", createParam))
    DBO_ASSERT(pNtlPLWorldLight_Box, "Entity create failed.")

    return pNtlPLWorldLight_Box

def WorldLightBoxSaveIntoFile(self, pFile, pNtlPLWorldLightBox) -> "RwBool":
    vPos = pNtlPLWorldLightBox.GetPosition()
    clr = pNtlPLWorldLightBox.GetColor()
    vRot = *pNtlPLWorldLightBox.GetRotate()
    vScale = *pNtlPLWorldLightBox.GetScaleVector()

    fwrite(vPos, len(RwV3d), 1, pFile)
    fwrite(clr, len(RwRGBA), 1, pFile)
    fwrite(vRot, len(RwV3d), 1, pFile)
    fwrite(vScale, len(RwV3d), 1, pFile)

    return True

def WorldLightBoxSaveIntoFileFromFileMem(self, pFile, pFileMem, pvOffset=None */) -> "BYTE":
    vPos: "RwV3d" = None
    CopyMemory(vPos, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    if pvOffset:
        vPos.x += pvOffset.x
        vPos.y += pvOffset.y
        vPos.z += pvOffset.z
    .fwrite(vPos, len(RwV3d), 1, pFile)

    clr: "RwRGBA" = None
    CopyMemory(clr, pFileMem, len(RwRGBA))
    pFileMem += len(RwRGBA)
    fwrite(clr, len(RwRGBA), 1, pFile)

    vRot: "RwV3d" = None
    CopyMemory(vRot, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    fwrite(vRot, len(RwV3d), 1, pFile)

    vScale: "RwV3d" = None
    CopyMemory(vScale, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    fwrite(vScale, len(RwV3d), 1, pFile)

    return pFileMem

def WorldLightBoxSkipToFile(self, pFile) -> "RwInt32":
    SkipRange = len(RwV3d) + len(RwRGBA) + len(RwV3d) + len(RwV3d)

    # skip set id
    .fseek(pFile, SkipRange, SEEK_CUR)

    return .ftell(pFile)


def WorldLightBoxSkipToFileMem(self, pFileMem) -> "BYTE":
    pFileMem += len(RwV3d)
    pFileMem += len(RwRGBA)
    pFileMem += len(RwV3d)
    pFileMem += len(RwV3d)

    return pFileMem

def SectorOccluderLoadFromFile(self, pFile, pNtlWorldSector) -> "RwBool":
    iNum = 0

    fread(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLOccluder = OccluderLoadFromFile(pFile)
        if pNtlPLOccluder:
            pNtlWorldSector.m_vecNtlPLEntityOccluder_Quad.push_back(pNtlPLOccluder)
    pNtlWorldSector.CreateOccluderProxy(1.0, 1)

    # #ifdef dNTL_WORLD_TOOL_MODE
    CNtlPLOccluder_Quad.LoadSwapFile(pNtlWorldSector.DatumPoint.x, pNtlWorldSector.DatumPoint.y, pNtlWorldSector.DatumPoint.z)
    # #endif

    return True

def SectorOccluderSaveIntoFile(self, pFile, pNtlWorldSector) -> "RwBool":
    iNum = 0

    iNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityOccluder_Quad.size())
    fwrite(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLOccluder = CNtlPLOccluder_Quad(pNtlWorldSector.m_vecNtlPLEntityOccluder_Quad.at(i))

        OccluderSaveIntoFile(pFile, pNtlPLOccluder)

    return True

def SectorOccluderSaveIntoFileFromFileMem(self, pFile, pFileMem, iIdxSrcField=-1 */, iIdxDstField=-1 */, pWorldFieldMgr=None */) -> "BYTE":
    iNum = 0

    vOffset: "RwV3d" = None
    if pWorldFieldMgr:
        vOffset = pWorldFieldMgr.GetFieldRelativeCoord(iIdxSrcField, iIdxDstField)
    else:
        vOffset.z = vOffset.x = 0.0
    vOffset.y = 0.0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    .fwrite(iNum, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = OccluderSaveIntoFileFromFileMem(pFile, pFileMem, vOffset)

    return pFileMem

def SectorOccluderSkipToFile(self, pFile) -> "RwInt32":
    iNum = 0

    fread(iNum, len(RwInt32), 1, pFile)

    for i in range(0, iNum):
        OccluderSkipToFile(pFile)

    return .ftell(pFile)

def SectorOccluderSkipToFileMem(self, pFileMem) -> "BYTE":
    iNum = 0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = OccluderSkipToFileMem(pFileMem)

    return pFileMem

def OccluderLoadFromFile(self, pFile) -> "CNtlPLOccluder_Quad":
    vPos: "RwV3d" = None
    eFuncFlag: "RwUInt32" = None
    eOccluderType = EPLOCCLUDER_QUAD


    fread(eFuncFlag, len(RwUInt32), 1, pFile)

    # #ifndef dNTL_WORLD_TOOL_MODE
    if eFuncFlag & EPLOCCLUDER_FUNC_PVS:
        fseek(pFile, len(RwV3d), SEEK_CUR)
        fseek(pFile, len(RwInt32), SEEK_CUR)

        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
            uiLength = 0
            fread(uiLength, len(RwUInt32), 1, pFile)
            fseek(pFile, len(RwChar) * uiLength, SEEK_CUR)

        fseek(pFile, len(RwV3d), SEEK_CUR)
        fseek(pFile, len(RwV3d), SEEK_CUR)
        fseek(pFile, len(RwV3d), SEEK_CUR)
        fseek(pFile, len(RwV3d), SEEK_CUR)

        return None
    # #endif
    fread(vPos, len(RwV3d), 1, pFile)

    CreateParam: "SPLEntityCreateParam" = None
    CreateParam.pPos = vPos
    CreateParam._pUserData = eOccluderType

    pNtlPLOccluder = CNtlPLOccluder_Quad(GetSceneManager().CreateEntity(PLENTITY_OCCLUDER, "NULL", CreateParam))
    DBO_ASSERT(pNtlPLOccluder, "Entity create failed.")

    pNtlPLOccluder.SetOccluderFuncFlag(eFuncFlag)

    pNtlPLOccluder.LoadFromFile(pFile)

    return pNtlPLOccluder

def OccluderSaveIntoFile(self, pFile, pNtlPLOccluder) -> "RwBool":
    eFuncFlag = pNtlPLOccluder.GetOccluderFuncFlag()
    fwrite(eFuncFlag, len(RwUInt32), 1, pFile)

    vPos = pNtlPLOccluder.GetPosition()
    fwrite(vPos, len(RwV3d), 1, pFile)

    return pNtlPLOccluder.SaveIntoFile(pFile)

def OccluderSaveIntoFileFromFileMem(self, pFile, pFileMem, pvOffset=None */) -> "BYTE":
    eFuncFlag: "RwUInt32" = None
    CopyMemory(eFuncFlag, pFileMem, len(RwUInt32))
    pFileMem += len(RwUInt32)
    .fwrite(eFuncFlag, len(RwUInt32), 1, pFile)

    vPos: "RwV3d" = None
    CopyMemory(vPos, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    if pvOffset:
        vPos.x += pvOffset.x
        vPos.y += pvOffset.y
        vPos.z += pvOffset.z
    .fwrite(vPos, len(RwV3d), 1, pFile)

    return CNtlPLOccluder_Quad.SaveIntoFileFromFileMem(pFile, pFileMem)

def OccluderSkipToFile(self, pFile) -> "RwInt32":
    .fseek(pFile, len(RwUInt32), SEEK_CUR)

    .fseek(pFile, len(RwV3d), SEEK_CUR)

    return CNtlPLOccluder_Quad.SkipToFile(pFile)

def OccluderSkipToFileMem(self, pFileMem) -> "BYTE":
    pFileMem += len(RwUInt32)
    pFileMem += len(RwV3d)

    return CNtlPLOccluder_Quad.SkipToFileMem(pFileMem)

def SectorHeatHazeObjectLoadFromFile(self, pFile, pNtlWorldSector) -> "RwBool":
    iNum = 0

    fread(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLHeatHazeObject = HeatHazeObjectLoadFromFile(pFile)
        if pNtlPLHeatHazeObject:
            pNtlWorldSector.m_vecNtlPLEntityHeatHaze.push_back(pNtlPLHeatHazeObject)

    # #ifdef dNTL_WORLD_TOOL_MODE
    CNtlPLHeatHazeObject.LoadSwapFile(pNtlWorldSector.DatumPoint.x, pNtlWorldSector.DatumPoint.y, pNtlWorldSector.DatumPoint.z)
    # #endif

    return True

def SectorHeatHazeObjectSaveIntoFile(self, pFile, pNtlWorldSector) -> "RwBool":
    iNum = 0

    iNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityHeatHaze.size())
    fwrite(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLHeatHazeObject = CNtlPLHeatHazeObject(pNtlWorldSector.m_vecNtlPLEntityHeatHaze.at(i))

        HeatHazeObjectSaveIntoFile(pFile, pNtlPLHeatHazeObject)

    return True

def SectorHeatHazeObjectSaveIntoFileFromFileMem(self, pFile, pFileMem, iIdxSrcField=-1 */, iIdxDstField=-1 */, pWorldFieldMgr=None */) -> "BYTE":
    iNum = 0

    vOffset: "RwV3d" = None
    if pWorldFieldMgr:
        vOffset = pWorldFieldMgr.GetFieldRelativeCoord(iIdxSrcField, iIdxDstField)
    else:
        vOffset.z = vOffset.x = 0.0
    vOffset.y = 0.0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    .fwrite(iNum, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = HeatHazeObjectSaveIntoFileFromFileMem(pFile, pFileMem, vOffset)

    return pFileMem


def SectorHeatHazeObjectSkipToFile(self, pFile) -> "RwInt32":
    iNum = 0

    fread(iNum, len(RwInt32), 1, pFile)

    for i in range(0, iNum):
        HeatHazeObjectSkipToFile(pFile)

    return .ftell(pFile)

def SectorHeatHazeObjectSkipToFileMem(self, pFileMem) -> "BYTE":
    iNum = 0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = HeatHazeObjectSkipToFileMem(pFileMem)

    return pFileMem

def HeatHazeObjectLoadFromFile(self, pFile) -> "CNtlPLHeatHazeObject":
    sCreateParam: "SPLEntityCreateParam" = None
    sCreateParam.pPos = None

    pNtlPLHeatHazeObject = CNtlPLHeatHazeObject(GetSceneManager().CreateEntity(PLENTITY_HEATHAZE, "NULL", sCreateParam))
    DBO_ASSERT(pNtlPLHeatHazeObject, "Entity create failed.")

    pNtlPLHeatHazeObject.LoadFromFile(pFile)

    return pNtlPLHeatHazeObject

def HeatHazeObjectSaveIntoFile(self, pFile, pNtlPLHeatHazeObject) -> "RwBool":
    return pNtlPLHeatHazeObject.SaveIntoFile(pFile)

def HeatHazeObjectSaveIntoFileFromFileMem(self, pFile, pFileMem, pvOffset=None */) -> "BYTE":
    return CNtlPLHeatHazeObject.SaveIntoFileFromFileMem(pFile, pFileMem, pvOffset)

def HeatHazeObjectSkipToFile(self, pFile) -> "RwInt32":
    return CNtlPLHeatHazeObject.SkipToFile(pFile)

def HeatHazeObjectSkipToFileMem(self, pFileMem) -> "BYTE":
    return CNtlPLHeatHazeObject.SkipToFileMem(pFileMem)

def SectorLightObjectLoadFromFile(self, pFile, pNtlWorldSector) -> "RwBool":
    iNum = 0

    fread(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLLightObject = LightObjectLoadFromFile(pFile)
        if pNtlPLLightObject:
            pNtlWorldSector.m_vecNtlPLEntityLightObject.push_back(pNtlPLLightObject)

    return True

def SectorLightObjectSaveIntoFile(self, pFile, pNtlWorldSector) -> "RwBool":
    iNum = 0

    iNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityLightObject.size())
    fwrite(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLLightObject = CNtlPLLightObject(pNtlWorldSector.m_vecNtlPLEntityLightObject.at(i))

        LightObjectSaveIntoFile(pFile, pNtlPLLightObject)

    return True

def SectorLightObjectSaveIntoFileFromFileMem(self, pFile, pFileMem, iIdxSrcField=-1 */, iIdxDstField=-1 */, pWorldFieldMgr=None */) -> "BYTE":
    iNum = 0

    vOffset: "RwV3d" = None
    if pWorldFieldMgr:
        vOffset = pWorldFieldMgr.GetFieldRelativeCoord(iIdxSrcField, iIdxDstField)
    else:
        vOffset.z = vOffset.x = 0.0
    vOffset.y = 0.0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    .fwrite(iNum, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = LightObjectSaveIntoFileFromFileMem(pFile, pFileMem, vOffset)

    return pFileMem

def SectorLightObjectSkipToFile(self, pFile) -> "RwInt32":
    iNum = 0

    fread(iNum, len(RwInt32), 1, pFile)

    for i in range(0, iNum):
        LightObjectSkipToFile(pFile)

    return .ftell(pFile)

def SectorLightObjectSkipToFileMem(self, pFileMem) -> "BYTE":
    iNum = 0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = LightObjectSkipToFileMem(pFileMem)

    return pFileMem

def LightObjectLoadFromFile(self, pFile) -> "CNtlPLLightObject":
    sCreateParam: "SPLLightObjectCreateParam" = None

    fread(sCreateParam.rpLightType, len(RpLightType), 1, pFile)
    fread(sCreateParam.bRealLight, len(RwBool), 1, pFile)

    vPos: "RwV3d" = None
    fread(vPos, len(RwV3d), 1, pFile)
    sCreateParam.pPos = vPos

    fread(sCreateParam.vRotate, len(RwV3d), 1, pFile)

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        rgba: "RwRGBA" = None
        fread(rgba, len(RwRGBA), 1, pFile)
        RwRGBARealFromRwRGBA(sCreateParam.rgbafColor, rgba)

    fread(sCreateParam.fRadius, len(RwReal), 1, pFile)
    fread(sCreateParam.fAngle, len(RwReal), 1, pFile)

    fread(sCreateParam.bDecal, len(RwBool), 1, pFile)
    fread(sCreateParam.bWorldLight, len(RwBool), 1, pFile)

    pNtlPLLightObject = CNtlPLLightObject(GetSceneManager().CreateEntity(PLENTITY_LIGHT_OBJECT, "NULL", sCreateParam))
    DBO_ASSERT(pNtlPLLightObject, "Entity create failed.")

    return pNtlPLLightObject

def LightObjectSaveIntoFile(self, pFile, pNtlPLLightObject) -> "RwBool":
    eType = pNtlPLLightObject.GetLightType()
    fwrite(eType, len(RpLightType), 1, pFile)

    bIsRealLight = pNtlPLLightObject.IsRealLight()
    fwrite(bIsRealLight, len(RwBool), 1, pFile)

    vPos = pNtlPLLightObject.GetPosition()
    fwrite(vPos, len(RwV3d), 1, pFile)

    vRot = *pNtlPLLightObject.GetRotate()
    fwrite(vRot, len(RwV3d), 1, pFile)

    clrf = pNtlPLLightObject.GetColor()
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION_OLD):
        fwrite(clrf, len(RwRGBAReal), 1, pFile)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION):
        rgba: "RwRGBA" = None
        RwRGBAFromRwRGBAReal(rgba, clrf)
        fwrite(rgba, len(RwRGBA), 1, pFile)

    fRadius = pNtlPLLightObject.GetRadius()
    fwrite(fRadius, len(RwReal), 1, pFile)

    fAngle = pNtlPLLightObject.GetAngle()
    fwrite(fAngle, len(RwReal), 1, pFile)

    bIsEnabledDecal = pNtlPLLightObject.IsEnabledDecal()
    fwrite(bIsEnabledDecal, len(RwBool), 1, pFile)

    bIsEnabledWorldLight = pNtlPLLightObject.IsEnabledWorldLight()
    fwrite(bIsEnabledWorldLight, len(RwBool), 1, pFile)

    return True

def LightObjectSaveIntoFileFromFileMem(self, pFile, pFileMem, pvOffset=None */) -> "BYTE":
    eType: "RpLightType" = None
    CopyMemory(eType, pFileMem, len(RpLightType))
    pFileMem += len(RpLightType)
    .fwrite(eType, len(RpLightType), 1, pFile)

    bIsRealLight: "RwBool" = None
    CopyMemory(bIsRealLight, pFileMem, len(RwBool))
    pFileMem += len(RwBool)
    .fwrite(bIsRealLight, len(RwBool), 1, pFile)

    vPos: "RwV3d" = None
    CopyMemory(vPos, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    if pvOffset:
        vPos.x += pvOffset.x
        vPos.y += pvOffset.y
        vPos.z += pvOffset.z
    .fwrite(vPos, len(RwV3d), 1, pFile)

    vRot: "RwV3d" = None
    CopyMemory(vRot, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    .fwrite(vRot, len(RwV3d), 1, pFile)

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        clrf: "RwRGBAReal" = None
        CopyMemory(clrf, pFileMem, len(RwRGBAReal))
        pFileMem += len(RwRGBAReal)
        .fwrite(clrf, len(RwRGBAReal), 1, pFile)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        rgba: "RwRGBA" = None
        CopyMemory(rgba, pFileMem, len(RwRGBA))
        pFileMem += len(RwRGBA)
        .fwrite(rgba, len(RwRGBA), 1, pFile)

    fRadius: "RwReal" = None
    CopyMemory(fRadius, pFileMem, len(RwReal))
    pFileMem += len(RwReal)
    .fwrite(fRadius, len(RwReal), 1, pFile)

    fAngle: "RwReal" = None
    CopyMemory(fAngle, pFileMem, len(RwReal))
    pFileMem += len(RwReal)
    .fwrite(fAngle, len(RwReal), 1, pFile)

    bIsEnabledDecal: "RwBool" = None
    CopyMemory(bIsEnabledDecal, pFileMem, len(RwBool))
    pFileMem += len(RwBool)
    .fwrite(bIsEnabledDecal, len(RwBool), 1, pFile)

    bIsEnabledWorldLight: "RwBool" = None
    CopyMemory(bIsEnabledWorldLight, pFileMem, len(RwBool))
    pFileMem += len(RwBool)
    .fwrite(bIsEnabledWorldLight, len(RwBool), 1, pFile)

    return pFileMem

def LightObjectSkipToFile(self, pFile) -> "RwInt32":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        SkipRange = len(RpLightType) + len(RwBool) + len(RwV3d) + len(RwV3d) + len(RwRGBA) + len(RwReal) +
        len(RwReal) + len(RwBool) + len(RwBool)

        # skip set id
        .fseek(pFile, SkipRange, SEEK_CUR)

    return .ftell(pFile)

def LightObjectSkipToFileMem(self, pFileMem) -> "BYTE":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        pFileMem += len(RpLightType) + len(RwBool) + len(RwV3d) + len(RwV3d) + len(RwRGBAReal) + len(RwReal) +
        len(RwReal) + len(RwBool) + len(RwBool)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        pFileMem += len(RpLightType) + len(RwBool) + len(RwV3d) + len(RwV3d) + len(RwRGBA) + len(RwReal) +
        len(RwReal) + len(RwBool) + len(RwBool)

    return pFileMem

def SectorDecalVolumeLoadFromFile(self, pFile, pNtlWorldSector) -> "RwBool":
    iNum = 0

    fread(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLDecalVolume = DecalVolumeLoadFromFile(pFile)
        if pNtlPLDecalVolume:
            pNtlWorldSector.m_vecNtlPLEntityDecalVolume.push_back(pNtlPLDecalVolume)

    return True

def SectorDecalVolumeSaveIntoFile(self, pFile, pNtlWorldSector) -> "RwBool":
    iNum = 0

    iNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityDecalVolume.size())
    fwrite(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLDecalVolume = CNtlPLDecalVolume(pNtlWorldSector.m_vecNtlPLEntityDecalVolume.at(i))

        DecalVolumeSaveIntoFile(pFile, pNtlPLDecalVolume)

    return True

def SectorDecalVolumeSaveIntoFileFromFileMem(self, pFile, pFileMem, iIdxSrcField=-1 */, iIdxDstField=-1 */, pWorldFieldMgr=None */) -> "BYTE":
    iNum = 0

    vOffset: "RwV3d" = None
    if pWorldFieldMgr:
        vOffset = pWorldFieldMgr.GetFieldRelativeCoord(iIdxSrcField, iIdxDstField)
    else:
        vOffset.z = vOffset.x = 0.0
    vOffset.y = 0.0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    .fwrite(iNum, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = DecalVolumeSaveIntoFileFromFileMem(pFile, pFileMem, vOffset)

    return pFileMem

def SectorDecalVolumeSkipToFile(self, pFile) -> "RwInt32":
    iNum = 0

    fread(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        DecalVolumeSkipToFile(pFile)

    return .ftell(pFile)

def SectorDecalVolumeSkipToFileMem(self, pFileMem) -> "BYTE":
    iNum = 0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = DecalVolumeSkipToFileMem(pFileMem)

    return pFileMem

def DecalVolumeLoadFromFile(self, pFile) -> "CNtlPLDecalVolume":
    sCreateParam: "SPLDecalVolumeCreateParam" = None

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        uiLength = 0

        fread(uiLength, len(RwUInt32), 1, pFile)
        fread(sCreateParam.acTextureName, len(RwChar) * uiLength, 1, pFile)
        sCreateParam.acTextureName[uiLength] = '\0'

    vPos: "RwV3d" = None
    fread(vPos, len(RwV3d), 1, pFile)
    sCreateParam.pPos = vPos

    fread(sCreateParam.vRotation, len(RwV3d), 1, pFile)
    fread(sCreateParam.vScale, len(RwV3d), 1, pFile)
    fread(sCreateParam.clrDiffuse, len(RwRGBA), 1, pFile)
    fread(sCreateParam.fAppendOffset, len(RwReal), 1, pFile)
    fread(sCreateParam.fVisibleDist, len(RwReal), 1, pFile)
    fread(sCreateParam.uiDecalVolumeFlags, len(RwUInt32), 1, pFile)

    pNtlPLDecalVolume = CNtlPLDecalVolume(GetSceneManager().CreateEntity(PLENTITY_DECAL_VOLUME, "NULL", sCreateParam))
    DBO_ASSERT(pNtlPLDecalVolume, "Entity create failed.")

    return pNtlPLDecalVolume

def DecalVolumeSaveIntoFile(self, pFile, pNtlPLDecalVolume) -> "RwBool":
    acTextureName = [None] * 128  # was RwChar[128]
    strcpy_s(acTextureName, 128, pNtlPLDecalVolume.GetTextureName())

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION_OLD):
        fwrite(acTextureName, len(RwChar) * 128, 1, pFile)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION):
        uiLength = strlen(acTextureName)

        fwrite(uiLength, len(RwUInt32), 1, pFile)
        fwrite(acTextureName, len(RwChar) * uiLength, 1, pFile)

    vPos = pNtlPLDecalVolume.GetPosition()
    fwrite(vPos, len(RwV3d), 1, pFile)

    vRot = *pNtlPLDecalVolume.GetRotate()
    fwrite(vRot, len(RwV3d), 1, pFile)

    vScale = *pNtlPLDecalVolume.GetScale()
    fwrite(vScale, len(RwV3d), 1, pFile)

    clr = *pNtlPLDecalVolume.GetColor()
    fwrite(clr, len(RwRGBA), 1, pFile)

    fAppendOffset = pNtlPLDecalVolume.GetAppendOffset()
    fwrite(fAppendOffset, len(RwReal), 1, pFile)

    fVisibilityDistance = pNtlPLDecalVolume.GetVisibleDist()
    fwrite(fVisibilityDistance, len(RwReal), 1, pFile)

    uiDecalVolumeFlags = pNtlPLDecalVolume.GetDecalVolumeFlags()
    fwrite(uiDecalVolumeFlags, len(RwUInt32), 1, pFile)

    return True

def DecalVolumeSaveIntoFileFromFileMem(self, pFile, pFileMem, pvOffset=None */) -> "BYTE":
    acTextureName = [None] * 128  # was RwChar[128]

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        CopyMemory(acTextureName, pFileMem, len(RwChar) * 128)
        pFileMem += len(RwChar) * 128
        .fwrite(acTextureName, len(RwChar) * 128, 1, pFile)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0

        CopyMemory(uiLength, pFileMem, len(RwUInt32))
        .fwrite(uiLength, len(RwUInt32), 1, pFile)
        pFileMem += len(RwUInt32)

        CopyMemory(acTextureName, pFileMem, len(RwChar) * uiLength)
        acTextureName[uiLength] = '\0'
        pFileMem += len(RwChar) * uiLength
        .fwrite(acTextureName, len(RwChar) * uiLength, 1, pFile)

    vPos: "RwV3d" = None
    CopyMemory(vPos, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    if pvOffset:
        vPos.x += pvOffset.x
        vPos.y += pvOffset.y
        vPos.z += pvOffset.z
    .fwrite(vPos, len(RwV3d), 1, pFile)

    vRot: "RwV3d" = None
    CopyMemory(vRot, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    .fwrite(vRot, len(RwV3d), 1, pFile)

    vScale: "RwV3d" = None
    CopyMemory(vScale, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    .fwrite(vScale, len(RwV3d), 1, pFile)

    clr: "RwRGBA" = None
    CopyMemory(clr, pFileMem, len(RwRGBA))
    pFileMem += len(RwRGBA)
    .fwrite(clr, len(RwRGBA), 1, pFile)

    fAppendOffset: "RwReal" = None
    CopyMemory(fAppendOffset, pFileMem, len(RwReal))
    pFileMem += len(RwReal)
    .fwrite(fAppendOffset, len(RwReal), 1, pFile)

    fVisibilityDistance: "RwReal" = None
    CopyMemory(fVisibilityDistance, pFileMem, len(RwReal))
    pFileMem += len(RwReal)
    .fwrite(fVisibilityDistance, len(RwReal), 1, pFile)

    uiDecalVolumeFlags: "RwUInt32" = None
    CopyMemory(uiDecalVolumeFlags, pFileMem, len(RwUInt32))
    pFileMem += len(RwUInt32)
    .fwrite(uiDecalVolumeFlags, len(RwUInt32), 1, pFile)

    return pFileMem

def DecalVolumeSkipToFile(self, pFile) -> "RwInt32":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION_OLD):
        SkipRange = (len(RwChar) * 128) + len(RwV3d) + len(RwV3d) + len(RwV3d) +
        len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwUInt32)

        # skip set id
        .fseek(pFile, SkipRange, SEEK_CUR)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        uiLength = 0

        fread(uiLength, len(RwUInt32), 1, pFile)

        SkipRange = (len(RwChar) * uiLength) + len(RwV3d) + len(RwV3d) + len(RwV3d) +
        len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwUInt32)

        # skip set id
        .fseek(pFile, SkipRange, SEEK_CUR)

    return .ftell(pFile)

def DecalVolumeSkipToFileMem(self, pFileMem) -> "BYTE":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        pFileMem += (len(RwChar) * 128) + len(RwV3d) + len(RwV3d) + len(RwV3d) +
        len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwUInt32)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0

        CopyMemory(uiLength, pFileMem, len(RwUInt32))
        pFileMem += len(RwUInt32)

        pFileMem += (len(RwChar) * uiLength) + len(RwV3d) + len(RwV3d) + len(RwV3d) +
        len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwUInt32)

    return pFileMem

def SectorGamePropertyLoadFromFile(self, pFile, pNtlWorldSector) -> "RwBool":
    iNum = 0

    fread(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLGameProperty = GamePropertyLoadFromFile(pFile)
        if pNtlPLGameProperty:
            pNtlWorldSector.m_vecNtlPLEntityGameProperty.push_back(pNtlPLGameProperty)

    return True

def SectorGamePropertySaveIntoFile(self, pFile, pNtlWorldSector) -> "RwBool":
    iNum = 0

    iNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityGameProperty.size())
    fwrite(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLGameProperty = CNtlPLGameProperty(pNtlWorldSector.m_vecNtlPLEntityGameProperty.at(i))

        GamePropertySaveIntoFile(pFile, pNtlPLGameProperty)

    return True

def SectorGamePropertySaveIntoFileFromFileMem(self, pFile, pFileMem, iIdxSrcField=-1 */, iIdxDstField=-1 */, pWorldFieldMgr=None */) -> "BYTE":
    iNum = 0

    vOffset: "RwV3d" = None
    if pWorldFieldMgr:
        vOffset = pWorldFieldMgr.GetFieldRelativeCoord(iIdxSrcField, iIdxDstField)
    else:
        vOffset.z = vOffset.x = 0.0
    vOffset.y = 0.0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    .fwrite(iNum, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = GamePropertySaveIntoFileFromFileMem(pFile, pFileMem, vOffset)

    return pFileMem

def SectorGamePropertySkipToFile(self, pFile) -> "RwInt32":
    iNum = 0

    fread(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        GamePropertySkipToFile(pFile)

    return .ftell(pFile)

def SectorGamePropertySkipToFileMem(self, pFileMem) -> "BYTE":
    iNum = 0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = GamePropertySkipToFileMem(pFileMem)

    return pFileMem

def GamePropertyLoadFromFile(self, pFile) -> "CNtlPLGameProperty":
    sCreateParam: "SPLGamePropertyCreateParam" = None

    fread(sCreateParam.eShapeType, len(RwUInt32), 1, pFile)

    vPos: "RwV3d" = None
    fread(vPos, len(RwV3d), 1, pFile)
    sCreateParam.pPos = vPos

    fread(sCreateParam.vSize, len(RwV3d), 1, pFile)
    fread(sCreateParam.uiProperty, len(RwUInt32), 1, pFile)

    pNtlPLGameProperty = CNtlPLGameProperty(GetSceneManager().CreateEntity(PLENTITY_GAME_PROPERTY, "NULL", sCreateParam))
    DBO_ASSERT(pNtlPLGameProperty, "Entity create failed.")

    return pNtlPLGameProperty

def GamePropertySaveIntoFile(self, pFile, pNtlPLGameProperty) -> "RwBool":
    uiShapeType = pNtlPLGameProperty.GetShapeType()
    fwrite(uiShapeType, len(RwUInt32), 1, pFile)

    vPos = pNtlPLGameProperty.GetPosition()
    fwrite(vPos, len(RwV3d), 1, pFile)

    vSize = pNtlPLGameProperty.GetSize()
    fwrite(vSize, len(RwV3d), 1, pFile)

    uiGameProperty = pNtlPLGameProperty.GetGameProperty()
    fwrite(uiGameProperty, len(RwUInt32), 1, pFile)

    return True

def GamePropertySaveIntoFileFromFileMem(self, pFile, pFileMem, pvOffset=None */) -> "BYTE":
    eShapeType: "RwUInt32" = None
    CopyMemory(eShapeType, pFileMem, len(RwUInt32))
    pFileMem += len(RwUInt32)
    .fwrite(eShapeType, len(RwUInt32), 1, pFile)

    vPos: "RwV3d" = None
    CopyMemory(vPos, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    if pvOffset:
        vPos.x += pvOffset.x
        vPos.y += pvOffset.y
        vPos.z += pvOffset.z
    .fwrite(vPos, len(RwV3d), 1, pFile)

    vSize: "RwV3d" = None
    CopyMemory(vSize, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    .fwrite(vSize, len(RwV3d), 1, pFile)

    uiProperty: "RwUInt32" = None
    CopyMemory(uiProperty, pFileMem, len(RwUInt32))
    pFileMem += len(RwUInt32)
    .fwrite(uiProperty, len(RwUInt32), 1, pFile)

    return pFileMem

def GamePropertySkipToFile(self, pFile) -> "RwInt32":
    SkipRange = len(RwUInt32) + len(RwV3d) + len(RwV3d) + len(RwUInt32)

    .fseek(pFile, SkipRange, SEEK_CUR)

    return .ftell(pFile)

def GamePropertySkipToFileMem(self, pFileMem) -> "BYTE":
    pFileMem += len(RwUInt32) + len(RwV3d) + len(RwV3d) + len(RwUInt32)

    return pFileMem

def SectorDojoLoadFromFile(self, pFile, pNtlWorldSector) -> "RwBool":
    iNum = 0

    fread(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLDojo = DojoLoadFromFile(pFile)
        if pNtlPLDojo:
            pNtlWorldSector.m_vecNtlPLEntityDojo.push_back(pNtlPLDojo)

    return True

def SectorDojoSaveIntoFile(self, pFile, pNtlWorldSector) -> "RwBool":
    iNum = 0

    iNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityDojo.size())
    fwrite(iNum, len(RwInt32), 1, pFile)
    for i in range(0, iNum):
        pNtlPLDojo = CNtlPLDojo(pNtlWorldSector.m_vecNtlPLEntityDojo.at(i))

        DojoSaveIntoFile(pFile, pNtlPLDojo)

    return True

def SectorDojoSaveIntoFileFromFileMem(self, pFile, pFileMem, iIdxSrcField=-1 */, iIdxDstField=-1 */, pWorldFieldMgr=None */) -> "BYTE":
    iNum = 0

    vOffset: "RwV3d" = None
    if pWorldFieldMgr:
        vOffset = pWorldFieldMgr.GetFieldRelativeCoord(iIdxSrcField, iIdxDstField)
    else:
        vOffset.z = vOffset.x = 0.0
    vOffset.y = 0.0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    .fwrite(iNum, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = DojoSaveIntoFileFromFileMem(pFile, pFileMem, vOffset)

    return pFileMem

def SectorDojoSkipToFile(self, pFile) -> "RwInt32":
    iNum = 0

    fread(iNum, len(RwInt32), 1, pFile)

    for i in range(0, iNum):
        DojoSkipToFile(pFile)

    return .ftell(pFile)

def SectorDojoSkipToFileMem(self, pFileMem) -> "BYTE":
    iNum = 0

    CopyMemory(iNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    for i in range(0, iNum):
        pFileMem = DojoSkipToFileMem(pFileMem)

    return pFileMem

def DojoLoadFromFile(self, pFile) -> "CNtlPLDojo":
    sCreateParam: "SPLDojoCreateParam" = None

    vScale: "RwV3d" = None
    vRot: "RwV3d" = None
    vPos: "RwV3d" = None

    fread(vScale, len(RwV3d), 1, pFile)
    fread(vRot, len(RwV3d), 1, pFile)
    fread(vPos, len(RwV3d), 1, pFile)

    sCreateParam.pPos = vPos

    fread(sCreateParam.iDojoID, len(RwInt32), 1, pFile)
    fread(sCreateParam.fFadeInTime, len(RwReal), 1, pFile)
    fread(sCreateParam.fFadeOutTime, len(RwReal), 1, pFile)

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION_OLD):
        for i in range(0, dPL_DOJO_MAX_LEVEL):
            fread(sCreateParam.acObjectName[i], len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, pFile)
            fread(sCreateParam.acEffectNameUp[i], len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, pFile)
            fread(sCreateParam.acEffectNameDown[i], len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, pFile)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        for i in range(0, dPL_DOJO_MAX_LEVEL):
            uiLength = 0

            fread(uiLength, len(RwUInt32), 1, pFile)
            fread(sCreateParam.acObjectName[i], len(RwChar) * uiLength, 1, pFile)
            sCreateParam.acObjectName[i][uiLength] = '\0'

            fread(uiLength, len(RwUInt32), 1, pFile)
            fread(sCreateParam.acEffectNameUp[i], len(RwChar) * uiLength, 1, pFile)
            sCreateParam.acEffectNameUp[i][uiLength] = '\0'

            fread(uiLength, len(RwUInt32), 1, pFile)
            fread(sCreateParam.acEffectNameDown[i], len(RwChar) * uiLength, 1, pFile)
            sCreateParam.acEffectNameDown[i][uiLength] = '\0'

    pNtlPLDojo = CNtlPLDojo(GetSceneManager().CreateEntity(PLENTITY_DOJO, "NULL", sCreateParam))
    DBO_ASSERT(pNtlPLDojo, "Entity create failed.")

    pNtlPLDojo.SetPosition(vPos)
    pNtlPLDojo.SetRotate(vRot.x, vRot.y, vRot.z)
    pNtlPLDojo.SetScaleVector(vScale)

    return pNtlPLDojo

def DojoSaveIntoFile(self, pFile, pNtlPLDojo) -> "RwBool":
    vScale = *pNtlPLDojo.GetScaleVector()
    vRot = *pNtlPLDojo.GetRotate()
    vPos = pNtlPLDojo.GetPosition()

    fwrite(vScale, len(RwV3d), 1, pFile)
    fwrite(vRot, len(RwV3d), 1, pFile)
    fwrite(vPos, len(RwV3d), 1, pFile)

    iDojoID = pNtlPLDojo.GetDojoID()
    fFadeInTime = pNtlPLDojo.GetFadeInTime()
    fFadeOutTime = pNtlPLDojo.GetFadeOutTime()

    fwrite(iDojoID, len(RwInt32), 1, pFile)
    fwrite(fFadeInTime, len(RwReal), 1, pFile)
    fwrite(fFadeOutTime, len(RwReal), 1, pFile)

    acTemp = [None] * dPL_DOJO_RES_NAME_LEN  # was RwChar[dPL_DOJO_RES_NAME_LEN]

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION_OLD):
        for i in range(0, dPL_DOJO_MAX_LEVEL):
            strcpy_s(acTemp, dPL_DOJO_RES_NAME_LEN, pNtlPLDojo.GetResObjectName(i))
            fwrite(acTemp, len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, pFile)
            strcpy_s(acTemp, dPL_DOJO_RES_NAME_LEN, pNtlPLDojo.GetResEffectNameUp(i))
            fwrite(acTemp, len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, pFile)
            strcpy_s(acTemp, dPL_DOJO_RES_NAME_LEN, pNtlPLDojo.GetResEffectNameDown(i))
            fwrite(acTemp, len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, pFile)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION):
        for i in range(0, dPL_DOJO_MAX_LEVEL):
            uiLength = 0

            strcpy_s(acTemp, dPL_DOJO_RES_NAME_LEN, pNtlPLDojo.GetResObjectName(i))
            uiLength = strlen(acTemp)
            fwrite(uiLength, len(RwUInt32), 1, pFile)
            fwrite(acTemp, len(RwChar) * uiLength, 1, pFile)

            strcpy_s(acTemp, dPL_DOJO_RES_NAME_LEN, pNtlPLDojo.GetResEffectNameUp(i))
            uiLength = strlen(acTemp)
            fwrite(uiLength, len(RwUInt32), 1, pFile)
            fwrite(acTemp, len(RwChar) * uiLength, 1, pFile)

            strcpy_s(acTemp, dPL_DOJO_RES_NAME_LEN, pNtlPLDojo.GetResEffectNameDown(i))
            uiLength = strlen(acTemp)
            fwrite(uiLength, len(RwUInt32), 1, pFile)
            fwrite(acTemp, len(RwChar) * uiLength, 1, pFile)

    return True

def DojoSaveIntoFileFromFileMem(self, pFile, pFileMem, pvOffset=None */) -> "BYTE":
    vScale: "RwV3d" = None
    CopyMemory(vScale, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    .fwrite(vScale, len(RwV3d), 1, pFile)

    vRot: "RwV3d" = None
    CopyMemory(vRot, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    .fwrite(vRot, len(RwV3d), 1, pFile)

    vPos: "RwV3d" = None
    CopyMemory(vPos, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    if pvOffset:
        vPos.x += pvOffset.x
        vPos.y += pvOffset.y
        vPos.z += pvOffset.z
    .fwrite(vPos, len(RwV3d), 1, pFile)

    iDojoID: "RwInt32" = None
    CopyMemory(iDojoID, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    .fwrite(iDojoID, len(RwInt32), 1, pFile)

    fFade: "RwReal" = None
    CopyMemory(fFade, pFileMem, len(RwReal))
    pFileMem += len(RwReal)
    .fwrite(fFade, len(RwReal), 1, pFile)

    CopyMemory(fFade, pFileMem, len(RwReal))
    pFileMem += len(RwReal)
    .fwrite(fFade, len(RwReal), 1, pFile)

    acTemp = [None] * dPL_DOJO_RES_NAME_LEN  # was RwChar[dPL_DOJO_RES_NAME_LEN]

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        for i in range(0, dPL_DOJO_MAX_LEVEL):
            # object name
            CopyMemory(acTemp, pFileMem, len(RwChar) * dPL_DOJO_RES_NAME_LEN)
            pFileMem += len(RwChar) * dPL_DOJO_RES_NAME_LEN
            .fwrite(acTemp, len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, pFile)

            # upgrade effect name
            CopyMemory(acTemp, pFileMem, len(RwChar) * dPL_DOJO_RES_NAME_LEN)
            pFileMem += len(RwChar) * dPL_DOJO_RES_NAME_LEN
            .fwrite(acTemp, len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, pFile)

            # downgrade effect name
            CopyMemory(acTemp, pFileMem, len(RwChar) * dPL_DOJO_RES_NAME_LEN)
            pFileMem += len(RwChar) * dPL_DOJO_RES_NAME_LEN
            .fwrite(acTemp, len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, pFile)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        for i in range(0, dPL_DOJO_MAX_LEVEL):
            uiLength = 0

            # object name
            CopyMemory(uiLength, pFileMem, len(RwUInt32))
            fwrite(uiLength, len(RwUInt32), 1, pFile)
            pFileMem += len(RwUInt32)

            CopyMemory(acTemp, pFileMem, len(RwChar) * uiLength)
            acTemp[uiLength] = '\0'
            .fwrite(acTemp, len(RwChar) * uiLength, 1, pFile)
            pFileMem += len(RwChar) * uiLength

            # upgrade effect name
            CopyMemory(uiLength, pFileMem, len(RwUInt32))
            fwrite(uiLength, len(RwUInt32), 1, pFile)
            pFileMem += len(RwUInt32)

            CopyMemory(acTemp, pFileMem, len(RwChar) * uiLength)
            acTemp[uiLength] = '\0'
            .fwrite(acTemp, len(RwChar) * uiLength, 1, pFile)
            pFileMem += len(RwChar) * uiLength

            # downgrade effect name
            CopyMemory(uiLength, pFileMem, len(RwUInt32))
            fwrite(uiLength, len(RwUInt32), 1, pFile)
            pFileMem += len(RwUInt32)

            CopyMemory(acTemp, pFileMem, len(RwChar) * uiLength)
            acTemp[uiLength] = '\0'
            .fwrite(acTemp, len(RwChar) * uiLength, 1, pFile)
            pFileMem += len(RwChar) * uiLength

    return pFileMem

def DojoSkipToFile(self, pFile) -> "RwInt32":
    SkipRange = len(RwV3d) + len(RwV3d) + len(RwV3d) + len(RwInt32) + len(RwReal) + len(RwReal)

    .fseek(pFile, SkipRange, SEEK_CUR)

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        for i in range(0, dPL_DOJO_MAX_LEVEL):
            uiLength = 0

            fread(uiLength, len(RwUInt32), 1, pFile)
            fseek(pFile, len(RwChar) * uiLength, SEEK_CUR)

            fread(uiLength, len(RwUInt32), 1, pFile)
            fseek(pFile, len(RwChar) * uiLength, SEEK_CUR)

            fread(uiLength, len(RwUInt32), 1, pFile)
            fseek(pFile, len(RwChar) * uiLength, SEEK_CUR)

    return .ftell(pFile)

def DojoSkipToFileMem(self, pFileMem) -> "BYTE":
    pFileMem += len(RwV3d) + len(RwV3d) + len(RwV3d) + len(RwInt32) + len(RwReal) + len(RwReal)

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        for j in range(0, dPL_DOJO_MAX_LEVEL):
            pFileMem += len(RwChar) * dPL_DOJO_RES_NAME_LEN
            pFileMem += len(RwChar) * dPL_DOJO_RES_NAME_LEN
            pFileMem += len(RwChar) * dPL_DOJO_RES_NAME_LEN
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        for i in range(0, dPL_DOJO_MAX_LEVEL):
            uiLength = 0

            # object name
            CopyMemory(uiLength, pFileMem, len(RwUInt32))
            pFileMem += len(RwUInt32)
            pFileMem += len(RwChar) * uiLength

            # upgrade effect name
            CopyMemory(uiLength, pFileMem, len(RwUInt32))
            pFileMem += len(RwUInt32)
            pFileMem += len(RwChar) * uiLength

            # downgrade effect name
            CopyMemory(uiLength, pFileMem, len(RwUInt32))
            pFileMem += len(RwUInt32)
            pFileMem += len(RwChar) * uiLength

    return pFileMem

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

g_FA: "CNtlWorldFileAccessor" = None
g_FMA: "CNtlWorldFileMemAccessor" = None

def _RpNtlWorldHFLoadFromFile(pFile, PosX, PosY) -> "RwReal":
    NTL_FUNCTION("_RpNtlWorldHFLoadFromFile")

    Value = [None] * 3  # was RwUInt8[3]
    Result = 0
    RwInt32 WidthNum, DepthNum
    NPosX = RwInt32(PosX)
    NPosZ = RwInt32(PosY)
    XBasedOn0 = NPosX + dGET_WORLD_PARAM().WorldSizeHalf
    ZBasedOn0 = NPosZ + dGET_WORLD_PARAM().WorldSizeHalf
    WidthNum = dGET_WORLD_PARAM().WorldHeightfieldNum - XBasedOn0 / dGET_WORLD_PARAM().WorldSectorTileSize
    DepthNum = dGET_WORLD_PARAM().WorldHeightfieldNum - ZBasedOn0 / dGET_WORLD_PARAM().WorldSectorTileSize

    fseek(pFile, (len(RwUInt8) * 3) * (WidthNum + DepthNum * (dGET_WORLD_PARAM().WorldHeightfieldNum + 1)), SEEK_SET)
    fread(Value, len(RwUInt8), 3, pFile)

    NTL_RETURN((Value[0] + Value[1] + Value[2]) / 3.0 - 128.)

def _RpNtlWorldSectorMaterialExtensionRead(CurFieldTexInfo, pNtlWorldSector, pMaterial, pFile) -> None:
    NTL_FUNCTION("_RpNtlWorldSectorMaterialExtensionRead")

    if pFile:
        BoolFlag: "RwBool" = None
        pAlphaValueArray = NTL_NEW BYTE [dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum]

        ReadBuff = [0,]
        .fread(ReadBuff, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, pFile)
        pNtlWorldSector.m_pTextureBase = CNtlPLResourceManager.GetInstance().LoadTexture(ReadBuff, dGET_WORLD_PARAM().CurDefaultTexPath)
        DBO_ASSERT(pNtlWorldSector.m_pTextureBase, "Texture load failed.")

        # #ifdef dNTL_WORLD_COMBINE
        # if (CNtlPLGlobal::m_bCombine)
        # {
        # RwInt32 WidthNum, DepthNum;
        # RwReal XBasedOn0 = pNtlWorldSector->DatumPoint.x + dGET_WORLD_PARAM()->WorldSizeHalf;
        # RwReal ZBasedOn0 = pNtlWorldSector->DatumPoint.z + dGET_WORLD_PARAM()->WorldSizeHalf;
        # WidthNum = (int)(XBasedOn0 / (float)dGET_WORLD_PARAM()->WorldSectorSize);
        # DepthNum = (int)(ZBasedOn0 / (float)dGET_WORLD_PARAM()->WorldSectorSize);
        #
        # RwInt32 iFieldIdx = WidthNum + (DepthNum * dGET_WORLD_PARAM()->WorldSectorNum);
        #
        # RwChar	acCombineTex[NTL_MAX_DIR_PATH];
        # RwChar	acCombineTexPath[NTL_MAX_DIR_PATH];
        #
        # sprintf_s(acCombineTexPath, NTL_MAX_DIR_PATH, "%s\\cmap\\", dGET_WORLD_PARAM()->WorldProjectFolderName);
        # sprintf_s(acCombineTex, NTL_MAX_DIR_PATH, "%.8d.png", iFieldIdx);
        #
        # pNtlWorldSector->m_pTextureCombine	= CNtlPLResourceManager::GetInstance()->LoadTexture(acCombineTex, acCombineTexPath);
        # }
        # #endif

        .fread(pNtlWorldSector.m_TextureMatBase[0], len(D3DXMATRIX), 1, pFile)
        .fread(pNtlWorldSector.m_TextureMatBase[1], len(D3DXMATRIX), 1, pFile)
        .fread(pNtlWorldSector.m_TextureMatAngBase, len(RwReal), 1, pFile)
        .fread(pNtlWorldSector.m_TextureMatAddBase, len(RwUInt8), 1, pFile)


        # #ifdef dNTL_WORLD_TOOL_MODE

        CurFieldTexInfo.IdxCurLT = 0
        CurFieldTexInfo.BLT.AngTexMat = pNtlWorldSector.m_TextureMatAngBase
        CurFieldTexInfo.BLT.AngTexAdd = pNtlWorldSector.m_TextureMatAddBase
        strcpy_s(CurFieldTexInfo.BLT.StrName, rwTEXTUREBASENAMELENGTH, ReadBuff)

        # #endif

        for i in range(0, dNTL_SPLAT_LAYER_NUM):
            fread(BoolFlag, len(RwBool), 1, pFile)
            if BoolFlag:
                fread(ReadBuff, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, pFile)
                pNtlWorldSector.m_pTextureSplat[i] = CNtlPLResourceManager.GetInstance().LoadTexture(ReadBuff, dGET_WORLD_PARAM().CurDefaultTexPath)
                DBO_ASSERT(pNtlWorldSector.m_pTextureSplat[i], "Texture load failed.")

                # #ifdef dNTL_WORLD_TOOL_MODE

                CurFieldTexInfo.IdxCurLT = i + 1
                strcpy_s(CurFieldTexInfo.DLT[i].StrName, ReadBuff)

                # #endif

                fread(BoolFlag, len(RwBool), 1, pFile)
                if BoolFlag:
                    fread(ReadBuff, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, pFile)
                    pNtlWorldSector.m_pTextureAlpha[i] = \
                    CNtlPLResourceManager.GetInstance().CreateTexture(ReadBuff, dGET_WORLD_PARAM().WorldSectorTileNum, dGET_WORLD_PARAM().WorldSectorTileNum, dNTL_SPLAT_ALPHA_SIZE, rwRASTERFORMAT8888)

                    # Renderware is weird
                    RwTextureSetAddressing(pNtlWorldSector.m_pTextureAlpha[i], rwTEXTUREADDRESSCLAMP)
                    RwTextureSetFilterMode(pNtlWorldSector.m_pTextureAlpha[i], rwFILTERLINEAR)

                    fread(pAlphaValueArray, len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum, 1, pFile)
                    CNtlPLResourceManager.GetInstance().LoadAlphaBits(pNtlWorldSector.m_pTextureAlpha[i], pAlphaValueArray)

                fread(pNtlWorldSector.m_TextureMat[i][0], len(D3DXMATRIX), 1, pFile)
                fread(pNtlWorldSector.m_TextureMat[i][1], len(D3DXMATRIX), 1, pFile)
                fread(pNtlWorldSector.m_TextureMatAng[i], len(RwReal), 1, pFile)
                fread(pNtlWorldSector.m_TextureMatAdd[i], len(RwUInt8), 1, pFile)

                # #ifdef dNTL_WORLD_TOOL_MODE

                CurFieldTexInfo.DLT[i].AngTexMat = pNtlWorldSector.m_TextureMatAng[i]
                CurFieldTexInfo.DLT[i].AngTexAdd = pNtlWorldSector.m_TextureMatAdd[i]

                # #endif

        NTL_ARRAY_DELETE(pAlphaValueArray)

    # set material extension info.
    NtlWorlSectorSplat: "sRpNtlWorldSectorSplat" = None
    memset(NtlWorlSectorSplat, 0, len(sRpNtlWorldSectorSplat))
    NtlWorlSectorSplat.pNtlWorldSector = pNtlWorldSector
    RpNtlWorldSetSectorSplat(pMaterial, NtlWorlSectorSplat)

    NTL_RETURNVOID()

def _RpNtlWorldSectorMaterialExtensionCreate(pNtlSector, pMaterial) -> None:
    NTL_FUNCTION("_RpNtlWorldSectorMaterialExtensionCreate")

    pNtlWorldSector = pNtlSector.pNtlWorldSector

    # apply default textures 4 base layer
    pNtlWorldSector.m_pTextureBase = CNtlPLResourceManager.GetInstance().LoadTexture("NTL", dGET_WORLD_PARAM().CurDefaultTexPath)
    DBO_ASSERT(pNtlWorldSector.m_pTextureBase, "Texture load failed.")

    # initialize material plugin extension
    NtlWorlSectorSplat: "sRpNtlWorldSectorSplat" = None
    memset(NtlWorlSectorSplat, 0, len(sRpNtlWorldSectorSplat))
    NtlWorlSectorSplat.pNtlWorldSector = pNtlWorldSector
    RpNtlWorldSetSectorSplat(pMaterial, NtlWorlSectorSplat)

    NTL_RETURNVOID()

def _RpNtlWorldSectorGeometrySaveIntoFile(pWorldSector, pFile) -> "RwBool":
    #
    # WorldFileFormat - SectorInfo
    # SectorInfo占쏙옙 File占쏙옙 Save占싹댐옙 占싸븝옙占싱댐옙.

    NTL_FUNCTION("_RpNtlWorldSectorGeometrySaveIntoFile")

    MilePostGUID = 0
    pVList: "RwV3d" = None
    TrueFlag = True
    ZeroFlag = False
    pNtlSector = dNTL_WORLD_LOCAL(pWorldSector, pNtlSector)

    if not pNtlSector:
        DBO_TRACE(False, "pNtlSector is NULL at _RpNtlWorldSectorGeometrySaveIntoFile")
        return False


    pNtlWorldSector = pNtlSector.pNtlWorldSector

    if pFile:
        # texture base layer
        fwrite(pNtlWorldSector.m_pTextureBase.name, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, pFile)
        fwrite(pNtlWorldSector.m_TextureMatBase[0], len(D3DXMATRIX), 1, pFile)
        fwrite(pNtlWorldSector.m_TextureMatBase[1], len(D3DXMATRIX), 1, pFile)
        fwrite(pNtlWorldSector.m_TextureMatAngBase, len(RwReal), 1, pFile)
        fwrite(pNtlWorldSector.m_TextureMatAddBase, len(RwUInt8), 1, pFile)

        for i in range(0, dNTL_SPLAT_LAYER_NUM):
            if pNtlWorldSector.m_pTextureSplat[i]:
                fwrite(TrueFlag, len(RwBool), 1, pFile)
                fwrite(pNtlWorldSector.m_pTextureSplat[i].name, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, pFile)

                if pNtlWorldSector.m_pTextureAlpha[i]:
                    fwrite(TrueFlag, len(RwBool), 1, pFile)
                    fwrite(pNtlWorldSector.m_pTextureAlpha[i].name, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, pFile)
                    CNtlPLResourceManager.GetInstance().SaveAlphaBits(pNtlWorldSector.m_pTextureAlpha[i], pFile)
                else:
                    fwrite(ZeroFlag, len(RwBool), 1, pFile)

                # texture matrix info; [0] 4 alpha map, [1] 4 detail map
                fwrite(pNtlWorldSector.m_TextureMat[i][0], len(D3DXMATRIX), 1, pFile)
                fwrite(pNtlWorldSector.m_TextureMat[i][1], len(D3DXMATRIX), 1, pFile)
                fwrite(pNtlWorldSector.m_TextureMatAng[i], len(RwReal), 1, pFile)
                fwrite(pNtlWorldSector.m_TextureMatAdd[i], len(RwUInt8), 1, pFile)
            else:
                fwrite(ZeroFlag, len(RwBool), 1, pFile)

        # save heightfield info.
        pVList = RpMorphTargetGetVertices(pNtlWorldSector.m_pAtomic.geometry.morphTarget)
        fwrite(pVList, len(RwV3d) * dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum, 1, pFile)

        # save prelit
        pPrelights = RpGeometryGetPreLightColors(pNtlWorldSector.m_pAtomic.geometry)
        fwrite(pPrelights, len(RwRGBA) * dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum, 1, pFile)

        # map obj.; ornament
        NumMapObj = pNtlWorldSector.m_vecNtlPLEntityOrnament.size()
        fwrite(NumMapObj, len(RwInt32), 1, pFile)

        pNtlPLObject: "CNtlPLObject" = None
        SRT = [None] * 3  # was RwV3d[3]
        Name = [None] * 128  # was RwChar[128]
        EnableFlag: "RwBool" = None
        SID: "RwUInt32" = None
        ObjectID: "RwUInt32" = None
        VisibilityDist: "RwReal" = None
        ObjNameIdx: "DWORD" = None

        for i in range(0, NumMapObj):
            pNtlPLObject = CNtlPLObject(pNtlWorldSector.m_vecNtlPLEntityOrnament[i])
            CNtlMath.MathRwV3dAssign(SRT[0], pNtlPLObject.GetScale().x, pNtlPLObject.GetScale().y, pNtlPLObject.GetScale().z)
            CNtlMath.MathRwV3dAssign(SRT[1], pNtlPLObject.GetRotate().x, pNtlPLObject.GetRotate().y, pNtlPLObject.GetRotate().z)
            CNtlMath.MathRwV3dAssign(SRT[2], pNtlPLObject.GetPosition().x, pNtlPLObject.GetPosition().y, pNtlPLObject.GetPosition().z)
            .strcpy_s(Name, RwChar(pNtlPLObject.GetName()))
            fwrite(Name, len(RwChar) * 128, 1, pFile)
            fwrite(SRT[0], len(RwV3d), 1, pFile)
            fwrite(SRT[1], len(RwV3d), 1, pFile)
            fwrite(SRT[2], len(RwV3d), 1, pFile)

            uiObjectType = pNtlPLObject.GetObjectType()
            fwrite(uiObjectType, len(RwUInt32), 1, pFile)

            if pNtlPLObject.GetObjectTypePtr():
                pNtlPLObject.GetObjectTypePtr().SaveIntoFile(pFile)

            # serial id
            SID = pNtlPLObject.GetSID()
            fwrite(SID, len(RwUInt32), 1, pFile)

            ObjectID = pNtlPLObject.GetObjectSerialID()
            # #ifdef dNTL_WORLD_FORMAT_CONVERT // 占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙환占쏙옙dGET_WORLD_PARAM()->WorldObjectSerialID 占쏙옙占쏙옙퓸占쏙옙 占싼댐옙.
            if ObjectID == 0:
                ObjectID = dGET_WORLD_PARAM().WorldObjectSerialID
                dGET_WORLD_PARAM += 1().WorldObjectSerialID
            fwrite(ObjectID, len(RwUInt32), 1, pFile)
            # #endif

            # object name index
            ObjNameIdx = pNtlPLObject.GetObjNameIdx()
            fwrite(ObjNameIdx, len(DWORD), 1, pFile)

            # visibility distance
            VisibilityDist = pNtlPLObject.GetVisibleCullingDistance()
            fwrite(VisibilityDist, len(RwReal), 1, pFile)

            # enable trigger
            EnableFlag = pNtlPLObject.GetFlags() & NTL_PLEFLAG_TRIGGER
            fwrite(EnableFlag, len(RwBool), 1, pFile)

            # enable selection
            EnableFlag = pNtlPLObject.GetFlags() & NTL_PLEFLAG_SELECTION
            fwrite(EnableFlag, len(RwBool), 1, pFile)

            # enable alterable; dynamic obj.s.
            EnableFlag = pNtlPLObject.GetFlags() & NTL_PLEFLAG_ALTERABLE
            fwrite(EnableFlag, len(RwBool), 1, pFile)

            # enable portal
            EnableFlag = pNtlPLObject.GetFlags() & NTL_PLEFLAG_PORTAL
            fwrite(EnableFlag, len(RwBool), 1, pFile)

            # enable path engine collision
            EnableFlag = pNtlPLObject.GetFlags() & NTL_PLEFLAG_PECOLLISION
            fwrite(EnableFlag, len(RwBool), 1, pFile)

            # enable Shadow Prop
            EnableFlag = pNtlPLObject.GetFlags() & NTL_PLEFLAG_SHADOW_PROP
            # if ((Name[3] == 'n' || Name[3] == 'N') &&
            # Name[4] == '_' &&
            # (Name[5] == 't' || Name[5] == 'T') &&
            # (Name[6] == 'r' || Name[6] == 'R') &&
            # (Name[7] == 'e' || Name[7] == 'E') &&
            # (Name[8] == 'e' || Name[8] == 'E') &&
            # Name[9] == '_')
            # {
            # EnableFlag = TRUE;
            # }
            fwrite(EnableFlag, len(RwBool), 1, pFile)

            # object PS map
            pNtlPLObject.SavePSMap(pFile)

            # milepost GUID
            MilePostGUID = pNtlPLObject.GetMilepostID()
            EnableFlag = (pNtlPLObject.GetProperty().GetObjectType() == E_OBJECT_MILEPOST and MilePostGUID)
            fwrite(EnableFlag, len(RwBool), 1, pFile)
            if EnableFlag:
                fwrite(MilePostGUID, len(RwUInt32), 1, pFile)

            # attach lightojbect
            pNtlPLObject.SaveLightObjectAttachData(pFile)

        # water
        pSectorWaterAttr = pNtlWorldSector.m_pWater
        if pSectorWaterAttr:
            .fwrite(TrueFlag, len(RwBool), 1, pFile)
            .fwrite(pSectorWaterAttr._Height, len(RwReal), 1, pFile)
            .fwrite(pSectorWaterAttr._RGBA, len(RwRGBA), 1, pFile)
            .fwrite(pSectorWaterAttr._RenderstateSrc, len(DWORD), 1, pFile)
            .fwrite(pSectorWaterAttr._RenderstateDst, len(DWORD), 1, pFile)
            .fwrite(pSectorWaterAttr._RotTrans, len(RwReal), 1, pFile)
            .fwrite(pSectorWaterAttr._SclTrans, len(RwReal), 1, pFile)
            .fwrite(pSectorWaterAttr._DepthMapSize, len(RwInt32), 1, pFile)
            .fwrite(pSectorWaterAttr._DepthMapHeightVariation[0], len(RwReal), 1, pFile)
            .fwrite(pSectorWaterAttr._DepthMapHeightVariation[1], len(RwReal), 1, pFile)
            .fwrite(pSectorWaterAttr._IdxSequence, len(RwInt32), 1, pFile)

            if pSectorWaterAttr._pDepthMap:
                .fwrite(TrueFlag, len(RwBool), 1, pFile)
                CNtlPLResourceManager.GetInstance().SaveAlphaBits(pSectorWaterAttr._pDepthMap, pFile)
            else:
                .fwrite(ZeroFlag, len(RwBool), 1, pFile)
        else:
            .fwrite(ZeroFlag, len(RwBool), 1, pFile)

        # shadow
        pNtlWorldShadow = pNtlWorldSector.m_pNtlWorldShadow
        if pNtlWorldShadow.m_pTexShadow:
            .fwrite(TrueFlag, len(RwBool), 1, pFile)
            .fwrite(pNtlWorldShadow.m_rgbaShadow, len(RwRGBA), 1, pFile)
            .fwrite(pNtlWorldShadow.m_CamViewWindowX, len(RwReal), 1, pFile)
            .fwrite(pNtlWorldShadow.m_matLight, len(RwMatrix), 1, pFile)

            Size = RwRasterGetWidth(pNtlWorldShadow.m_pTexShadow.raster)
            .fwrite(Size, len(RwInt32), 1, pFile)
            CNtlPLResourceManager.GetInstance().SaveTexture(pNtlWorldShadow.m_pTexShadow, pFile)
        else:
            .fwrite(ZeroFlag, len(RwBool), 1, pFile)

        # effects
        pEntity: "CNtlPLEntity" = None
        NumEff = pNtlWorldSector.m_vecNtlPLEntityEffect.size()
        fwrite(NumEff, len(RwInt32), 1, pFile)

        for i in range(0, NumEff):
            pEntity = pNtlWorldSector.m_vecNtlPLEntityEffect[i]
            CNtlMath.MathRwV3dAssign(SRT[0], pEntity.GetScale(), pEntity.GetScale(), pEntity.GetScale())
            CNtlMath.MathRwV3dAssign(SRT[1], pEntity.GetRotate().x, pEntity.GetRotate().y, pEntity.GetRotate().z)
            CNtlMath.MathRwV3dAssign(SRT[2], pEntity.GetPosition().x, pEntity.GetPosition().y, pEntity.GetPosition().z)
            .strcpy_s(Name, RwChar(pEntity.GetName()))
            fwrite(Name, len(RwChar) * 128, 1, pFile)
            fwrite(SRT[0], len(RwV3d), 1, pFile)
            fwrite(SRT[1], len(RwV3d), 1, pFile)
            fwrite(SRT[2], len(RwV3d), 1, pFile)

            # visibility distance
            VisibilityDist = pEntity.GetVisibleCullingDistance()
            fwrite(VisibilityDist, len(RwReal), 1, pFile)

        # enviroment sound
        NumSound = RwInt32(pNtlWorldSector.m_vecNtlPLEntitySound.size())
        fwrite(NumSound, len(RwInt32), 1, pFile)

        for i in range(0, NumSound):
            Pos = CNtlPLSound(pNtlWorldSector.m_vecNtlPLEntitySound[i]).GetPosition()
            Vol = CNtlPLSound(pNtlWorldSector.m_vecNtlPLEntitySound[i]).GetVolume()
            RadiusMin = CNtlPLSound(pNtlWorldSector.m_vecNtlPLEntitySound[i]).GetRadius(True)
            RadiusMax = CNtlPLSound(pNtlWorldSector.m_vecNtlPLEntitySound[i]).GetRadius(False)

            NameSound = [0,]
            strcpy_s(NameSound, 32, CNtlPLSound(pNtlWorldSector.m_vecNtlPLEntitySound[i]).GetName())

            fwrite(NameSound, len(RwChar) * 32, 1, pFile)
            fwrite(Vol, len(RwReal), 1, pFile)
            fwrite(RadiusMin, len(RwReal), 1, pFile)
            fwrite(RadiusMax, len(RwReal), 1, pFile)
            fwrite(Pos, len(RwV3d), 1, pFile)

        # bgm sound
        # CZ-BGM
        NumSoundBGM = RwInt32(pNtlWorldSector.m_vecNtlPLEntitySoundBGM.size())
        fwrite(NumSoundBGM, len(RwInt32), 1, pFile)

        for i in range(0, NumSoundBGM):
            Pos = CNtlPLSoundBGM(pNtlWorldSector.m_vecNtlPLEntitySoundBGM[i]).GetPosition()
            #RwReal	Vol			= static_cast<CNtlPLSoundBGM*>(pNtlWorldSector->m_vecNtlPLEntitySoundBGM[i])->GetVolume();
            Radius = CNtlPLSoundBGM(pNtlWorldSector.m_vecNtlPLEntitySoundBGM[i]).GetRadius()

            NameSound = [0,]
            strcpy_s(NameSound, 32, CNtlPLSoundBGM(pNtlWorldSector.m_vecNtlPLEntitySoundBGM[i]).GetName())

            fwrite(NameSound, len(RwChar) * 32, 1, pFile)
            #fwrite(&Vol, sizeof(RwReal), 1, pFile);
            fwrite(Radius, len(RwReal), 1, pFile)
            fwrite(Pos, len(RwV3d), 1, pFile)

        # soft edged spot light
        # 		RwV3d		SSPos;
        # 		RwV3d*		pSSRot;
        # 		RwInt32		SSNum = static_cast<RwInt32>(pNtlWorldSector->m_vecNtlPLEntitySS.size());
        # 		RwRGBAReal	SSClr;
        # 		RwReal		SSAng, SSRad;
        # 		CNtlPLSpot*	SSEntity;
        #
        # 		fwrite(&SSNum, sizeof(RwInt32), 1, pFile);
        #
        # 		for(int i = 0; i < SSNum; ++i)
        # 		{
        # 			SSEntity	= static_cast<CNtlPLSpot*>(pNtlWorldSector->m_vecNtlPLEntitySS[i]);
        # 			SSPos		= SSEntity->GetPosition();
        # 			pSSRot		= SSEntity->GetRotate();
        # 			SSClr		= SSEntity->GetColor();
        # 			SSAng		= SSEntity->GetAngle();
        # 			SSRad		= SSEntity->GetRadius();
        #
        # 			fwrite(&SSPos, sizeof(RwV3d), 1, pFile);
        # 			fwrite(pSSRot, sizeof(RwV3d), 1, pFile);
        # 			fwrite(&SSClr, sizeof(RwRGBAReal), 1, pFile);
        # 			fwrite(&SSAng, sizeof(RwReal), 1, pFile);
        # 			fwrite(&SSRad, sizeof(RwReal), 1, pFile);
        # 		}

        # Sector Cull
        fwrite(pNtlWorldSector.m_IsCulled, len(RwBool), 1, pFile)

        # Tile Transparency
        fwrite(pNtlWorldSector.m_IsTileTransparency, len(RwBool), 1, pFile)

        # Shoreline
        if pNtlWorldSector.m_pNtlPLEntityShoreLine and CNtlPLShoreLine(pNtlWorldSector.m_pNtlPLEntityShoreLine).IsValidShoreline():
            fwrite(TrueFlag, len(RwBool), 1, pFile)

            pSL = CNtlPLShoreLine(pNtlWorldSector.m_pNtlPLEntityShoreLine)
            pSL.SaveIntoFile(pFile)
        else:
            fwrite(ZeroFlag, len(RwBool), 1, pFile)

        # decals
        EntityNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityDecal.size())

        fwrite(EntityNum, len(RwInt32), 1, pFile)

        for i in range(0, EntityNum):
            CNtlPLWorldDecal(pNtlWorldSector.m_vecNtlPLEntityDecal[i]).SaveIntoFile(pFile)

        # plant
        iPlantSetNum = RwInt32(pNtlWorldSector.m_vecPlantSet.size())

        fwrite(iPlantSetNum, len(RwInt32), 1, pFile)

        for i in range(0, iPlantSetNum):
            pPlantSet = pNtlWorldSector.m_vecPlantSet.at(i)
            iPlantObjNum = RwInt32(pPlantSet.vecPlantObj.size())

            fwrite(pPlantSet.iSetIdx, len(RwInt32), 1, pFile)  # Set Index
            fwrite(iPlantObjNum, len(RwInt32), 1, pFile)  # Obj Num

            for j in range(0, iPlantObjNum):
                fwrite(pPlantSet.vecPlantObj.at(j).iTileIdx, len(RwInt32), 1, pFile)  # Tile Index

        # world light sphere
        iWLSphereNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityWorldLight_Sphere.size())

        fwrite(iWLSphereNum, len(RwInt32), 1, pFile)

        for i in range(0, iWLSphereNum):
            pWLSphere = pNtlWorldSector.m_vecNtlPLEntityWorldLight_Sphere.at(i)

            vPos = pWLSphere.GetPosition()
            clr = pWLSphere.GetColor()
            fRadius = pWLSphere.GetRadius()

            fwrite(vPos, len(RwV3d), 1, pFile)
            fwrite(clr, len(RwRGBA), 1, pFile)
            fwrite(fRadius, len(RwReal), 1, pFile)

        # world light box
        iWLBoxNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityWorldLight_Box.size())

        fwrite(iWLBoxNum, len(RwInt32), 1, pFile)

        for i in range(0, iWLBoxNum):
            pWLBox = pNtlWorldSector.m_vecNtlPLEntityWorldLight_Box.at(i)

            vPos = pWLBox.GetPosition()
            clr = pWLBox.GetColor()
            vRot = *pWLBox.GetRotate()
            vScale = *pWLBox.GetScaleVector()

            fwrite(vPos, len(RwV3d), 1, pFile)
            fwrite(clr, len(RwRGBA), 1, pFile)
            fwrite(vRot, len(RwV3d), 1, pFile)
            fwrite(vScale, len(RwV3d), 1, pFile)

        # occluder
        iOccluderQuadNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityOccluder_Quad.size())

        fwrite(iOccluderQuadNum, len(RwInt32), 1, pFile)

        for i in range(0, iOccluderQuadNum):
            pOccluder = pNtlWorldSector.m_vecNtlPLEntityOccluder_Quad.at(i)

            eFuncFlag = pOccluder.GetOccluderFuncFlag()
            vPos = pOccluder.GetPosition()
            iPlaneType = pOccluder.GetOccluderPlaneType()

            acTemp = [None] * 128  # was RwChar[128]
            strcpy_s(acTemp, 128, pOccluder.GetTriggerName())

            fwrite(eFuncFlag, len(RwUInt32), 1, pFile)
            fwrite(vPos, len(RwV3d), 1, pFile)
            fwrite(iPlaneType, len(RwInt32), 1, pFile)
            fwrite(acTemp, len(RwChar) * 128, 1, pFile)
            for j in range(0, 4):
                fwrite(pOccluder.GetVertexOriginal(j), len(RwV3d), 1, pFile)

        # heathaze
        iHeatHazeObjectNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityHeatHaze.size())

        fwrite(iHeatHazeObjectNum, len(RwInt32), 1, pFile)
        for i in range(0, iHeatHazeObjectNum):
            pHeatHaze = pNtlWorldSector.m_vecNtlPLEntityHeatHaze.at(i)

            for j in range(0, 4):
                fwrite(pHeatHaze.GetVertex(j), len(RwV3d), 1, pFile)

            fDistance = pHeatHaze.GetDistance()
            fwrite(fDistance, len(RwReal), 1, pFile)

            fwrite(pHeatHaze.HeatHazeData(), len(sNTL_HEATHAZE), 1, pFile)

        # light object
        iLightObjectNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityLightObject.size())
        fwrite(iLightObjectNum, len(RwInt32), 1, pFile)

        for i in range(0, iLightObjectNum):
            pLightObject = pNtlWorldSector.m_vecNtlPLEntityLightObject.at(i)

            eType: "RpLightType" = None
            eType = pLightObject.GetLightType()
            fwrite(eType, len(RpLightType), 1, pFile)

            bTemp: "RwBool" = None
            bTemp = pLightObject.IsRealLight()
            fwrite(bTemp, len(RwBool), 1, pFile)

            vTemp: "RwV3d" = None
            vTemp = pLightObject.GetPosition()
            fwrite(vTemp, len(RwV3d), 1, pFile)

            vTemp = *pLightObject.GetRotate()
            fwrite(vTemp, len(RwV3d), 1, pFile)

            rgbafTemp: "RwRGBAReal" = None
            rgbafTemp = pLightObject.GetColor()
            fwrite(rgbafTemp, len(RwRGBAReal), 1, pFile)

            fTemp: "RwReal" = None
            fTemp = pLightObject.GetRadius()
            fwrite(fTemp, len(RwReal), 1, pFile)

            fTemp = pLightObject.GetAngle()
            fwrite(fTemp, len(RwReal), 1, pFile)

            # CZ-LO
            bTemp = pLightObject.IsEnabledDecal()
            fwrite(bTemp, len(RwBool), 1, pFile)

            bTemp = pLightObject.IsEnabledWorldLight()
            fwrite(bTemp, len(RwBool), 1, pFile)

        # dojo
        iDojoNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityDojo.size())

        fwrite(iDojoNum, len(RwInt32), 1, pFile)
        for i in range(0, iDojoNum):
            pDojo = pNtlWorldSector.m_vecNtlPLEntityDojo.at(i)

            vScale = *pDojo.GetScaleVector()
            vRot = *pDojo.GetRotate()
            vPos = pDojo.GetPosition()

            fwrite(vScale, len(RwV3d), 1, pFile)
            fwrite(vRot, len(RwV3d), 1, pFile)
            fwrite(vPos, len(RwV3d), 1, pFile)

            iDojoID = pDojo.GetDojoID()
            fFadeInTime = pDojo.GetFadeInTime()
            fFadeOutTime = pDojo.GetFadeOutTime()

            fwrite(iDojoID, len(RwInt32), 1, pFile)
            fwrite(fFadeInTime, len(RwReal), 1, pFile)
            fwrite(fFadeOutTime, len(RwReal), 1, pFile)

            acTemp = [None] * dPL_DOJO_RES_NAME_LEN  # was RwChar[dPL_DOJO_RES_NAME_LEN]
            for i in range(0, dPL_DOJO_MAX_LEVEL):
                strcpy_s(acTemp, dPL_DOJO_RES_NAME_LEN, pDojo.GetResObjectName(i))
                fwrite(acTemp, len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, pFile)
                strcpy_s(acTemp, dPL_DOJO_RES_NAME_LEN, pDojo.GetResEffectNameUp(i))
                fwrite(acTemp, len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, pFile)
                strcpy_s(acTemp, dPL_DOJO_RES_NAME_LEN, pDojo.GetResEffectNameDown(i))
                fwrite(acTemp, len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, pFile)

    NTL_RETURN(True)

def AtomicBuildDataCB(pAtomic, data) -> "RpAtomic":
    if RpCollisionGeometryBuildData(RpAtomicGetGeometry(pAtomic), None) == None:
        woody = 0

    return None

def _RpNtlWorldSectorReadDummy(pFile) -> "RwBool":
    if not pFile:
        return False

    g_FA.Skip_Sector(pFile)

    return True

def _RpNtlWorldSectorReadMaterialDummy(pFile) -> "RwBool":
    if not pFile:
        return False

    g_FA.Skip_Material(pFile)

    return True

def _RpNtlWorldSectorMapObjLoadFromFile(pBuffer, pFile) -> "RwBool":
    NTL_FUNCTION("_RpNtlWorldSectorMapObjLoadFromFile")

    _RpNtlWorldSectorReadMaterialDummy(pFile)

    .fread(pBuffer, len(RwV3d) * dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum, 1, pFile)
    # skip rest of sector file stream for the rest sectors to load
    .fseek(pFile, len(RwRGBA) * dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum, SEEK_CUR)

    # skip rest of sector file stream for the rest sectors to load
    .fseek(pFile, len(RwRGBA) * dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum, SEEK_CUR)

    TmpObjNum: "RwInt32" = None
    fread(TmpObjNum, len(RwInt32), 1, pFile)

    for i in range(0, TmpObjNum):
        .fseek(pFile, len(RwInt32) + (len(RwChar) * 128) + (len(RwV3d) * 3), SEEK_CUR)

    NTL_RETURN(True)

def _RpNtlWorldGetFilePosDoodads(pFile) -> "RwBool":
    if not pFile:
        return False

    g_FA.Skip_Material(pFile)
    g_FA.Skip_Heightfield(pFile)
    g_FA.Skip_Diffuse(pFile)

    #
    # // skip material
    # _RpNtlWorldSectorReadMaterialDummy(pFile);
    #
    # // skip heightfield
    # ::fseek(pFile, sizeof(RwV3d) * dGET_WORLD_PARAM()->WorldSectorVertNum * dGET_WORLD_PARAM()->WorldSectorVertNum, SEEK_CUR);
    #
    # // skip rest of sector file stream for the rest sectors to load
    # ::fseek(pFile, sizeof(RwRGBA) * dGET_WORLD_PARAM()->WorldSectorVertNum * dGET_WORLD_PARAM()->WorldSectorVertNum, SEEK_CUR);

    return True

def _RpNtlWorldSectorGeometryLoadFromFile(CurFieldTexInfo, pNtlWorldSector, pFile) -> "RwBool":
    #
    # WorldFileFormat - SectorInfo
    # SectorInfo占쏙옙 File占싸븝옙占쏙옙 Load 占싹댐옙 占싸븝옙 占싱댐옙.

    NTL_FUNCTION("_RpNtlWorldSectorGeometryLoadFromFile")

    pGeometry: "RpGeometry" = None
    pMaterial: "RpMaterial" = None
    SurfProp: "RwSurfaceProperties" = None
    pMorphTarget: "RpMorphTarget" = None
    BoundingSphere: "RwSphere" = None
    pTexCoord: "RwTexCoords" = None
    pVList: "RwV3d" = None
    pTList: "RpTriangle" = None
    RwV2d SPos, EPos
    CurPtIndices = [None] * 4  # was RwInt16[4]
    RwInt32 m, n
    pPrelights: "RwRGBA" = None

    pGeometry = RpGeometryCreate(dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum, dGET_WORLD_PARAM().WorldSectorPolyNum, rpGEOMETRYPOSITIONS | rpGEOMETRYPRELIT | rpGEOMETRYTEXTURED)
    pMorphTarget = RpGeometryGetMorphTarget(pGeometry, 0)
    pMaterial = RpMaterialCreate()
    SurfProp.ambient = 1.0
    SurfProp.diffuse = 1.0
    SurfProp.specular = 1.0
    RpMaterialSetSurfaceProperties(pMaterial, SurfProp)

    pPrelights = RpGeometryGetPreLightColors(pGeometry)
    pVList = RpMorphTargetGetVertices(pMorphTarget)
    pTList = RpGeometryGetTriangles(pGeometry)
    pTexCoord = RpGeometryGetVertexTexCoords(pGeometry, rwTEXTURECOORDINATEINDEX0)

    _RpNtlWorldSectorMaterialExtensionRead(CurFieldTexInfo, pNtlWorldSector, pMaterial, pFile)

    if pFile:
        # load heightfield info.
        fread(pVList ,len(RwV3d) * dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum, 1, pFile)

        # load prelit
        fread(pPrelights, len(RwRGBA) * dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum, 1, pFile)

        # #ifdef dNTL_WORLD_TOOL_MODE
        # 		for (int i = 0; i < dGET_WORLD_PARAM()->WorldSectorVertNum * dGET_WORLD_PARAM()->WorldSectorVertNum; ++i)
        # 		{
        # 			if (pPrelights[i].alpha != 0)
        # 			{
        # 				pPrelights[i].alpha = 255;
        # 			}
        # 		}
        # #endif

        # map obj.; ornament
        NumMapObj: "RwInt32" = None
        fread(NumMapObj, len(RwInt32), 1, pFile)

        SRT = [None] * 3  # was RwV3d[3]
        Name = [None] * 128  # was RwChar[128]
        EnableFlag: "RwBool" = None
        SID: "RwUInt32" = None
        # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
        ObjectID: "RwUInt32" = None
        # #endif
        VisibilityDist: "RwReal" = None
        MilePostGUID = 0

        PLEntityCreateParam: "SPLObjectCreateParam" = None
        pNtlPLEntity = None
        pNtlWorldSector.m_vecNtlPLEntityOrnament.clear()

        # #ifndef dNTL_WORLD_TOOL_MODE

        NtlEventTriDoodads: "sNTL_EVENT_TRI_DOODADS" = None

        if NumMapObj:
            NtlEventTriDoodads.FlgTriDoodads = 0
            NtlEventTriDoodads.vecDat.reserve(10)
        # #endif

        for i in range(0, NumMapObj):
            fread(Name, len(RwChar) * 128, 1, pFile)
            fread(SRT[0], len(RwV3d), 1, pFile)
            fread(SRT[1], len(RwV3d), 1, pFile)
            fread(SRT[2], len(RwV3d), 1, pFile)

            DBO_ASSERT(strlen(Name), "Sector Object Load : Name Ivalid.")

            uiObjectType = EPL_OBJECT_TYPE_OUTDOOR_OBJECT
            fread(uiObjectType, len(RwUInt32), 1, pFile)

            PLEntityCreateParam.pPos = SRT[2]
            PLEntityCreateParam.bLoadMap = dGET_WORLD_PARAM().Loading

            bLoadScheduling = CNtlPLResourceManager.GetInstance().IsLoadScheduling()
            if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
                PLEntityCreateParam.bLoadMap = True
                CNtlPLResourceManager.GetInstance().SetLoadScheduling(False)

            pNtlPLEntity = CNtlPLEntity(GetSceneManager().CreateEntity(PLENTITY_OBJECT, Name, PLEntityCreateParam))
            DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

            CNtlPLResourceManager.GetInstance().SetLoadScheduling(bLoadScheduling)

            CNtlPLObject(pNtlPLEntity).SetObjectType(uiObjectType)
            if CNtlPLObject(pNtlPLEntity).GetObjectTypePtr():
                CNtlPLObject(pNtlPLEntity).GetObjectTypePtr().LoadFromFile(pFile)

            if CNtlPLObject(pNtlPLEntity).GetPlayAnim():
                CNtlPLObject(pNtlPLEntity).SetPlayAnimTime(NtlRandomNumber(0.0, 1.0))

            # #ifdef dNTL_WORLD_TOOL_MODE
            if True:  # scoped block (python does not have those, so here is an if)
                # If current doodads visual mode is set
                #pNtlPLEntity->SetVisible(CNtlWorldObjVisionAnalyzer::GetInstance()->GetCheck(eNWOVA_DOODADS));

                # doodads visibility distance culling mode setting
                CNtlPLObject(pNtlPLEntity).SetFadeEnable(True)
            # #endif

            CNtlPLObject(pNtlPLEntity).SetScale(SRT[0])
            CNtlPLObject(pNtlPLEntity).SetRotate(SRT[1].x, SRT[1].y, SRT[1].z)
            CNtlPLObject(pNtlPLEntity).SetPosition(SRT[2])

            # serial id
            fread(SID, len(RwUInt32), 1, pFile)
            pNtlPLEntity.SetSID(SID)

            # object id
            # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
            fread(ObjectID, len(RwUInt32), 1, pFile)
            CNtlPLObject(pNtlPLEntity).SetObjectSerialID(ObjectID)
            # #endif

            # object name index
            ObjNameIdx: "DWORD" = None
            fread(ObjNameIdx, len(DWORD), 1, pFile)
            pNtlPLEntity.SetObjNameIdx(ObjNameIdx)

            # visibility distance
            fread(VisibilityDist, len(RwReal), 1, pFile)
            pNtlPLEntity.SetVisibleCullingDistance(VisibilityDist)

            # enable trigger
            fread(EnableFlag, len(RwBool), 1, pFile)
            if EnableFlag:
                pNtlPLEntity.SetFlags(pNtlPLEntity.GetFlags() | NTL_PLEFLAG_TRIGGER)

                # #ifndef dNTL_WORLD_TOOL_MODE
                NtlEventTriDoodads.vecDat.push_back(pNtlPLEntity)
                # #endif

            # enable selection
            fread(EnableFlag, len(RwBool), 1, pFile)
            if EnableFlag:
                pNtlPLEntity.SetFlags(pNtlPLEntity.GetFlags() | NTL_PLEFLAG_SELECTION)

            pNtlWorldSector.m_vecNtlPLEntityOrnament.push_back(pNtlPLEntity)

            # enable alterable; dynamic obj.s.
            fread(EnableFlag, len(RwBool), 1, pFile)
            if EnableFlag:
                pNtlPLEntity.SetFlags(pNtlPLEntity.GetFlags() | NTL_PLEFLAG_ALTERABLE)

            # enable portal
            fread(EnableFlag, len(RwBool), 1, pFile)
            if EnableFlag:
                pNtlPLEntity.SetFlags(pNtlPLEntity.GetFlags() | NTL_PLEFLAG_PORTAL)

            # enable path engine collision
            fread(EnableFlag, len(RwBool), 1, pFile)
            if EnableFlag:
                pNtlPLEntity.SetFlags(pNtlPLEntity.GetFlags() | NTL_PLEFLAG_PECOLLISION)

            # enable shadow prop
            fread(EnableFlag, len(RwBool), 1, pFile)
            if EnableFlag:
                pNtlPLEntity.SetFlags(pNtlPLEntity.GetFlags() | NTL_PLEFLAG_SHADOW_PROP)

            # object PS map
            CNtlPLObject(pNtlPLEntity).LoadPSMap(pFile)

            if not GetNtlResourceManager().IsLoadScheduling():
                CNtlPLObject(pNtlPLEntity).SetAtomicPSMap()

            # milepost GUID
            fread(EnableFlag, len(RwBool), 1, pFile)
            if EnableFlag:
                fread(MilePostGUID, len(RwUInt32), 1, pFile)
                CNtlPLObject(pNtlPLEntity).SetMilepostID(MilePostGUID)

            # attach lightojbect
            CNtlPLObject(pNtlPLEntity).LoadLightObjectAttachData(pFile)
        # #ifdef dNTL_WORLD_TOOL_MODE
        CNtlPLObject.LoadSwapFile(pNtlWorldSector.DatumPoint.x, pNtlWorldSector.DatumPoint.y, pNtlWorldSector.DatumPoint.z)
        # #endif

        # #ifndef dNTL_WORLD_TOOL_MODE

        if NtlEventTriDoodads.vecDat.size():
            CNtlPLEventGenerator.OnTriDoodadsEvent(NtlEventTriDoodads)
            NtlEventTriDoodads.vecDat.clear()

        # #endif

        # water
        BooleanFlag: "RwBool" = None
        .fread(BooleanFlag, len(RwBool), 1, pFile)

        if BooleanFlag:
            SectorWaterAttr: "sSECTOR_WATER_ATTR" = None
            .fread(SectorWaterAttr._Height, len(RwReal), 1, pFile)
            .fread(SectorWaterAttr._RGBA, len(RwRGBA), 1, pFile)
            .fread(SectorWaterAttr._RenderstateSrc, len(DWORD), 1, pFile)
            .fread(SectorWaterAttr._RenderstateDst, len(DWORD), 1, pFile)
            .fread(SectorWaterAttr._RotTrans, len(RwReal), 1, pFile)
            .fread(SectorWaterAttr._SclTrans, len(RwReal), 1, pFile)
            .fread(SectorWaterAttr._DepthMapSize, len(RwInt32), 1, pFile)
            .fread(SectorWaterAttr._DepthMapHeightVariation[0], len(RwReal), 1, pFile)
            .fread(SectorWaterAttr._DepthMapHeightVariation[1], len(RwReal), 1, pFile)
            .fread(SectorWaterAttr._IdxSequence, len(RwInt32), 1, pFile)

            pSceneManager = CNtlPLVisualManager(GetSceneManager())
            pSceneManager.GetWater().OnCreate(pNtlWorldSector, SectorWaterAttr)

            .fread(BooleanFlag, len(RwBool), 1, pFile)
            if BooleanFlag:
                pNtlWorldSector.m_pWater._pDepthMap = CNtlPLResourceManager.GetInstance().CreateTexture("DepthMap", SectorWaterAttr._DepthMapSize, SectorWaterAttr._DepthMapSize, 32, rwRASTERFORMAT8888)

                RwTextureSetAddressing(pNtlWorldSector.m_pWater._pDepthMap, rwTEXTUREADDRESSCLAMP)
                RwTextureSetFilterMode(pNtlWorldSector.m_pWater._pDepthMap, rwFILTERLINEAR)

                pTmp = NTL_NEW BYTE [SectorWaterAttr._DepthMapSize * SectorWaterAttr._DepthMapSize]
                .fread(pTmp, len(BYTE) * SectorWaterAttr._DepthMapSize * SectorWaterAttr._DepthMapSize, 1, pFile)
                CNtlPLResourceManager.GetInstance().LoadAlphaBits(pNtlWorldSector.m_pWater._pDepthMap, pTmp)
                NTL_ARRAY_DELETE(pTmp)

        # shadow
        .fread(BooleanFlag, len(RwBool), 1, pFile)
        if BooleanFlag:
            pNtlWorldShadow = pNtlWorldSector.m_pNtlWorldShadow

            .fread(pNtlWorldShadow.m_rgbaShadow, len(RwRGBA), 1, pFile)
            .fread(pNtlWorldShadow.m_CamViewWindowX, len(RwReal), 1, pFile)
            .fread(pNtlWorldShadow.m_matLight, len(RwMatrix), 1, pFile)

            Size: "RwInt32" = None
            .fread(Size, len(RwInt32), 1, pFile)

            pNtlWorldShadow.m_pTexShadow = CNtlPLResourceManager.GetInstance().CreateTexture("ShadowMap", Size, Size, 32, rwRASTERFORMAT8888)

            RwTextureSetFilterMode(pNtlWorldShadow.m_pTexShadow, rwFILTERLINEAR)
            RwTextureSetAddressing(pNtlWorldShadow.m_pTexShadow, rwTEXTUREADDRESSCLAMP)

            CNtlPLResourceManager.GetInstance().LoadTexture(pNtlWorldShadow.m_pTexShadow, pFile)
            DBO_ASSERT(pNtlWorldShadow.m_pTexShadow, "Texture load failed.")

        # effects
        NumEff: "RwInt32" = None
        fread(NumEff, len(RwInt32), 1, pFile)

        for i in range(0, NumEff):
            fread(Name, len(RwChar) * 128, 1, pFile)
            fread(SRT[0], len(RwV3d), 1, pFile)
            fread(SRT[1], len(RwV3d), 1, pFile)
            fread(SRT[2], len(RwV3d), 1, pFile)

            PLEntityCreateParam.pPos = SRT[2]
            pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_EFFECT, Name, PLEntityCreateParam)
            DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

            # #ifdef dNTL_WORLD_TOOL_MODE

            pNtlPLEntity.SetVisible(CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_EFFECTS))

            if dGET_CUR_PALETTE() == ePM_EFFECT:
                (CNtlInstanceEffect(pNtlPLEntity)).SetVisibleBoundingVolume(True)
            else:
                (CNtlInstanceEffect(pNtlPLEntity)).SetVisibleBoundingVolume(False)

            # #endif

            pNtlPLEntity.SetScale(SRT[0].x)
            pNtlPLEntity.SetRotate(SRT[1].x, SRT[1].y, SRT[1].z)
            pNtlPLEntity.SetPosition(SRT[2])

            # visibility distance
            fread(VisibilityDist, len(RwReal), 1, pFile)
            pNtlPLEntity.SetVisibleCullingDistance(VisibilityDist)

            pNtlWorldSector.m_vecNtlPLEntityEffect.push_back(pNtlPLEntity)
        # #ifdef dNTL_WORLD_TOOL_MODE
        CNtlInstanceEffect.LoadSwapFile(pNtlWorldSector.DatumPoint.x, pNtlWorldSector.DatumPoint.y, pNtlWorldSector.DatumPoint.z)
        # #endif

        # enviroment sound
        NumSound: "RwInt32" = None
        fread(NumSound, len(RwInt32), 1, pFile)

        for i in range(0, NumSound):
            Pos: "RwV3d" = None
            Vol: "RwReal" = None
            RwReal RadiusMin, RadiusMax
            NameSound = [0,]

            fread(NameSound, len(RwChar) * 32, 1, pFile)
            fread(Vol, len(RwReal), 1, pFile)
            fread(RadiusMin, len(RwReal), 1, pFile)
            fread(RadiusMax, len(RwReal), 1, pFile)
            fread(Pos, len(RwV3d), 1, pFile)

            PLEntityCreateParam.pPos = Pos

            pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_SOUND, "NULL", PLEntityCreateParam)
            DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

            CNtlPLSound(pNtlPLEntity).GetVolume() = Vol
            CNtlPLSound(pNtlPLEntity).GetRadius(True) = RadiusMin
            CNtlPLSound(pNtlPLEntity).GetRadius(False) = RadiusMax
            CNtlPLSound(pNtlPLEntity).PlaySound(NameSound)
            pNtlWorldSector.m_vecNtlPLEntitySound.push_back(pNtlPLEntity)

        # bgm sound
        # CZ-BGM
        NumSoundBGM: "RwInt32" = None
        fread(NumSoundBGM, len(RwInt32), 1, pFile)

        for i in range(0, NumSoundBGM):
            Pos: "RwV3d" = None
            #RwReal	Vol;
            Radius: "RwReal" = None
            NameSound = [0,]

            fread(NameSound, len(RwChar) * 32, 1, pFile)
            #fread(&Vol, sizeof(RwReal), 1, pFile);
            fread(Radius, len(RwReal), 1, pFile)
            fread(Pos, len(RwV3d), 1, pFile)

            PLEntityCreateParam.pPos = Pos

            pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_SOUND_BGM, "NULL", PLEntityCreateParam)
            DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

            #static_cast<CNtlPLSoundBGM*>(pNtlPLEntity)->GetVolume() = Vol;
            CNtlPLSoundBGM(pNtlPLEntity).GetRadius() = Radius
            CNtlPLSoundBGM(pNtlPLEntity).PlaySound(NameSound)
            pNtlWorldSector.m_vecNtlPLEntitySoundBGM.push_back(pNtlPLEntity)

        # soft edged spot light
        # 		RwV3d		SSPos;
        # 		RwV3d		SSRot;
        # 		RwInt32		SSNum = 0;
        # 		RwRGBAReal	SSClr;
        # 		RwReal		SSAng, SSRad;
        #
        # 		fread(&SSNum, sizeof(RwInt32), 1, pFile);
        #
        # 		for(int i = 0; i < SSNum; ++i)
        # 		{
        # 			fread(&SSPos, sizeof(RwV3d), 1, pFile);
        # 			fread(&SSRot, sizeof(RwV3d), 1, pFile);
        # 			fread(&SSClr, sizeof(RwRGBAReal), 1, pFile);
        # 			fread(&SSAng, sizeof(RwReal), 1, pFile);
        # 			fread(&SSRad, sizeof(RwReal), 1, pFile);
        #
        # 			SPLEntityCreateParam CreateParam;
        # 			CreateParam.pPos = &SSPos;
        #
        # 			CNtlPLEntity* pNtlPLEntity = GetSceneManager()->CreateEntity(PLENTITY_SPOT_LIGHT, NTL_PLEN_SPOT_LIGHT, &CreateParam);
        # 			DBO_ASSERT(pNtlPLEntity, "Entity create failed.");
        #
        # 			CNtlPLSpot* pSpotEntity = static_cast<CNtlPLSpot*>(pNtlPLEntity);
        #
        # 			pSpotEntity->SetColor(SSClr);
        # 			pSpotEntity->SetAngle(SSAng);
        # 			pSpotEntity->SetRadius(SSRad);
        # 			pSpotEntity->SetPosition(&SSPos);
        # 			pSpotEntity->SetRotate(SSRot.x, SSRot.y, SSRot.z);
        #
        # 			pNtlWorldSector->m_vecNtlPLEntitySS.push_back(pNtlPLEntity);
        # 		}

        # light object soft spot
        # 		RwInt32 iSSLightObjectNum;
        # 		fread(&iSSLightObjectNum, sizeof(RwInt32), 1, pFile);
        #
        # 		for (int i = 0; i < iSSLightObjectNum; ++i)
        # 		{
        # 			SPLLightObjectCreateParam CreateParam;
        # 			CreateParam.rpLightType = rpLIGHTSPOTSOFT;
        # 			CreateParam.bRealLight	= TRUE;
        #
        # 			RwV3d vPos;
        # 			fread(&vPos, sizeof(RwV3d), 1, pFile);
        # 			CreateParam.pPos = &vPos;
        #
        # 			fread(&CreateParam.vRotate, sizeof(RwV3d), 1, pFile);
        # 			fread(&CreateParam.rgbafColor, sizeof(RwRGBAReal), 1, pFile);
        # 			fread(&CreateParam.fAngle, sizeof(RwReal), 1, pFile);
        # 			fread(&CreateParam.fRadius, sizeof(RwReal), 1, pFile);
        #
        # 			CNtlPLLightObject* pNtlPLLightObject = static_cast<CNtlPLLightObject*>(GetSceneManager()->CreateEntity(PLENTITY_LIGHT_OBJECT, "NULL", &CreateParam));
        # 			DBO_ASSERT(pNtlPLLightObject, "Entity create failed.");
        #
        # 			pNtlWorldSector->m_vecNtlPLEntityLightObject.push_back(pNtlPLLightObject);
        # 		}

        # Sector Cull
        fread(pNtlWorldSector.m_IsCulled, len(RwBool), 1, pFile)

        # Tile Transparency
        fread(pNtlWorldSector.m_IsTileTransparency, len(RwBool), 1, pFile)

        # Shoreline
        IsThereShoreLine: "RwBool" = None
        fread(IsThereShoreLine, len(RwBool), 1, pFile)
        if IsThereShoreLine:
            PLEntityCreateParam: "SPLEntityCreateParam" = None
            Pos: "RwV3d" = None

            Pos.x = pNtlWorldSector.DatumPoint.x
            Pos.y = pNtlWorldSector.DatumPoint.y
            Pos.z = pNtlWorldSector.DatumPoint.z
            PLEntityCreateParam.pPos = Pos

            pNtlWorldSector.m_pNtlPLEntityShoreLine = CNtlPLShoreLine(GetSceneManager().CreateEntity(PLENTITY_SHORELINE, NTL_PLEN_SHORELINE, PLEntityCreateParam))
            DBO_ASSERT(pNtlWorldSector.m_pNtlPLEntityShoreLine, "Entity create failed.")

            CNtlPLShoreLine(pNtlWorldSector.m_pNtlPLEntityShoreLine).LoadFromFile(pFile)

        # Decals
        pNtlPLWorldDecal: "CNtlPLWorldDecal" = None
        EntityNum: "RwInt32" = None
        DecalPropParam: "sDECAL_PROP_PARAM" = None
        CreateParam: "SPLDecalCreateParam" = None

        fread(EntityNum, len(RwInt32), 1, pFile)

        for i in range(0, EntityNum):
            CNtlPLWorldDecal.Load(DecalPropParam, pFile)

            CreateParam.pTexName = DecalPropParam._TexName
            CreateParam.pTexPath = ".\\Texture\\NtlWe\\Decal\\"

            Width = DecalPropParam._SizeX
            Height = DecalPropParam._SizeZ
            if Width > Height:
                CreateParam.fIntersectionRadius = Width
            else:
                CreateParam.fIntersectionRadius = Height

            CreateParam.vSize.x = DecalPropParam._SizeX
            CreateParam.vSize.z = DecalPropParam._SizeZ

            CreateParam.fScale = DecalPropParam._TexScale
            CreateParam.fVisibleSquaredDist = DecalPropParam._VisibilityDist

            CurTexName = DecalPropParam._TexName
            string W_Prefix("w_")
            string C_Prefix("c_")

            if -1 == CurTexName.find_first_of(W_Prefix) and -1 == CurTexName.find_first_of(C_Prefix):
                DBO_TRACE(False, "Decal textures should've got prefix; w_, c_")
            else:
                IdxWPrefix = CurTexName.find_first_of(W_Prefix)
                IdxCPrefix = CurTexName.find_first_of(C_Prefix)

                if not IdxWPrefix:
                    CreateParam.rwWrapType = rwTEXTUREADDRESSWRAP
                elif not IdxCPrefix:
                    CreateParam.rwWrapType = rwTEXTUREADDRESSCLAMP
                else:
                    DBO_TRACE(False, "Decal textures should've got prefix; w_, c_")

            if DecalPropParam._DecalMode == 0:
                CreateParam.nFlagEffect = E_FLAG_DECAL_RENDER_WORLD
            elif DecalPropParam._DecalMode == 1:
                CreateParam.nFlagEffect = E_FLAG_DECAL_RENDER_OBJECT
            elif DecalPropParam._DecalMode == 2:
                CreateParam.nFlagEffect = E_FLAG_DECAL_RENDER_WORLD | E_FLAG_DECAL_RENDER_OBJECT
            elif DecalPropParam._DecalMode == 3:
                CreateParam.nFlagEffect = E_FLAG_DECAL_RENDER_OBJECT | E_FLAG_DECAL_WATER

            CreateParam.eDecalType = DECAL_TERRAIN

            pNtlPLWorldDecal = CNtlPLWorldDecal(GetSceneManager().CreateEntity(PLENTITY_DECAL, "NULL", CreateParam))
            DBO_ASSERT(pNtlPLWorldDecal, "Entity create failed.")

            pNtlWorldSector.InsertIn2World(pNtlPLWorldDecal, 4)

            pNtlPLWorldDecal.SetRotate(DecalPropParam._TexAngle)
            pNtlPLWorldDecal.SetColor(DecalPropParam._RGBA.red, DecalPropParam._RGBA.green, DecalPropParam._RGBA.blue)
            pNtlPLWorldDecal.SetAlpha(DecalPropParam._RGBA.alpha)
            pNtlPLWorldDecal.SetAlphaBlend(True, rwBLENDSRCALPHA, rwBLENDINVSRCALPHA)
            pNtlPLWorldDecal.SetPosition(DecalPropParam._Pos)
            pNtlPLWorldDecal.SetName(DecalPropParam._TexName)

            if DecalPropParam._UVAniCheck:
                if DecalPropParam._UVAniPatternIdx == 0:
                    EmitterUVAnim: "SNtlPrtStdEmitterPrtUVAnim" = None
                    EmitterUVAnim.vDir.x = 0.0
                    EmitterUVAnim.vDir.y = 0.0
                    EmitterUVAnim.vDir.z = 1.0
                    EmitterUVAnim.fVelocity = DecalPropParam._UVAniSpeed
                    EmitterUVAnim.fMaxOffset = 0.0
                    pNtlPLWorldDecal.SetUVAnimAction(EmitterUVAnim)
                elif DecalPropParam._UVAniPatternIdx == 1:
                    EmitterUVAnim: "SNtlPrtStdEmitterPrtUVAnim" = None
                    EmitterUVAnim.vDir.x = 0.0
                    EmitterUVAnim.vDir.y = 0.0
                    EmitterUVAnim.vDir.z = 1.0
                    EmitterUVAnim.fVelocity = DecalPropParam._UVAniSpeed
                    EmitterUVAnim.fMaxOffset = DecalPropParam._UVAniOffset
                    pNtlPLWorldDecal.SetUVAnimAction(EmitterUVAnim)
                elif DecalPropParam._UVAniPatternIdx == 2:
                    pNtlPLWorldDecal.Set2DRoateAction(DecalPropParam._UVAniOffset, DecalPropParam._UVAniSpeed)
                elif DecalPropParam._UVAniPatternIdx == 3:
                    pNtlPLWorldDecal.SetSizeAction(DecalPropParam._TexScale, DecalPropParam._UVAniOffset, DecalPropParam._UVAniSpeed)

        # plant
        iPlantSetNum: "RwInt32" = None
        fread(iPlantSetNum, len(RwInt32), 1, pFile)
        for i in range(0, iPlantSetNum):
            pPlantSet = NTL_NEW sSECTOR_PLANT_SET_ATTR
            iPlantObjNum: "RwInt32" = None

            fread(pPlantSet.iSetIdx, len(RwInt32), 1, pFile)  # Set Index
            fread(iPlantObjNum, len(RwInt32), 1, pFile)  # Obj Num

            for j in range(0, iPlantObjNum):
                pPlantObj = NTL_NEW sSECTOR_PLANT_SET_ATTR.sSECTOR_PLANT_OBJ_ATTR

                fread(pPlantObj.iTileIdx, len(RwInt32), 1, pFile)  # Tile Index

                pPlantSet.vecPlantObj.push_back(pPlantObj)
            pNtlWorldSector.m_vecPlantSet.push_back(pPlantSet)

        # world light sphere
        iWLSphereNum: "RwInt32" = None
        fread(iWLSphereNum, len(RwInt32), 1, pFile)

        for i in range(0, iWLSphereNum):
            vPos: "RwV3d" = None
            clr: "RwRGBA" = None
            fRadius: "RwReal" = None
            eType = EPLWORLDLIGHT_SPHERE

            fread(vPos, len(RwV3d), 1, pFile)
            fread(clr, len(RwRGBA), 1, pFile)
            fread(fRadius, len(RwReal), 1, pFile)

            CreateParam: "SPLWorldLightCreateParam_Sphere" = None
            CreateParam.pPos = vPos
            CreateParam._pUserData = eType
            CreateParam.uiRed = clr.red
            CreateParam.uiGreen = clr.green
            CreateParam.uiBlue = clr.blue
            CreateParam.fRadius = fRadius

            pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_WORLD_LIGHT, "NULL", CreateParam)
            DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

            pNtlWorldSector.m_vecNtlPLEntityWorldLight_Sphere.push_back(pNtlPLEntity)

        # world light box
        iWLBoxNum: "RwInt32" = None
        fread(iWLBoxNum, len(RwInt32), 1, pFile)

        for i in range(0, iWLBoxNum):
            vPos: "RwV3d" = None
            clr: "RwRGBA" = None
            vRot: "RwV3d" = None
            vScale: "RwV3d" = None
            eType = EPLWORLDLIGHT_BOX

            fread(vPos, len(RwV3d), 1, pFile)
            fread(clr, len(RwRGBA), 1, pFile)
            fread(vRot, len(RwV3d), 1, pFile)
            fread(vScale, len(RwV3d), 1, pFile)

            CreateParam: "SPLWorldLightCreateParam_Box" = None
            CreateParam.pPos = vPos
            CreateParam._pUserData = eType
            CreateParam.uiRed = clr.red
            CreateParam.uiGreen = clr.green
            CreateParam.uiBlue = clr.blue
            CreateParam.vScale = vScale
            CreateParam.vRotate = vRot

            pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_WORLD_LIGHT, "NULL", CreateParam)
            DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

            pNtlWorldSector.m_vecNtlPLEntityWorldLight_Box.push_back(pNtlPLEntity)

        # occluder
        iOccluderQuadNum: "RwInt32" = None
        fread(iOccluderQuadNum, len(RwInt32), 1, pFile)

        for i in range(0, iOccluderQuadNum):
            eFuncFlag: "RwUInt32" = None
            vPos: "RwV3d" = None
            iPlaneType: "RwInt32" = None
            vVertex: "RwV3d" = None
            eType = EPLOCCLUDER_QUAD
            acTemp = [None] * 128  # was RwChar[128]

            fread(eFuncFlag, len(RwUInt32), 1, pFile)

            # #ifndef dNTL_WORLD_TOOL_MODE
            if eFuncFlag & EPLOCCLUDER_FUNC_PVS:
                fseek(pFile, len(RwV3d), SEEK_CUR)
                fseek(pFile, len(RwInt32), SEEK_CUR)
                fseek(pFile, len(RwV3d), SEEK_CUR)
                fseek(pFile, len(RwV3d), SEEK_CUR)
                fseek(pFile, len(RwV3d), SEEK_CUR)
                fseek(pFile, len(RwV3d), SEEK_CUR)

                continue
            # #endif
            fread(vPos, len(RwV3d), 1, pFile)
            fread(iPlaneType, len(RwInt32), 1, pFile)
            fread(acTemp, len(RwChar) * 128, 1, pFile)

            CreateParam: "SPLEntityCreateParam" = None
            CreateParam.pPos = vPos
            CreateParam._pUserData = eType

            pNtlPLOccluder = CNtlPLOccluder_Quad(GetSceneManager().CreateEntity(PLENTITY_OCCLUDER, "NULL", CreateParam))
            DBO_ASSERT(pNtlPLOccluder, "Entity create failed.")

            for j in range(0, 4):
                fread(vVertex, len(RwV3d), 1, pFile)
                pNtlPLOccluder.SetVertexOriginal(j, vVertex)

            pNtlPLOccluder.SetOccluderFuncFlag(eFuncFlag)
            pNtlPLOccluder.SetOccluderPlaneType(iPlaneType)
            pNtlPLOccluder.SetTriggerName(acTemp)
            pNtlPLOccluder.CalcBoundingSphere()
            pNtlWorldSector.m_vecNtlPLEntityOccluder_Quad.push_back(pNtlPLOccluder)
        # #ifdef dNTL_WORLD_TOOL_MODE
        CNtlPLOccluder_Quad.LoadSwapFile(pNtlWorldSector.DatumPoint.x, pNtlWorldSector.DatumPoint.y, pNtlWorldSector.DatumPoint.z)
        # #endif

        # heat haze
        iHeatHazeNum: "RwInt32" = None
        fread(iHeatHazeNum, len(RwInt32), 1, pFile)

        for i in range(0, iHeatHazeNum):
            CreateParam: "SPLEntityCreateParam" = None
            CreateParam.pPos = None

            pNtlPLHeatHaze = CNtlPLHeatHazeObject(GetSceneManager().CreateEntity(PLENTITY_HEATHAZE, "NULL", CreateParam))
            DBO_ASSERT(pNtlPLHeatHaze, "Entity create failed.")

            vVertex: "RwV3d" = None
            for j in range(0, 4):
                fread(vVertex, len(RwV3d), 1, pFile)
                pNtlPLHeatHaze.SetVertex(j, vVertex)

            fDistance: "RwReal" = None
            fread(fDistance, len(RwReal), 1, pFile)
            pNtlPLHeatHaze.SetDistance(fDistance)

            fread(pNtlPLHeatHaze.HeatHazeData(), len(sNTL_HEATHAZE), 1, pFile)
            pNtlPLHeatHaze.CalcBoundingSphere()

            pNtlWorldSector.m_vecNtlPLEntityHeatHaze.push_back(pNtlPLHeatHaze)
        # #ifdef dNTL_WORLD_TOOL_MODE
        CNtlPLHeatHazeObject.LoadSwapFile(pNtlWorldSector.DatumPoint.x, pNtlWorldSector.DatumPoint.y, pNtlWorldSector.DatumPoint.z)
        # #endif

        # light object
        iLightObjectNum: "RwInt32" = None
        fread(iLightObjectNum, len(RwInt32), 1, pFile)

        for i in range(0, iLightObjectNum):
            CreateParam: "SPLLightObjectCreateParam" = None

            fread(CreateParam.rpLightType, len(RpLightType), 1, pFile)
            fread(CreateParam.bRealLight, len(RwBool), 1, pFile)

            vPos: "RwV3d" = None
            fread(vPos, len(RwV3d), 1, pFile)
            CreateParam.pPos = vPos

            fread(CreateParam.vRotate, len(RwV3d), 1, pFile)
            fread(CreateParam.rgbafColor, len(RwRGBAReal), 1, pFile)
            fread(CreateParam.fRadius, len(RwReal), 1, pFile)
            fread(CreateParam.fAngle, len(RwReal), 1, pFile)

            # CZ-LO
            #CreateParam.bDecal		= FALSE;
            #CreateParam.bWorldLight = FALSE;
            fread(CreateParam.bDecal, len(RwBool), 1, pFile)
            fread(CreateParam.bWorldLight, len(RwBool), 1, pFile)

            pNtlPLLightObject = CNtlPLLightObject(GetSceneManager().CreateEntity(PLENTITY_LIGHT_OBJECT, "NULL", CreateParam))
            DBO_ASSERT(pNtlPLLightObject, "Entity create failed.")

            pNtlWorldSector.m_vecNtlPLEntityLightObject.push_back(pNtlPLLightObject)

        # dojo
        iDojoNum: "RwInt32" = None
        fread(iDojoNum, len(RwInt32), 1, pFile)
        for i in range(0, iDojoNum):
            CreateParam: "SPLDojoCreateParam" = None
            vScale: "RwV3d" = None
            vRot: "RwV3d" = None
            vPos: "RwV3d" = None

            fread(vScale, len(RwV3d), 1, pFile)
            fread(vRot, len(RwV3d), 1, pFile)
            fread(vPos, len(RwV3d), 1, pFile)

            CreateParam.pPos = vPos

            fread(CreateParam.iDojoID, len(RwInt32), 1, pFile)
            fread(CreateParam.fFadeInTime, len(RwReal), 1, pFile)
            fread(CreateParam.fFadeOutTime, len(RwReal), 1, pFile)

            for i in range(0, dPL_DOJO_MAX_LEVEL):
                fread(CreateParam.acObjectName[i], len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, pFile)
                fread(CreateParam.acEffectNameUp[i], len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, pFile)
                fread(CreateParam.acEffectNameDown[i], len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, pFile)

            pNtlPLDojo = CNtlPLDojo(GetSceneManager().CreateEntity(PLENTITY_DOJO, "NULL", CreateParam))
            DBO_ASSERT(pNtlPLDojo, "Entity create failed.")

            pNtlPLDojo.SetPosition(vPos)
            pNtlPLDojo.SetRotate(vRot.x, vRot.y, vRot.z)
            pNtlPLDojo.SetScaleVector(vScale)

            pNtlWorldSector.m_vecNtlPLEntityDojo.push_back(pNtlPLDojo)

    SPos.x = pNtlWorldSector.m_pWorldSector.boundingBox.inf.x
    SPos.y = pNtlWorldSector.m_pWorldSector.boundingBox.inf.z
    EPos.x = pNtlWorldSector.m_pWorldSector.boundingBox.sup.x
    EPos.y = pNtlWorldSector.m_pWorldSector.boundingBox.sup.z

    # 4 lod indexing
    NPosSXBy0 = (EPos.x + dGET_WORLD_PARAM().WorldSizeHalf)
    NPosEXBy0 = (SPos.x + dGET_WORLD_PARAM().WorldSizeHalf)

    while True:  # was: for(int i = (RwInt32)SPos.y; i <= (RwInt32)EPos.y; i += dGET_WORLD_PARAM()->WorldSectorTileSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(int j = NPosSXBy0; j >= NPosEXBy0; j -= dGET_WORLD_PARAM()->WorldSectorTileSize)  TODO(snake): figure out what this loop does
            m = ((pVList.z - SPos.y) / dGET_WORLD_PARAM().WorldSectorTileSize)
            n = ((pVList.x - SPos.x) / dGET_WORLD_PARAM().WorldSectorTileSize)
            pTexCoord.u = NtlCommonTexCoord[n + m * dGET_WORLD_PARAM().WorldSectorVertNum].u
            pTexCoord.v = NtlCommonTexCoord[n + m * dGET_WORLD_PARAM().WorldSectorVertNum].v

            pPrelights += 1
            pVList += 1
            pTexCoord += 1

    for i in range(0, dGET_WORLD_PARAM().WorldSectorTileNum):
        for j in range(0, dGET_WORLD_PARAM().WorldSectorTileNum):
            CurPtIndices[0] = j + (i * dGET_WORLD_PARAM().WorldSectorVertNum)
            CurPtIndices[1] = CurPtIndices[0] + 1
            CurPtIndices[3] = CurPtIndices[0] + dGET_WORLD_PARAM().WorldSectorVertNum
            CurPtIndices[2] = CurPtIndices[3] + 1

            RpGeometryTriangleSetVertexIndices(pGeometry, pTList, CurPtIndices[0], CurPtIndices[2], CurPtIndices[3])
            RpGeometryTriangleSetMaterial(pGeometry, pTList += 1, pMaterial)
            RpGeometryTriangleSetVertexIndices(pGeometry, pTList, CurPtIndices[2], CurPtIndices[0], CurPtIndices[1])
            RpGeometryTriangleSetMaterial(pGeometry, pTList += 1, pMaterial)

    RpMorphTargetCalcBoundingSphere(pMorphTarget, BoundingSphere)
    RpMorphTargetSetBoundingSphere(pMorphTarget, BoundingSphere)

    RpGeometryUnlock(pGeometry)

    pNtlWorldSector.m_pAtomic = RpAtomicCreate()

    RpAtomicSetPipeline(pNtlWorldSector.m_pAtomic, D3D9NtlWorldSectorAtomicPipeline)
    RpAtomicSetFrame(pNtlWorldSector.m_pAtomic, dNTL_WORLD_SECTOR_LOCAL(RpWorldSectorGetWorld(pNtlWorldSector.m_pWorldSector), pParentFrame))
    RpAtomicSetGeometry(pNtlWorldSector.m_pAtomic, pGeometry, 0)

    RpGeometryDestroy(pGeometry)
    RpMaterialDestroy(pMaterial)

    # Plant Load
    GetSceneManager().GetPlant().OnLoad(pNtlWorldSector)

    # occluder Setting
    pNtlWorldSector.CreateOccluderProxy(1.0, 1)

    NTL_RETURN(True)

def _RpNtlWorldSectorGeometryDeleteWithoutSwapFileSaving(pNtlWorldSector) -> "RwBool":
    NTL_FUNCTION("_RpNtlWorldSectorGeometryDeleteWithoutSwapFileSaving")

    # 	sNtlWorldSector *pNtlSector = dNTL_WORLD_LOCAL(pNtlWorldSector->m_pWorldSector, pNtlSector);
    #
    # 	if(pNtlSector)
    # 	{
    # 		pNtlWorldSector->MaterialDestructor(FALSE);
    # 		RwFreeListFree(dNTL_WORLD_GLOBAL(pSectorFreelist), dNTL_WORLD_LOCAL(pNtlWorldSector->m_pWorldSector, pNtlSector));
    # 		dNTL_WORLD_LOCAL(pNtlWorldSector->m_pWorldSector, pNtlSector) = NULL;
    # 	}

    # 占싸듸옙占쏙옙
    match GetSceneManager().GetActiveWorldType():
        case AW_HEGITHFIELD:
            pNtlSector = dNTL_WORLD_LOCAL(pNtlWorldSector.m_pWorldSector, pNtlSector)
            if pNtlSector:
                pNtlWorldSector.MaterialDestructor(False)
                RwFreeListFree(dNTL_WORLD_GLOBAL(pSectorFreelist), pNtlSector)
                dNTL_WORLD_LOCAL(pNtlWorldSector.m_pWorldSector, pNtlSector) = None
        break
        case AW_RWWORLD:
            pNtlWorldSector.MaterialDestructor(False)
        break


    NTL_RETURN(True)

def _RpNtlWorldSectorGeometryDelete(pNtlWorldSector) -> "RwBool":
    NTL_FUNCTION("_RpNtlWorldSectorGeometryDelete")

    # 	RwInt32 level = 0;
    # 	sNtlWorldSector *pNtlSector = dNTL_WORLD_LOCAL(pNtlWorldSector->m_pWorldSector, pNtlSector);
    #
    # 	if(pNtlSector)
    # 	{
    # 		pNtlWorldSector->MaterialDestructor();
    # 		RwFreeListFree(dNTL_WORLD_GLOBAL(pSectorFreelist), dNTL_WORLD_LOCAL(pNtlWorldSector->m_pWorldSector, pNtlSector));
    # 		dNTL_WORLD_LOCAL(pNtlWorldSector->m_pWorldSector, pNtlSector) = NULL;
    # 	}

    # 占싸듸옙占쏙옙
    match GetSceneManager().GetActiveWorldType():
        case AW_HEGITHFIELD:
            pNtlSector = dNTL_WORLD_LOCAL(pNtlWorldSector.m_pWorldSector, pNtlSector)
            if pNtlSector:
                pNtlWorldSector.MaterialDestructor()
                RwFreeListFree(dNTL_WORLD_GLOBAL(pSectorFreelist), pNtlSector)
                dNTL_WORLD_LOCAL(pNtlWorldSector.m_pWorldSector, pNtlSector) = None
        break
        case AW_RWWORLD:
            pNtlWorldSector.MaterialDestructor()


    NTL_RETURN(True)

# #ifdef dNTL_WORLD_TOOL_MODE

def _RpNtlWorldSectorGeometryCreate(pNtlWorldSector) -> "RwBool":
    pGeometry: "RpGeometry" = None
    pMaterial: "RpMaterial" = None
    SurfProp: "RwSurfaceProperties" = None
    pMorphTarget: "RpMorphTarget" = None
    BoundingSphere: "RwSphere" = None
    pTexCoord: "RwTexCoords" = None
    pVList: "RwV3d" = None
    pTList: "RpTriangle" = None
    RwV2d SPos, EPos
    CurPtIndices = [None] * 4  # was RwInt16[4]
    pPrelights: "RwRGBA" = None
    RwInt32 m, n
    pDCPalette = pNtlWorldSector.m_pClrDiffusePalette

    # get sector pointer
    pNtlSector = dNTL_WORLD_LOCAL(pNtlWorldSector.m_pWorldSector, pNtlSector)

    # create geometry
    pGeometry = RpGeometryCreate(dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum, dGET_WORLD_PARAM().WorldSectorPolyNum, rpGEOMETRYPOSITIONS | rpGEOMETRYPRELIT | rpGEOMETRYTEXTURED)

    pPrelights = RpGeometryGetPreLightColors(pGeometry)

    # There's only one morph target, with index 0...
    pMorphTarget = RpGeometryGetMorphTarget(pGeometry, 0)

    # must be added 2 make a rw mesh
    pMaterial = RpMaterialCreate()
    SurfProp.ambient = 1.0
    SurfProp.diffuse = 1.0
    SurfProp.specular = 1.0
    RpMaterialSetSurfaceProperties(pMaterial, SurfProp)

    _RpNtlWorldSectorMaterialExtensionCreate(pNtlSector, pMaterial)

    # create vertices & indices
    pVList = RpMorphTargetGetVertices(pMorphTarget)
    pTList = RpGeometryGetTriangles(pGeometry)
    pTexCoord = RpGeometryGetVertexTexCoords(pGeometry, rwTEXTURECOORDINATEINDEX0)

    SPos.x = pNtlWorldSector.m_pWorldSector.boundingBox.inf.x
    SPos.y = pNtlWorldSector.m_pWorldSector.boundingBox.inf.z
    EPos.x = pNtlWorldSector.m_pWorldSector.boundingBox.sup.x
    EPos.y = pNtlWorldSector.m_pWorldSector.boundingBox.sup.z

    # open default heightfield by 24bits raw file
    Result = [0,]
    strcpy_s(Result, dGET_WORLD_PARAM().CurWorkingFolderName)
    strcat_s(Result, NTL_MAX_DIR_PATH, "\\Tool\\SABER\\Texture\\Heightfield\\")
    strcat_s(Result, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldRAW)
    strcat_s(Result, NTL_MAX_DIR_PATH, ".raw")

    pFileNtlWorldHF: "FILE" = None
    .fopen_s(pFileNtlWorldHF, Result, "rb")

    DBO_ASSERT(pFileNtlWorldHF, "file open failed. (" << Result << ")")

    # 4 lod indexing
    NPosSXBy0 = (EPos.x + dGET_WORLD_PARAM().WorldSizeHalf)
    NPosEXBy0 = (SPos.x + dGET_WORLD_PARAM().WorldSizeHalf)
    CurRealPt: "RwInt32" = None

    # 占쏙옙占식억옙 占싼댐옙 占쏙옙占쏙옙占쏙옙 틀占쏙옙占쏙옙
    while True:  # was: for(int i = (RwInt32)SPos.y; i <= (RwInt32)EPos.y; i += dGET_WORLD_PARAM()->WorldSectorTileSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(int j = NPosSXBy0; j >= NPosEXBy0; j -= dGET_WORLD_PARAM()->WorldSectorTileSize)  TODO(snake): figure out what this loop does
            CurRealPt = (j - dGET_WORLD_PARAM().WorldSizeHalf)

            pVList.x = CurRealPt
            pVList.z = i

            dGET_WORLD_SLMGR().SetVert(*pPrelights, pDCPalette, None, pVList.x, pVList.z, pFileNtlWorldHF)

            if pFileNtlWorldHF:
                pVList.y = _RpNtlWorldHFLoadFromFile(pFileNtlWorldHF, pVList.x, pVList.z)
            else:
                pVList.y = 0.0

            m = ((pVList.z - SPos.y) / dGET_WORLD_PARAM().WorldSectorTileSize)
            n = ((pVList.x - SPos.x) / dGET_WORLD_PARAM().WorldSectorTileSize)
            pTexCoord.u = NtlCommonTexCoord[n + m * dGET_WORLD_PARAM().WorldSectorVertNum].u
            pTexCoord.v = NtlCommonTexCoord[n + m * dGET_WORLD_PARAM().WorldSectorVertNum].v

            pDCPalette += 1
            pPrelights += 1
            pVList += 1
            pTexCoord += 1

    if pFileNtlWorldHF:
        fclose(pFileNtlWorldHF)

    #
    # <3>--<1>
    #  |  / |
    #  | /  |
    # <2>--<0>
    #

    #
    # <3>--<2>
    #  |  / |
    #  | /  |
    # <0>--<1>
    #

    for i in range(0, dGET_WORLD_PARAM().WorldSectorTileNum):
        for j in range(0, dGET_WORLD_PARAM().WorldSectorTileNum):
            CurPtIndices[0] = j + (i * dGET_WORLD_PARAM().WorldSectorVertNum)
            CurPtIndices[1] = CurPtIndices[0] + 1
            CurPtIndices[3] = CurPtIndices[0] + dGET_WORLD_PARAM().WorldSectorVertNum
            CurPtIndices[2] = CurPtIndices[3] + 1

            RpGeometryTriangleSetVertexIndices(pGeometry, pTList, CurPtIndices[0], CurPtIndices[2], CurPtIndices[3])
            RpGeometryTriangleSetMaterial(pGeometry, pTList += 1, pMaterial)

            RpGeometryTriangleSetVertexIndices(pGeometry, pTList, CurPtIndices[2], CurPtIndices[0], CurPtIndices[1])
            RpGeometryTriangleSetMaterial(pGeometry, pTList += 1, pMaterial)

    # Calculate a bounding sphere for the atomic
    RpMorphTargetCalcBoundingSphere(pMorphTarget, BoundingSphere)
    RpMorphTargetSetBoundingSphere(pMorphTarget, BoundingSphere)

    RpGeometryUnlock(pGeometry)

    # Create an atomic from this geometry
    pNtlWorldSector.m_pAtomic = RpAtomicCreate()

    # change pipeline
    RpAtomicSetPipeline(pNtlWorldSector.m_pAtomic, D3D9NtlWorldSectorAtomicPipeline)

    # set frame and geometry
    RpAtomicSetFrame(pNtlWorldSector.m_pAtomic, dNTL_WORLD_SECTOR_LOCAL(RpWorldSectorGetWorld(pNtlWorldSector.m_pWorldSector), pParentFrame))
    RpAtomicSetGeometry(pNtlWorldSector.m_pAtomic, pGeometry, 0)

    # Remove all local references to ref-counted objects
    RpGeometryDestroy(pGeometry)
    RpMaterialDestroy(pMaterial)

    return True

# #endif

def _RpNtlWorldSectorUpdateTexLyr(CurFieldTexInfo, pNtlWorldSector, IdxLyr, IdxMenu) -> "RwBool":
    match IdxMenu:
        case 0:
            if not IdxLyr:
                RwTextureDestroy(pNtlWorldSector.m_pTextureBase)
                pNtlWorldSector.m_pTextureBase = None
                pNtlWorldSector.m_pTextureBase = CNtlPLResourceManager.GetInstance().LoadTexture(CurFieldTexInfo.BLT.StrName, dGET_WORLD_PARAM().CurDefaultTexPath)
                DBO_ASSERT(pNtlWorldSector.m_pTextureBase, "Texture load failed.")

                _RpNtlWorldSectorUpdateTexMat(CurFieldTexInfo, pNtlWorldSector, -1)
            else:
                IdxDTL = IdxLyr - 1

                if pNtlWorldSector.m_pTextureSplat[IdxDTL]:
                    RwTextureDestroy(pNtlWorldSector.m_pTextureSplat[IdxDTL])
                    pNtlWorldSector.m_pTextureSplat[IdxDTL] = None
                if pNtlWorldSector.m_pTextureAlpha[IdxDTL]:
                    RwTextureDestroy(pNtlWorldSector.m_pTextureAlpha[IdxDTL])
                    pNtlWorldSector.m_pTextureAlpha[IdxDTL] = None

                pNtlWorldSector.m_pTextureSplat[IdxDTL] = CNtlPLResourceManager.GetInstance().LoadTexture(CurFieldTexInfo.DLT[IdxDTL].StrName, dGET_WORLD_PARAM().CurDefaultTexPath)
                DBO_ASSERT(pNtlWorldSector.m_pTextureSplat[IdxDTL], "Texture load failed.")

                _RpNtlWorldSectorUpdateTexMat(CurFieldTexInfo, pNtlWorldSector, IdxDTL)
        break

        case 1:
            if not IdxLyr:
                RwTextureDestroy(pNtlWorldSector.m_pTextureBase)
                pNtlWorldSector.m_pTextureBase = None
                pNtlWorldSector.m_pTextureBase = CNtlPLResourceManager.GetInstance().LoadTexture("NTL", dGET_WORLD_PARAM().CurDefaultTexPath)
                DBO_ASSERT(pNtlWorldSector.m_pTextureBase, "Texture load failed.")
            else:
                IdxDTL = IdxLyr - 1

                RwTextureDestroy(pNtlWorldSector.m_pTextureSplat[IdxDTL])
                pNtlWorldSector.m_pTextureSplat[IdxDTL] = None
        break

        case 2:
            if not IdxLyr:
                RwTextureDestroy(pNtlWorldSector.m_pTextureBase)
                pNtlWorldSector.m_pTextureBase = None
                pNtlWorldSector.m_pTextureBase = CNtlPLResourceManager.GetInstance().LoadTexture(CurFieldTexInfo.BLT.StrName, dGET_WORLD_PARAM().CurDefaultTexPath)
                DBO_ASSERT(pNtlWorldSector.m_pTextureBase, "Texture load failed.")

                _RpNtlWorldSectorUpdateTexMat(CurFieldTexInfo, pNtlWorldSector, -1)
            else:
                IdxDTL = IdxLyr - 1

                if pNtlWorldSector.m_pTextureSplat[IdxDTL]:
                    RwTextureDestroy(pNtlWorldSector.m_pTextureSplat[IdxDTL]); pNtlWorldSector.m_pTextureSplat[IdxDTL] = None

                pNtlWorldSector.m_pTextureSplat[IdxDTL] = CNtlPLResourceManager.GetInstance().LoadTexture(CurFieldTexInfo.DLT[IdxDTL].StrName, dGET_WORLD_PARAM().CurDefaultTexPath)
                DBO_ASSERT(pNtlWorldSector.m_pTextureSplat[IdxDTL], "Texture load failed.")

                _RpNtlWorldSectorUpdateTexMat(CurFieldTexInfo, pNtlWorldSector, IdxDTL)
        break

    return True

def _RpNtlWorldSectorUpdateTexMat(CurFieldTexInfo, pNtlWorldSector, IdxLyr) -> "RwBool":
    # Base Layer
    if IdxLyr == -1:
        UVWrap = CurFieldTexInfo.BLT.AngTexAdd
        Temp: "D3DXMATRIXA16" = None

        D3DXMatrixIdentity(pNtlWorldSector.m_TextureMatBase[0])
        pNtlWorldSector.m_TextureMatBase[0]._11 *= UVWrap
        pNtlWorldSector.m_TextureMatBase[0]._22 *= UVWrap
        pNtlWorldSector.m_TextureMatBase[1] = pNtlWorldSector.m_TextureMatBase[0]

        Error = 0.5 * UVWrap
        D3DXMatrixTranslation(Temp, -Error, -Error, 0)
        D3DXMatrixMultiply(pNtlWorldSector.m_TextureMatBase[1], pNtlWorldSector.m_TextureMatBase[1], Temp)
        D3DXMatrixRotationZ(Temp, CurFieldTexInfo.BLT.AngTexMat)
        D3DXMatrixMultiply(pNtlWorldSector.m_TextureMatBase[1], pNtlWorldSector.m_TextureMatBase[1], Temp)
        D3DXMatrixTranslation(Temp, Error, Error, 0)
        D3DXMatrixMultiply(pNtlWorldSector.m_TextureMatBase[1], pNtlWorldSector.m_TextureMatBase[1], Temp)

        pNtlWorldSector.m_TextureMatBase[1].m[2][0] = pNtlWorldSector.m_TextureMatBase[1].m[3][0]
        pNtlWorldSector.m_TextureMatBase[1].m[2][1] = pNtlWorldSector.m_TextureMatBase[1].m[3][1]
        pNtlWorldSector.m_TextureMatBase[1].m[3][0] = 0.0
        pNtlWorldSector.m_TextureMatBase[1].m[3][1] = 0.0

        pNtlWorldSector.m_TextureMatAngBase = CurFieldTexInfo.BLT.AngTexMat
        pNtlWorldSector.m_TextureMatAddBase = CurFieldTexInfo.BLT.AngTexAdd
    else:
        UVWrap = CurFieldTexInfo.DLT[IdxLyr].AngTexAdd
        Temp: "D3DXMATRIXA16" = None

        D3DXMatrixIdentity(pNtlWorldSector.m_TextureMat[IdxLyr][0])
        pNtlWorldSector.m_TextureMat[IdxLyr][1] = pNtlWorldSector.m_TextureMat[IdxLyr][0]
        pNtlWorldSector.m_TextureMat[IdxLyr][1]._11 = UVWrap
        pNtlWorldSector.m_TextureMat[IdxLyr][1]._22 = UVWrap

        Error = 0.5 * UVWrap
        D3DXMatrixTranslation(Temp, -Error, -Error, 0)
        D3DXMatrixMultiply(pNtlWorldSector.m_TextureMat[IdxLyr][1], pNtlWorldSector.m_TextureMat[IdxLyr][1], Temp)
        D3DXMatrixRotationZ(Temp, CurFieldTexInfo.DLT[IdxLyr].AngTexMat)
        D3DXMatrixMultiply(pNtlWorldSector.m_TextureMat[IdxLyr][1], pNtlWorldSector.m_TextureMat[IdxLyr][1], Temp)
        D3DXMatrixTranslation(Temp, Error, Error, 0)
        D3DXMatrixMultiply(pNtlWorldSector.m_TextureMat[IdxLyr][1], pNtlWorldSector.m_TextureMat[IdxLyr][1], Temp)

        pNtlWorldSector.m_TextureMat[IdxLyr][1].m[2][0] = pNtlWorldSector.m_TextureMat[IdxLyr][1].m[3][0]
        pNtlWorldSector.m_TextureMat[IdxLyr][1].m[2][1] = pNtlWorldSector.m_TextureMat[IdxLyr][1].m[3][1]
        pNtlWorldSector.m_TextureMat[IdxLyr][1].m[3][0] = 0.0
        pNtlWorldSector.m_TextureMat[IdxLyr][1].m[3][1] = 0.0

        pNtlWorldSector.m_TextureMatAng[IdxLyr] = CurFieldTexInfo.DLT[IdxLyr].AngTexMat
        pNtlWorldSector.m_TextureMatAdd[IdxLyr] = CurFieldTexInfo.DLT[IdxLyr].AngTexAdd

    return True

def _RpNtlWorldSectorRender(pWorldSector) -> "RwBool":
    return True








def _RpNtlWorldSectorGeometryLoadFromFileIndoor(pNtlWorldSector, pFile) -> "RwBool":
    if pFile:
        # map obj.; ornament
        NumMapObj: "RwInt32" = None
        fread(NumMapObj, len(RwInt32), 1, pFile)

        SRT = [None] * 3  # was RwV3d[3]
        Name = [None] * 128  # was RwChar[128]
        EnableFlag: "RwBool" = None
        SID: "RwUInt32" = None
        ObjectID: "RwUInt32" = None
        VisibilityDist: "RwReal" = None
        MilePostGUID = 0

        PLEntityCreateParam: "SPLObjectCreateParam" = None
        pNtlPLEntity = None
        pNtlWorldSector.m_vecNtlPLEntityOrnament.clear()

        # #ifndef dNTL_WORLD_TOOL_MODE

        NtlEventTriDoodads: "sNTL_EVENT_TRI_DOODADS" = None

        if NumMapObj:
            NtlEventTriDoodads.FlgTriDoodads = 0
            NtlEventTriDoodads.vecDat.reserve(10)
        # #endif

        for i in range(0, NumMapObj):
            fread(Name, len(RwChar) * 128, 1, pFile)

            fread(SRT[0], len(RwV3d), 1, pFile)
            fread(SRT[1], len(RwV3d), 1, pFile)
            fread(SRT[2], len(RwV3d), 1, pFile)

            DBO_ASSERT(strlen(Name), "Sector Object Load : Name Ivalid.")

            uiObjectType = EPL_OBJECT_TYPE_OUTDOOR_OBJECT
            fread(uiObjectType, len(RwUInt32), 1, pFile)

            PLEntityCreateParam.pPos = SRT[2]
            PLEntityCreateParam.bLoadMap = dGET_WORLD_PARAM().Loading

            bLoadScheduling = CNtlPLResourceManager.GetInstance().IsLoadScheduling()
            if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
                PLEntityCreateParam.bLoadMap = True
                CNtlPLResourceManager.GetInstance().SetLoadScheduling(False)

            pNtlPLEntity = CNtlPLEntity(GetSceneManager().CreateEntity(PLENTITY_OBJECT, Name, PLEntityCreateParam))
            DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

            CNtlPLResourceManager.GetInstance().SetLoadScheduling(bLoadScheduling)

            CNtlPLObject(pNtlPLEntity).SetObjectType(uiObjectType)
            if CNtlPLObject(pNtlPLEntity).GetObjectTypePtr():
                CNtlPLObject(pNtlPLEntity).GetObjectTypePtr().LoadFromFile(pFile)

            if CNtlPLObject(pNtlPLEntity).GetPlayAnim():
                CNtlPLObject(pNtlPLEntity).SetPlayAnimTime(NtlRandomNumber(0.0, 1.0))

            # #ifdef dNTL_WORLD_TOOL_MODE
            if True:  # scoped block (python does not have those, so here is an if)
                # If current doodads visual mode is set
                #pNtlPLEntity->SetVisible(CNtlWorldObjVisionAnalyzer::GetInstance()->GetCheck(eNWOVA_DOODADS));

                # doodads visibility distance culling mode setting
                CNtlPLObject(pNtlPLEntity).SetFadeEnable(True)
            # #endif

            CNtlPLObject(pNtlPLEntity).SetScale(SRT[0])
            CNtlPLObject(pNtlPLEntity).SetRotate(SRT[1].x, SRT[1].y, SRT[1].z)
            CNtlPLObject(pNtlPLEntity).SetPosition(SRT[2])

            # serial id
            fread(SID, len(RwUInt32), 1, pFile)
            pNtlPLEntity.SetSID(SID)

            # object id
            fread(ObjectID, len(RwUInt32), 1, pFile)
            CNtlPLObject(pNtlPLEntity).SetObjectSerialID(ObjectID)

            # object name index
            ObjNameIdx: "DWORD" = None
            fread(ObjNameIdx, len(DWORD), 1, pFile)
            pNtlPLEntity.SetObjNameIdx(ObjNameIdx)

            # visibility distance
            fread(VisibilityDist, len(RwReal), 1, pFile)
            pNtlPLEntity.SetVisibleCullingDistance(VisibilityDist)

            # enable trigger
            fread(EnableFlag, len(RwBool), 1, pFile)
            if EnableFlag:
                pNtlPLEntity.SetFlags(pNtlPLEntity.GetFlags() | NTL_PLEFLAG_TRIGGER)

                # #ifndef dNTL_WORLD_TOOL_MODE
                NtlEventTriDoodads.vecDat.push_back(pNtlPLEntity)
                # #endif


            # enable selection
            fread(EnableFlag, len(RwBool), 1, pFile)
            if EnableFlag:
                pNtlPLEntity.SetFlags(pNtlPLEntity.GetFlags() | NTL_PLEFLAG_SELECTION)

            pNtlWorldSector.m_vecNtlPLEntityOrnament.push_back(pNtlPLEntity)

            # enable alterable; dynamic obj.s.
            fread(EnableFlag, len(RwBool), 1, pFile)
            if EnableFlag:
                pNtlPLEntity.SetFlags(pNtlPLEntity.GetFlags() | NTL_PLEFLAG_ALTERABLE)

            # enable portal
            fread(EnableFlag, len(RwBool), 1, pFile)
            if EnableFlag:
                pNtlPLEntity.SetFlags(pNtlPLEntity.GetFlags() | NTL_PLEFLAG_PORTAL)

            # enable path engine collision
            fread(EnableFlag, len(RwBool), 1, pFile)
            if EnableFlag:
                pNtlPLEntity.SetFlags(pNtlPLEntity.GetFlags() | NTL_PLEFLAG_PECOLLISION)

            # enable shadow prop
            fread(EnableFlag, len(RwBool), 1, pFile)
            if EnableFlag:
                pNtlPLEntity.SetFlags(pNtlPLEntity.GetFlags() | NTL_PLEFLAG_SHADOW_PROP)

            # object PS map
            CNtlPLObject(pNtlPLEntity).LoadPSMap(pFile)

            if not GetNtlResourceManager().IsLoadScheduling():
                CNtlPLObject(pNtlPLEntity).SetAtomicPSMap()

            # milepost GUID
            fread(EnableFlag, len(RwBool), 1, pFile)
            if EnableFlag:
                fread(MilePostGUID, len(RwUInt32), 1, pFile)
                CNtlPLObject(pNtlPLEntity).SetMilepostID(MilePostGUID)

            # attach lightojbect
            CNtlPLObject(pNtlPLEntity).LoadLightObjectAttachData(pFile)

            # Illumination
            if GetNtlResourceManager().IsLoadScheduling():
                CNtlPLObject(pNtlPLEntity).LoadSchedulingLightmapProp(pFile)
            else:
                CNtlPLObject(pNtlPLEntity).LoadLightmap(pFile)
        # #ifdef dNTL_WORLD_TOOL_MODE
        CNtlPLObject.LoadSwapFile(pNtlWorldSector.DatumPoint.x, pNtlWorldSector.DatumPoint.y, pNtlWorldSector.DatumPoint.z)
        # #endif

        # #ifndef dNTL_WORLD_TOOL_MODE

        if NtlEventTriDoodads.vecDat.size():
            CNtlPLEventGenerator.OnTriDoodadsEvent(NtlEventTriDoodads)
            NtlEventTriDoodads.vecDat.clear()

        # #endif

        # water
        BooleanFlag: "RwBool" = None
        .fread(BooleanFlag, len(RwBool), 1, pFile)

        if BooleanFlag:
            SectorWaterAttr: "sSECTOR_WATER_ATTR" = None
            .fread(SectorWaterAttr._Height, len(RwReal), 1, pFile)
            .fread(SectorWaterAttr._RGBA, len(RwRGBA), 1, pFile)
            .fread(SectorWaterAttr._RenderstateSrc, len(DWORD), 1, pFile)
            .fread(SectorWaterAttr._RenderstateDst, len(DWORD), 1, pFile)
            .fread(SectorWaterAttr._RotTrans, len(RwReal), 1, pFile)
            .fread(SectorWaterAttr._SclTrans, len(RwReal), 1, pFile)
            .fread(SectorWaterAttr._DepthMapSize, len(RwInt32), 1, pFile)
            .fread(SectorWaterAttr._DepthMapHeightVariation[0], len(RwReal), 1, pFile)
            .fread(SectorWaterAttr._DepthMapHeightVariation[1], len(RwReal), 1, pFile)
            .fread(SectorWaterAttr._IdxSequence, len(RwInt32), 1, pFile)

            pSceneManager = CNtlPLVisualManager(GetSceneManager())
            pSceneManager.GetWater().OnCreate(pNtlWorldSector, SectorWaterAttr)

            .fread(BooleanFlag, len(RwBool), 1, pFile)
            if BooleanFlag:
                pNtlWorldSector.m_pWater._pDepthMap = CNtlPLResourceManager.GetInstance().CreateTexture("DepthMap", SectorWaterAttr._DepthMapSize, SectorWaterAttr._DepthMapSize, 32, rwRASTERFORMAT8888)

                RwTextureSetAddressing(pNtlWorldSector.m_pWater._pDepthMap, rwTEXTUREADDRESSCLAMP)
                RwTextureSetFilterMode(pNtlWorldSector.m_pWater._pDepthMap, rwFILTERLINEAR)

                pTmp = NTL_NEW BYTE [SectorWaterAttr._DepthMapSize * SectorWaterAttr._DepthMapSize]
                .fread(pTmp, len(BYTE) * SectorWaterAttr._DepthMapSize * SectorWaterAttr._DepthMapSize, 1, pFile)
                CNtlPLResourceManager.GetInstance().LoadAlphaBits(pNtlWorldSector.m_pWater._pDepthMap, pTmp)
                NTL_ARRAY_DELETE(pTmp)

        # shadow
        .fread(BooleanFlag, len(RwBool), 1, pFile)
        if BooleanFlag:
            pNtlWorldShadow = pNtlWorldSector.m_pNtlWorldShadow

            .fread(pNtlWorldShadow.m_rgbaShadow, len(RwRGBA), 1, pFile)
            .fread(pNtlWorldShadow.m_CamViewWindowX, len(RwReal), 1, pFile)
            .fread(pNtlWorldShadow.m_matLight, len(RwMatrix), 1, pFile)

            Size: "RwInt32" = None
            .fread(Size, len(RwInt32), 1, pFile)

            pNtlWorldShadow.m_pTexShadow = CNtlPLResourceManager.GetInstance().CreateTexture("ShadowMap", Size, Size, 32, rwRASTERFORMAT8888)

            RwTextureSetFilterMode(pNtlWorldShadow.m_pTexShadow, rwFILTERLINEAR)
            RwTextureSetAddressing(pNtlWorldShadow.m_pTexShadow, rwTEXTUREADDRESSCLAMP)

            CNtlPLResourceManager.GetInstance().LoadTexture(pNtlWorldShadow.m_pTexShadow, pFile)
            DBO_ASSERT(pNtlWorldShadow.m_pTexShadow, "Texture load failed.")

        # effects
        NumEff: "RwInt32" = None
        fread(NumEff, len(RwInt32), 1, pFile)

        for i in range(0, NumEff):
            fread(Name, len(RwChar) * 128, 1, pFile)
            fread(SRT[0], len(RwV3d), 1, pFile)
            fread(SRT[1], len(RwV3d), 1, pFile)
            fread(SRT[2], len(RwV3d), 1, pFile)

            PLEntityCreateParam.pPos = SRT[2]
            pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_EFFECT, Name, PLEntityCreateParam)
            DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

            # #ifdef dNTL_WORLD_TOOL_MODE

            pNtlPLEntity.SetVisible(CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_EFFECTS))

            if dGET_CUR_PALETTE() == ePM_EFFECT:
                (CNtlInstanceEffect(pNtlPLEntity)).SetVisibleBoundingVolume(True)
            else:
                (CNtlInstanceEffect(pNtlPLEntity)).SetVisibleBoundingVolume(False)

            # #endif

            pNtlPLEntity.SetScale(SRT[0].x)
            pNtlPLEntity.SetRotate(SRT[1].x, SRT[1].y, SRT[1].z)
            pNtlPLEntity.SetPosition(SRT[2])

            # visibility distance
            fread(VisibilityDist, len(RwReal), 1, pFile)
            pNtlPLEntity.SetVisibleCullingDistance(VisibilityDist)

            pNtlWorldSector.m_vecNtlPLEntityEffect.push_back(pNtlPLEntity)
        # #ifdef dNTL_WORLD_TOOL_MODE
        CNtlInstanceEffect.LoadSwapFile(pNtlWorldSector.DatumPoint.x, pNtlWorldSector.DatumPoint.y, pNtlWorldSector.DatumPoint.z)
        # #endif

        # enviroment sound
        NumSound: "RwInt32" = None
        fread(NumSound, len(RwInt32), 1, pFile)

        for i in range(0, NumSound):
            Pos: "RwV3d" = None
            Vol: "RwReal" = None
            RwReal RadiusMin, RadiusMax
            NameSound = [0,]

            fread(NameSound, len(RwChar) * 32, 1, pFile)
            fread(Vol, len(RwReal), 1, pFile)
            fread(RadiusMin, len(RwReal), 1, pFile)
            fread(RadiusMax, len(RwReal), 1, pFile)
            fread(Pos, len(RwV3d), 1, pFile)

            PLEntityCreateParam.pPos = Pos

            pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_SOUND, "NULL", PLEntityCreateParam)
            DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

            CNtlPLSound(pNtlPLEntity).GetVolume() = Vol
            CNtlPLSound(pNtlPLEntity).GetRadius(True) = RadiusMin
            CNtlPLSound(pNtlPLEntity).GetRadius(False) = RadiusMax
            CNtlPLSound(pNtlPLEntity).PlaySound(NameSound)
            pNtlWorldSector.m_vecNtlPLEntitySound.push_back(pNtlPLEntity)

        # bgm sound
        # CZ-BGM
        NumSoundBGM: "RwInt32" = None
        fread(NumSoundBGM, len(RwInt32), 1, pFile)

        for i in range(0, NumSoundBGM):
            Pos: "RwV3d" = None
            #RwReal	Vol;
            Radius: "RwReal" = None
            NameSound = [0,]

            fread(NameSound, len(RwChar) * 32, 1, pFile)
            #fread(&Vol, sizeof(RwReal), 1, pFile);
            fread(Radius, len(RwReal), 1, pFile)
            fread(Pos, len(RwV3d), 1, pFile)

            PLEntityCreateParam.pPos = Pos

            pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_SOUND_BGM, "NULL", PLEntityCreateParam)
            DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

            #static_cast<CNtlPLSoundBGM*>(pNtlPLEntity)->GetVolume() = Vol;
            CNtlPLSoundBGM(pNtlPLEntity).GetRadius() = Radius
            CNtlPLSoundBGM(pNtlPLEntity).PlaySound(NameSound)
            pNtlWorldSector.m_vecNtlPLEntitySoundBGM.push_back(pNtlPLEntity)

        # soft edged spot light
        # 		RwV3d		SSPos;
        # 		RwV3d		SSRot;
        # 		RwInt32		SSNum = 0;
        # 		RwRGBAReal	SSClr;
        # 		RwReal		SSAng, SSRad;
        #
        # 		fread(&SSNum, sizeof(RwInt32), 1, pFile);
        #
        # 		for(int i = 0; i < SSNum; ++i)
        # 		{
        # 			fread(&SSPos, sizeof(RwV3d), 1, pFile);
        # 			fread(&SSRot, sizeof(RwV3d), 1, pFile);
        # 			fread(&SSClr, sizeof(RwRGBAReal), 1, pFile);
        # 			fread(&SSAng, sizeof(RwReal), 1, pFile);
        # 			fread(&SSRad, sizeof(RwReal), 1, pFile);
        #
        # 			SPLEntityCreateParam CreateParam;
        # 			CreateParam.pPos = &SSPos;
        #
        # 			CNtlPLEntity* pNtlPLEntity = GetSceneManager()->CreateEntity(PLENTITY_SPOT_LIGHT, NTL_PLEN_SPOT_LIGHT, &CreateParam);
        # 			DBO_ASSERT(pNtlPLEntity, "Entity create failed.");
        #
        # 			CNtlPLSpot* pSpotEntity = static_cast<CNtlPLSpot*>(pNtlPLEntity);
        #
        # 			pSpotEntity->SetColor(SSClr);
        # 			pSpotEntity->SetAngle(SSAng);
        # 			pSpotEntity->SetRadius(SSRad);
        # 			pSpotEntity->SetPosition(&SSPos);
        # 			pSpotEntity->SetRotate(SSRot.x, SSRot.y, SSRot.z);
        #
        #
        # 			pNtlWorldSector->m_vecNtlPLEntitySS.push_back(pNtlPLEntity);
        # 		}

        # Sector Cull
        fread(pNtlWorldSector.m_IsCulled, len(RwBool), 1, pFile)

        # Tile Transparency
        fread(pNtlWorldSector.m_IsTileTransparency, len(RwBool), 1, pFile)

        # Shoreline
        IsThereShoreLine: "RwBool" = None
        fread(IsThereShoreLine, len(RwBool), 1, pFile)
        if IsThereShoreLine:
            PLEntityCreateParam: "SPLEntityCreateParam" = None
            Pos: "RwV3d" = None

            Pos.x = pNtlWorldSector.DatumPoint.x
            Pos.y = pNtlWorldSector.DatumPoint.y
            Pos.z = pNtlWorldSector.DatumPoint.z
            PLEntityCreateParam.pPos = Pos

            pNtlWorldSector.m_pNtlPLEntityShoreLine = CNtlPLShoreLine(GetSceneManager().CreateEntity(PLENTITY_SHORELINE, NTL_PLEN_SHORELINE, PLEntityCreateParam))
            DBO_ASSERT(pNtlWorldSector.m_pNtlPLEntityShoreLine, "Entity create failed.")

            CNtlPLShoreLine(pNtlWorldSector.m_pNtlPLEntityShoreLine).LoadFromFile(pFile)

        # Decals
        pNtlPLWorldDecal: "CNtlPLWorldDecal" = None
        EntityNum: "RwInt32" = None
        DecalPropParam: "sDECAL_PROP_PARAM" = None
        CreateParam: "SPLDecalCreateParam" = None

        fread(EntityNum, len(RwInt32), 1, pFile)

        for i in range(0, EntityNum):
            CNtlPLWorldDecal.Load(DecalPropParam, pFile)

            CreateParam.pTexName = DecalPropParam._TexName
            CreateParam.pTexPath = ".\\Texture\\NtlWe\\Decal\\"

            Width = DecalPropParam._SizeX
            Height = DecalPropParam._SizeZ
            if Width > Height:
                CreateParam.fIntersectionRadius = Width
            else:
                CreateParam.fIntersectionRadius = Height

            CreateParam.vSize.x = DecalPropParam._SizeX
            CreateParam.vSize.z = DecalPropParam._SizeZ

            CreateParam.fScale = DecalPropParam._TexScale
            CreateParam.fVisibleSquaredDist = DecalPropParam._VisibilityDist

            CurTexName = DecalPropParam._TexName
            string W_Prefix("w_")
            string C_Prefix("c_")

            if -1 == CurTexName.find_first_of(W_Prefix) and -1 == CurTexName.find_first_of(C_Prefix):
                DBO_TRACE(False, "Decal textures should've got prefix; w_, c_")
            else:
                IdxWPrefix = CurTexName.find_first_of(W_Prefix)
                IdxCPrefix = CurTexName.find_first_of(C_Prefix)

                if not IdxWPrefix:
                    CreateParam.rwWrapType = rwTEXTUREADDRESSWRAP
                elif not IdxCPrefix:
                    CreateParam.rwWrapType = rwTEXTUREADDRESSCLAMP
                else:
                    DBO_TRACE(False, "Decal textures should've got prefix; w_, c_")

            if DecalPropParam._DecalMode == 0:
                CreateParam.nFlagEffect = E_FLAG_DECAL_RENDER_WORLD
            elif DecalPropParam._DecalMode == 1:
                CreateParam.nFlagEffect = E_FLAG_DECAL_RENDER_OBJECT
            elif DecalPropParam._DecalMode == 2:
                CreateParam.nFlagEffect = E_FLAG_DECAL_RENDER_WORLD | E_FLAG_DECAL_RENDER_OBJECT
            elif DecalPropParam._DecalMode == 3:
                CreateParam.nFlagEffect = E_FLAG_DECAL_RENDER_OBJECT | E_FLAG_DECAL_WATER

            CreateParam.eDecalType = DECAL_TERRAIN

            pNtlPLWorldDecal = CNtlPLWorldDecal(GetSceneManager().CreateEntity(PLENTITY_DECAL, "NULL", CreateParam))
            DBO_ASSERT(pNtlPLWorldDecal, "Entity create failed.")

            pNtlWorldSector.InsertIn2World(pNtlPLWorldDecal, 4)

            pNtlPLWorldDecal.SetRotate(DecalPropParam._TexAngle)
            pNtlPLWorldDecal.SetColor(DecalPropParam._RGBA.red, DecalPropParam._RGBA.green, DecalPropParam._RGBA.blue)
            pNtlPLWorldDecal.SetAlpha(DecalPropParam._RGBA.alpha)
            pNtlPLWorldDecal.SetAlphaBlend(True, rwBLENDSRCALPHA, rwBLENDINVSRCALPHA)
            pNtlPLWorldDecal.SetPosition(DecalPropParam._Pos)
            pNtlPLWorldDecal.SetName(DecalPropParam._TexName)

            if DecalPropParam._UVAniCheck:
                if DecalPropParam._UVAniPatternIdx == 0:
                    EmitterUVAnim: "SNtlPrtStdEmitterPrtUVAnim" = None
                    EmitterUVAnim.vDir.x = 0.0
                    EmitterUVAnim.vDir.y = 0.0
                    EmitterUVAnim.vDir.z = 1.0
                    EmitterUVAnim.fVelocity = DecalPropParam._UVAniSpeed
                    EmitterUVAnim.fMaxOffset = 0.0
                    pNtlPLWorldDecal.SetUVAnimAction(EmitterUVAnim)
                elif DecalPropParam._UVAniPatternIdx == 1:
                    EmitterUVAnim: "SNtlPrtStdEmitterPrtUVAnim" = None
                    EmitterUVAnim.vDir.x = 0.0
                    EmitterUVAnim.vDir.y = 0.0
                    EmitterUVAnim.vDir.z = 1.0
                    EmitterUVAnim.fVelocity = DecalPropParam._UVAniSpeed
                    EmitterUVAnim.fMaxOffset = DecalPropParam._UVAniOffset
                    pNtlPLWorldDecal.SetUVAnimAction(EmitterUVAnim)
                elif DecalPropParam._UVAniPatternIdx == 2:
                    pNtlPLWorldDecal.Set2DRoateAction(DecalPropParam._UVAniOffset, DecalPropParam._UVAniSpeed)
                elif DecalPropParam._UVAniPatternIdx == 3:
                    pNtlPLWorldDecal.SetSizeAction(DecalPropParam._TexScale, DecalPropParam._UVAniOffset, DecalPropParam._UVAniSpeed)

        # plant
        iPlantSetNum: "RwInt32" = None
        fread(iPlantSetNum, len(RwInt32), 1, pFile)
        for i in range(0, iPlantSetNum):
            pPlantSet = NTL_NEW sSECTOR_PLANT_SET_ATTR
            iPlantObjNum: "RwInt32" = None

            fread(pPlantSet.iSetIdx, len(RwInt32), 1, pFile)
            fread(iPlantObjNum, len(RwInt32), 1, pFile)

            for j in range(0, iPlantObjNum):
                pPlantObj = NTL_NEW sSECTOR_PLANT_SET_ATTR.sSECTOR_PLANT_OBJ_ATTR

                fread(pPlantObj.iTileIdx, len(RwInt32), 1, pFile)

                pPlantSet.vecPlantObj.push_back(pPlantObj)
            pNtlWorldSector.m_vecPlantSet.push_back(pPlantSet)

        # world light sphere
        iWLSphereNum: "RwInt32" = None
        fread(iWLSphereNum, len(RwInt32), 1, pFile)

        for i in range(0, iWLSphereNum):
            vPos: "RwV3d" = None
            clr: "RwRGBA" = None
            fRadius: "RwReal" = None
            eType = EPLWORLDLIGHT_SPHERE

            fread(vPos, len(RwV3d), 1, pFile)
            fread(clr, len(RwRGBA), 1, pFile)
            fread(fRadius, len(RwReal), 1, pFile)

            CreateParam: "SPLWorldLightCreateParam_Sphere" = None
            CreateParam.pPos = vPos
            CreateParam._pUserData = eType
            CreateParam.uiRed = clr.red
            CreateParam.uiGreen = clr.green
            CreateParam.uiBlue = clr.blue
            CreateParam.fRadius = fRadius

            pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_WORLD_LIGHT, "NULL", CreateParam)
            DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

            pNtlWorldSector.m_vecNtlPLEntityWorldLight_Sphere.push_back(pNtlPLEntity)

        # world light box
        iWLBoxNum: "RwInt32" = None
        fread(iWLBoxNum, len(RwInt32), 1, pFile)

        for i in range(0, iWLBoxNum):
            vPos: "RwV3d" = None
            clr: "RwRGBA" = None
            vRot: "RwV3d" = None
            vScale: "RwV3d" = None
            eType = EPLWORLDLIGHT_BOX

            fread(vPos, len(RwV3d), 1, pFile)
            fread(clr, len(RwRGBA), 1, pFile)
            fread(vRot, len(RwV3d), 1, pFile)
            fread(vScale, len(RwV3d), 1, pFile)

            CreateParam: "SPLWorldLightCreateParam_Box" = None
            CreateParam.pPos = vPos
            CreateParam._pUserData = eType
            CreateParam.uiRed = clr.red
            CreateParam.uiGreen = clr.green
            CreateParam.uiBlue = clr.blue
            CreateParam.vScale = vScale
            CreateParam.vRotate = vRot

            pNtlPLEntity = GetSceneManager().CreateEntity(PLENTITY_WORLD_LIGHT, "NULL", CreateParam)
            DBO_ASSERT(pNtlPLEntity, "Entity create failed.")

            pNtlWorldSector.m_vecNtlPLEntityWorldLight_Box.push_back(pNtlPLEntity)

        # occluder
        iOccluderQuadNum: "RwInt32" = None
        fread(iOccluderQuadNum, len(RwInt32), 1, pFile)

        for i in range(0, iOccluderQuadNum):
            eFuncFlag: "RwUInt32" = None
            vPos: "RwV3d" = None
            iPlaneType: "RwInt32" = None
            vVertex: "RwV3d" = None
            eType = EPLOCCLUDER_QUAD
            acTemp = [None] * 128  # was RwChar[128]

            fread(eFuncFlag, len(RwUInt32), 1, pFile)

            # #ifndef dNTL_WORLD_TOOL_MODE
            if eFuncFlag & EPLOCCLUDER_FUNC_PVS:
                fseek(pFile, len(RwV3d), SEEK_CUR)
                fseek(pFile, len(RwInt32), SEEK_CUR)
                fseek(pFile, len(RwV3d), SEEK_CUR)
                fseek(pFile, len(RwV3d), SEEK_CUR)
                fseek(pFile, len(RwV3d), SEEK_CUR)
                fseek(pFile, len(RwV3d), SEEK_CUR)

                continue
            # #endif
            fread(vPos, len(RwV3d), 1, pFile)
            fread(iPlaneType, len(RwInt32), 1, pFile)
            fread(acTemp, len(RwChar) * 128, 1, pFile)

            CreateParam: "SPLEntityCreateParam" = None
            CreateParam.pPos = vPos
            CreateParam._pUserData = eType

            pNtlPLOccluder = CNtlPLOccluder_Quad(GetSceneManager().CreateEntity(PLENTITY_OCCLUDER, "NULL", CreateParam))
            DBO_ASSERT(pNtlPLOccluder, "Entity create failed.")

            for j in range(0, 4):
                fread(vVertex, len(RwV3d), 1, pFile)
                pNtlPLOccluder.SetVertexOriginal(j, vVertex)

            pNtlPLOccluder.SetOccluderFuncFlag(eFuncFlag)
            pNtlPLOccluder.SetOccluderPlaneType(iPlaneType)
            pNtlPLOccluder.SetTriggerName(acTemp)
            pNtlPLOccluder.CalcBoundingSphere()
            pNtlWorldSector.m_vecNtlPLEntityOccluder_Quad.push_back(pNtlPLOccluder)
        # #ifdef dNTL_WORLD_TOOL_MODE
        CNtlPLOccluder_Quad.LoadSwapFile(pNtlWorldSector.DatumPoint.x, pNtlWorldSector.DatumPoint.y, pNtlWorldSector.DatumPoint.z)
        # #endif

        # heathaze
        iHeatHazeNum: "RwInt32" = None
        fread(iHeatHazeNum, len(RwInt32), 1, pFile)

        for i in range(0, iHeatHazeNum):
            CreateParam: "SPLEntityCreateParam" = None
            CreateParam.pPos = None

            pNtlPLHeatHaze = CNtlPLHeatHazeObject(GetSceneManager().CreateEntity(PLENTITY_HEATHAZE, "NULL", CreateParam))
            DBO_ASSERT(pNtlPLHeatHaze, "Entity create failed.")

            vVertex: "RwV3d" = None
            for j in range(0, 4):
                fread(vVertex, len(RwV3d), 1, pFile)
                pNtlPLHeatHaze.SetVertex(j, vVertex)

            fDistance: "RwReal" = None
            fread(fDistance, len(RwReal), 1, pFile)
            pNtlPLHeatHaze.SetDistance(fDistance)

            fread(pNtlPLHeatHaze.HeatHazeData(), len(sNTL_HEATHAZE), 1, pFile)
            pNtlPLHeatHaze.CalcBoundingSphere()

            pNtlWorldSector.m_vecNtlPLEntityHeatHaze.push_back(pNtlPLHeatHaze)
        # #ifdef dNTL_WORLD_TOOL_MODE
        CNtlPLHeatHazeObject.LoadSwapFile(pNtlWorldSector.DatumPoint.x, pNtlWorldSector.DatumPoint.y, pNtlWorldSector.DatumPoint.z)
        # #endif

        # light object
        iLightObjectNum: "RwInt32" = None
        fread(iLightObjectNum, len(RwInt32), 1, pFile)

        for i in range(0, iLightObjectNum):
            CreateParam: "SPLLightObjectCreateParam" = None

            fread(CreateParam.rpLightType, len(RpLightType), 1, pFile)
            fread(CreateParam.bRealLight, len(RwBool), 1, pFile)

            vPos: "RwV3d" = None
            fread(vPos, len(RwV3d), 1, pFile)
            CreateParam.pPos = vPos

            fread(CreateParam.vRotate, len(RwV3d), 1, pFile)
            fread(CreateParam.rgbafColor, len(RwRGBAReal), 1, pFile)
            fread(CreateParam.fRadius, len(RwReal), 1, pFile)
            fread(CreateParam.fAngle, len(RwReal), 1, pFile)

            # CZ-LO
            #CreateParam.bDecal		= FALSE;
            #CreateParam.bWorldLight = FALSE;
            fread(CreateParam.bDecal, len(RwBool), 1, pFile)
            fread(CreateParam.bWorldLight, len(RwBool), 1, pFile)

            pNtlPLLightObject = CNtlPLLightObject(GetSceneManager().CreateEntity(PLENTITY_LIGHT_OBJECT, "NULL", CreateParam))
            DBO_ASSERT(pNtlPLLightObject, "Entity create failed.")

            pNtlWorldSector.m_vecNtlPLEntityLightObject.push_back(pNtlPLLightObject)

        # decal volume
        iDecalVolumeNum: "RwInt32" = None
        fread(iDecalVolumeNum, len(RwInt32), 1, pFile)
        for i in range(0, iDecalVolumeNum):
            CreateParam: "SPLDecalVolumeCreateParam" = None

            fread(CreateParam.acTextureName, len(RwChar) * 128, 1, pFile)

            vPos: "RwV3d" = None
            fread(vPos, len(RwV3d), 1, pFile)
            CreateParam.pPos = vPos

            fread(CreateParam.vRotation, len(RwV3d), 1, pFile)
            fread(CreateParam.vScale, len(RwV3d), 1, pFile)
            fread(CreateParam.clrDiffuse, len(RwRGBA), 1, pFile)
            fread(CreateParam.fAppendOffset, len(RwReal), 1, pFile)
            fread(CreateParam.fVisibleDist, len(RwReal), 1, pFile)
            fread(CreateParam.uiDecalVolumeFlags, len(RwUInt32), 1, pFile)

            pNtlPLDecalVolume = CNtlPLDecalVolume(GetSceneManager().CreateEntity(PLENTITY_DECAL_VOLUME, "NULL", CreateParam))
            DBO_ASSERT(pNtlPLDecalVolume, "Entity create failed.")

            pNtlWorldSector.m_vecNtlPLEntityDecalVolume.push_back(pNtlPLDecalVolume)

        # game property
        iGamePropertyNum: "RwInt32" = None
        fread(iGamePropertyNum, len(RwInt32), 1, pFile)
        for i in range(0, iGamePropertyNum):
            CreateParam: "SPLGamePropertyCreateParam" = None

            fread(CreateParam.eShapeType, len(RwUInt32), 1, pFile)

            vPos: "RwV3d" = None
            fread(vPos, len(RwV3d), 1, pFile)
            CreateParam.pPos = vPos

            fread(CreateParam.vSize, len(RwV3d), 1, pFile)
            fread(CreateParam.uiProperty, len(RwUInt32), 1, pFile)

            pNtlPLGameProperty = CNtlPLGameProperty(GetSceneManager().CreateEntity(PLENTITY_GAME_PROPERTY, "NULL", CreateParam))
            DBO_ASSERT(pNtlPLGameProperty, "Entity create failed.")

            pNtlWorldSector.m_vecNtlPLEntityGameProperty.push_back(pNtlPLGameProperty)

        # dojo
        iDojoNum: "RwInt32" = None
        fread(iDojoNum, len(RwInt32), 1, pFile)
        for i in range(0, iDojoNum):
            CreateParam: "SPLDojoCreateParam" = None
            vScale: "RwV3d" = None
            vRot: "RwV3d" = None
            vPos: "RwV3d" = None

            fread(vScale, len(RwV3d), 1, pFile)
            fread(vRot, len(RwV3d), 1, pFile)
            fread(vPos, len(RwV3d), 1, pFile)

            CreateParam.pPos = vPos

            fread(CreateParam.iDojoID, len(RwInt32), 1, pFile)
            fread(CreateParam.fFadeInTime, len(RwReal), 1, pFile)
            fread(CreateParam.fFadeOutTime, len(RwReal), 1, pFile)

            for i in range(0, dPL_DOJO_MAX_LEVEL):
                fread(CreateParam.acObjectName[i], len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, pFile)
                fread(CreateParam.acEffectNameUp[i], len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, pFile)
                fread(CreateParam.acEffectNameDown[i], len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, pFile)

            pNtlPLDojo = CNtlPLDojo(GetSceneManager().CreateEntity(PLENTITY_DOJO, "NULL", CreateParam))
            DBO_ASSERT(pNtlPLDojo, "Entity create failed.")

            pNtlPLDojo.SetPosition(vPos)
            pNtlPLDojo.SetRotate(vRot.x, vRot.y, vRot.z)
            pNtlPLDojo.SetScaleVector(vScale)

            pNtlWorldSector.m_vecNtlPLEntityDojo.push_back(pNtlPLDojo)

    GetSceneManager().GetPlant().OnLoad(pNtlWorldSector)

    pNtlWorldSector.CreateOccluderProxy(1.0, 1)

    return True
def _RpNtlWorldSectorGeometrySaveIntoFileIndoor(pNtlWorldSector, pFile) -> "RwBool":
    #
    # WorldFileFormat - SectorInfo
    # SectorInfo占쏙옙 File占쏙옙 Save占싹댐옙 占싸븝옙占싱댐옙.

    NTL_FUNCTION("_RpNtlWorldSectorGeometrySaveIntoFile")

    MilePostGUID = 0
    TrueFlag = True
    ZeroFlag = False

    if pFile:
        # map obj.; ornament
        NumMapObj = pNtlWorldSector.m_vecNtlPLEntityOrnament.size()
        fwrite(NumMapObj, len(RwInt32), 1, pFile)

        pNtlPLObject: "CNtlPLObject" = None
        SRT = [None] * 3  # was RwV3d[3]
        Name = [None] * 128  # was RwChar[128]
        EnableFlag: "RwBool" = None
        SID: "RwUInt32" = None
        ObjectID: "RwUInt32" = None
        VisibilityDist: "RwReal" = None
        ObjNameIdx: "DWORD" = None

        for i in range(0, NumMapObj):
            pNtlPLObject = CNtlPLObject(pNtlWorldSector.m_vecNtlPLEntityOrnament[i])
            CNtlMath.MathRwV3dAssign(SRT[0], pNtlPLObject.GetScale().x, pNtlPLObject.GetScale().y, pNtlPLObject.GetScale().z)
            CNtlMath.MathRwV3dAssign(SRT[1], pNtlPLObject.GetRotate().x, pNtlPLObject.GetRotate().y, pNtlPLObject.GetRotate().z)
            CNtlMath.MathRwV3dAssign(SRT[2], pNtlPLObject.GetPosition().x, pNtlPLObject.GetPosition().y, pNtlPLObject.GetPosition().z)
            .strcpy_s(Name, RwChar(pNtlPLObject.GetName()))
            fwrite(Name, len(RwChar) * 128, 1, pFile)
            fwrite(SRT[0], len(RwV3d), 1, pFile)
            fwrite(SRT[1], len(RwV3d), 1, pFile)
            fwrite(SRT[2], len(RwV3d), 1, pFile)

            uiObjectType = pNtlPLObject.GetObjectType()
            fwrite(uiObjectType, len(RwUInt32), 1, pFile)

            if pNtlPLObject.GetObjectTypePtr():
                pNtlPLObject.GetObjectTypePtr().SaveIntoFile(pFile)

            # serial id
            SID = pNtlPLObject.GetSID()
            fwrite(SID, len(RwUInt32), 1, pFile)

            ObjectID = pNtlPLObject.GetObjectSerialID()
            if ObjectID == 0:
                ObjectID = dGET_WORLD_PARAM().WorldObjectSerialID
                dGET_WORLD_PARAM += 1().WorldObjectSerialID
            fwrite(ObjectID, len(RwUInt32), 1, pFile)

            # object name index
            ObjNameIdx = pNtlPLObject.GetObjNameIdx()
            fwrite(ObjNameIdx, len(DWORD), 1, pFile)

            # visibility distance
            VisibilityDist = pNtlPLObject.GetVisibleCullingDistance()
            fwrite(VisibilityDist, len(RwReal), 1, pFile)

            # enable trigger
            EnableFlag = pNtlPLObject.GetFlags() & NTL_PLEFLAG_TRIGGER
            fwrite(EnableFlag, len(RwBool), 1, pFile)

            # enable selection
            EnableFlag = pNtlPLObject.GetFlags() & NTL_PLEFLAG_SELECTION
            fwrite(EnableFlag, len(RwBool), 1, pFile)

            # enable alterable; dynamic obj.s.
            EnableFlag = pNtlPLObject.GetFlags() & NTL_PLEFLAG_ALTERABLE
            fwrite(EnableFlag, len(RwBool), 1, pFile)

            # enable portal
            EnableFlag = pNtlPLObject.GetFlags() & NTL_PLEFLAG_PORTAL
            fwrite(EnableFlag, len(RwBool), 1, pFile)

            # enable path engine collision
            EnableFlag = pNtlPLObject.GetFlags() & NTL_PLEFLAG_PECOLLISION
            fwrite(EnableFlag, len(RwBool), 1, pFile)

            # enable Shadow Prop
            EnableFlag = pNtlPLObject.GetFlags() & NTL_PLEFLAG_SHADOW_PROP
            # if ((Name[3] == 'n' || Name[3] == 'N') &&
            # Name[4] == '_' &&
            # (Name[5] == 't' || Name[5] == 'T') &&
            # (Name[6] == 'r' || Name[6] == 'R') &&
            # (Name[7] == 'e' || Name[7] == 'E') &&
            # (Name[8] == 'e' || Name[8] == 'E') &&
            # Name[9] == '_')
            # {
            # EnableFlag = TRUE;
            # }
            fwrite(EnableFlag, len(RwBool), 1, pFile)

            # object PS map
            pNtlPLObject.SavePSMap(pFile)

            # milepost GUID
            MilePostGUID = pNtlPLObject.GetMilepostID()
            EnableFlag = (pNtlPLObject.GetProperty().GetObjectType() == E_OBJECT_MILEPOST and MilePostGUID)
            fwrite(EnableFlag, len(RwBool), 1, pFile)
            if EnableFlag:
                fwrite(MilePostGUID, len(RwUInt32), 1, pFile)

            # attach lightobject
            pNtlPLObject.SaveLightObjectAttachData(pFile)

            # lightmap
            pNtlPLObject.SaveLightmap(pFile)

        # water
        pSectorWaterAttr = pNtlWorldSector.m_pWater
        if pSectorWaterAttr:
            .fwrite(TrueFlag, len(RwBool), 1, pFile)
            .fwrite(pSectorWaterAttr._Height, len(RwReal), 1, pFile)
            .fwrite(pSectorWaterAttr._RGBA, len(RwRGBA), 1, pFile)
            .fwrite(pSectorWaterAttr._RenderstateSrc, len(DWORD), 1, pFile)
            .fwrite(pSectorWaterAttr._RenderstateDst, len(DWORD), 1, pFile)
            .fwrite(pSectorWaterAttr._RotTrans, len(RwReal), 1, pFile)
            .fwrite(pSectorWaterAttr._SclTrans, len(RwReal), 1, pFile)
            .fwrite(pSectorWaterAttr._DepthMapSize, len(RwInt32), 1, pFile)
            .fwrite(pSectorWaterAttr._DepthMapHeightVariation[0], len(RwReal), 1, pFile)
            .fwrite(pSectorWaterAttr._DepthMapHeightVariation[1], len(RwReal), 1, pFile)
            .fwrite(pSectorWaterAttr._IdxSequence, len(RwInt32), 1, pFile)

            if pSectorWaterAttr._pDepthMap:
                .fwrite(TrueFlag, len(RwBool), 1, pFile)
                CNtlPLResourceManager.GetInstance().SaveAlphaBits(pSectorWaterAttr._pDepthMap, pFile)
            else:
                .fwrite(ZeroFlag, len(RwBool), 1, pFile)
        else:
            .fwrite(ZeroFlag, len(RwBool), 1, pFile)

        # shadow
        pNtlWorldShadow = pNtlWorldSector.m_pNtlWorldShadow
        if pNtlWorldShadow.m_pTexShadow:
            .fwrite(TrueFlag, len(RwBool), 1, pFile)
            .fwrite(pNtlWorldShadow.m_rgbaShadow, len(RwRGBA), 1, pFile)
            .fwrite(pNtlWorldShadow.m_CamViewWindowX, len(RwReal), 1, pFile)
            .fwrite(pNtlWorldShadow.m_matLight, len(RwMatrix), 1, pFile)

            Size = RwRasterGetWidth(pNtlWorldShadow.m_pTexShadow.raster)
            .fwrite(Size, len(RwInt32), 1, pFile)
            CNtlPLResourceManager.GetInstance().SaveTexture(pNtlWorldShadow.m_pTexShadow, pFile)
        else:
            .fwrite(ZeroFlag, len(RwBool), 1, pFile)

        # effects
        pEntity: "CNtlPLEntity" = None
        NumEff = pNtlWorldSector.m_vecNtlPLEntityEffect.size()
        fwrite(NumEff, len(RwInt32), 1, pFile)

        for i in range(0, NumEff):
            pEntity = pNtlWorldSector.m_vecNtlPLEntityEffect[i]
            CNtlMath.MathRwV3dAssign(SRT[0], pEntity.GetScale(), pEntity.GetScale(), pEntity.GetScale())
            CNtlMath.MathRwV3dAssign(SRT[1], pEntity.GetRotate().x, pEntity.GetRotate().y, pEntity.GetRotate().z)
            CNtlMath.MathRwV3dAssign(SRT[2], pEntity.GetPosition().x, pEntity.GetPosition().y, pEntity.GetPosition().z)
            .strcpy_s(Name, RwChar(pEntity.GetName()))
            fwrite(Name, len(RwChar) * 128, 1, pFile)
            fwrite(SRT[0], len(RwV3d), 1, pFile)
            fwrite(SRT[1], len(RwV3d), 1, pFile)
            fwrite(SRT[2], len(RwV3d), 1, pFile)

            # visibility distance
            VisibilityDist = pEntity.GetVisibleCullingDistance()
            fwrite(VisibilityDist, len(RwReal), 1, pFile)

        # enviroment sound
        NumSound = RwInt32(pNtlWorldSector.m_vecNtlPLEntitySound.size())
        fwrite(NumSound, len(RwInt32), 1, pFile)

        for i in range(0, NumSound):
            Pos = CNtlPLSound(pNtlWorldSector.m_vecNtlPLEntitySound[i]).GetPosition()
            Vol = CNtlPLSound(pNtlWorldSector.m_vecNtlPLEntitySound[i]).GetVolume()
            RadiusMin = CNtlPLSound(pNtlWorldSector.m_vecNtlPLEntitySound[i]).GetRadius(True)
            RadiusMax = CNtlPLSound(pNtlWorldSector.m_vecNtlPLEntitySound[i]).GetRadius(False)

            NameSound = [0,]
            strcpy_s(NameSound, 32, CNtlPLSound(pNtlWorldSector.m_vecNtlPLEntitySound[i]).GetName())

            fwrite(NameSound, len(RwChar) * 32, 1, pFile)
            fwrite(Vol, len(RwReal), 1, pFile)
            fwrite(RadiusMin, len(RwReal), 1, pFile)
            fwrite(RadiusMax, len(RwReal), 1, pFile)
            fwrite(Pos, len(RwV3d), 1, pFile)

        # bgm sound
        # CZ-BGM
        NumSoundBGM = RwInt32(pNtlWorldSector.m_vecNtlPLEntitySoundBGM.size())
        fwrite(NumSoundBGM, len(RwInt32), 1, pFile)

        for i in range(0, NumSoundBGM):
            Pos = CNtlPLSoundBGM(pNtlWorldSector.m_vecNtlPLEntitySoundBGM[i]).GetPosition()
            #RwReal	Vol			= static_cast<CNtlPLSoundBGM*>(pNtlWorldSector->m_vecNtlPLEntitySoundBGM[i])->GetVolume();
            Radius = CNtlPLSoundBGM(pNtlWorldSector.m_vecNtlPLEntitySoundBGM[i]).GetRadius()

            NameSound = [0,]
            strcpy_s(NameSound, 32, CNtlPLSoundBGM(pNtlWorldSector.m_vecNtlPLEntitySoundBGM[i]).GetName())

            fwrite(NameSound, len(RwChar) * 32, 1, pFile)
            #fwrite(&Vol, sizeof(RwReal), 1, pFile);
            fwrite(Radius, len(RwReal), 1, pFile)
            fwrite(Pos, len(RwV3d), 1, pFile)

        # soft edged spot light
        # 		RwV3d		SSPos;
        # 		RwV3d*		pSSRot;
        # 		RwInt32		SSNum = static_cast<RwInt32>(pNtlWorldSector->m_vecNtlPLEntitySS.size());
        # 		RwRGBAReal	SSClr;
        # 		RwReal		SSAng, SSRad;
        # 		CNtlPLSpot*	SSEntity;
        #
        # 		fwrite(&SSNum, sizeof(RwInt32), 1, pFile);
        #
        # 		for(int i = 0; i < SSNum; ++i)
        # 		{
        # 			SSEntity	= static_cast<CNtlPLSpot*>(pNtlWorldSector->m_vecNtlPLEntitySS[i]);
        # 			SSPos		= SSEntity->GetPosition();
        # 			pSSRot		= SSEntity->GetRotate();
        # 			SSClr		= SSEntity->GetColor();
        # 			SSAng		= SSEntity->GetAngle();
        # 			SSRad		= SSEntity->GetRadius();
        #
        # 			fwrite(&SSPos, sizeof(RwV3d), 1, pFile);
        # 			fwrite(pSSRot, sizeof(RwV3d), 1, pFile);
        # 			fwrite(&SSClr, sizeof(RwRGBAReal), 1, pFile);
        # 			fwrite(&SSAng, sizeof(RwReal), 1, pFile);
        # 			fwrite(&SSRad, sizeof(RwReal), 1, pFile);
        # 		}

        # Sector Cull
        fwrite(pNtlWorldSector.m_IsCulled, len(RwBool), 1, pFile)

        # Tile Transparency
        fwrite(pNtlWorldSector.m_IsTileTransparency, len(RwBool), 1, pFile)

        # Shoreline
        if pNtlWorldSector.m_pNtlPLEntityShoreLine and CNtlPLShoreLine(pNtlWorldSector.m_pNtlPLEntityShoreLine).IsValidShoreline():
            fwrite(TrueFlag, len(RwBool), 1, pFile)

            pSL = CNtlPLShoreLine(pNtlWorldSector.m_pNtlPLEntityShoreLine)
            pSL.SaveIntoFile(pFile)
        else:
            fwrite(ZeroFlag, len(RwBool), 1, pFile)

        # decals
        EntityNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityDecal.size())

        fwrite(EntityNum, len(RwInt32), 1, pFile)

        for i in range(0, EntityNum):
            CNtlPLWorldDecal(pNtlWorldSector.m_vecNtlPLEntityDecal[i]).SaveIntoFile(pFile)

        # plant
        iPlantSetNum = RwInt32(pNtlWorldSector.m_vecPlantSet.size())

        fwrite(iPlantSetNum, len(RwInt32), 1, pFile)

        for i in range(0, iPlantSetNum):
            pPlantSet = pNtlWorldSector.m_vecPlantSet.at(i)
            iPlantObjNum = RwInt32(pPlantSet.vecPlantObj.size())

            fwrite(pPlantSet.iSetIdx, len(RwInt32), 1, pFile)  # Set Index
            fwrite(iPlantObjNum, len(RwInt32), 1, pFile)  # Obj Num

            for j in range(0, iPlantObjNum):
                fwrite(pPlantSet.vecPlantObj.at(j).iTileIdx, len(RwInt32), 1, pFile)  # Tile Index

        # world light sphere
        iWLSphereNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityWorldLight_Sphere.size())

        fwrite(iWLSphereNum, len(RwInt32), 1, pFile)

        for i in range(0, iWLSphereNum):
            pWLSphere = pNtlWorldSector.m_vecNtlPLEntityWorldLight_Sphere.at(i)

            vPos = pWLSphere.GetPosition()
            clr = pWLSphere.GetColor()
            fRadius = pWLSphere.GetRadius()

            fwrite(vPos, len(RwV3d), 1, pFile)
            fwrite(clr, len(RwRGBA), 1, pFile)
            fwrite(fRadius, len(RwReal), 1, pFile)

        # world light box
        iWLBoxNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityWorldLight_Box.size())

        fwrite(iWLBoxNum, len(RwInt32), 1, pFile)

        for i in range(0, iWLBoxNum):
            pWLBox = pNtlWorldSector.m_vecNtlPLEntityWorldLight_Box.at(i)

            vPos = pWLBox.GetPosition()
            clr = pWLBox.GetColor()
            vRot = *pWLBox.GetRotate()
            vScale = *pWLBox.GetScaleVector()

            fwrite(vPos, len(RwV3d), 1, pFile)
            fwrite(clr, len(RwRGBA), 1, pFile)
            fwrite(vRot, len(RwV3d), 1, pFile)
            fwrite(vScale, len(RwV3d), 1, pFile)

        # occluder
        iOccluderQuadNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityOccluder_Quad.size())

        fwrite(iOccluderQuadNum, len(RwInt32), 1, pFile)

        for i in range(0, iOccluderQuadNum):
            pOccluder = pNtlWorldSector.m_vecNtlPLEntityOccluder_Quad.at(i)

            eFuncFlag = pOccluder.GetOccluderFuncFlag()
            vPos = pOccluder.GetPosition()
            iPlaneType = pOccluder.GetOccluderPlaneType()

            acTemp = [None] * 128  # was RwChar[128]
            strcpy_s(acTemp, 128, pOccluder.GetTriggerName())

            fwrite(eFuncFlag, len(RwUInt32), 1, pFile)
            fwrite(vPos, len(RwV3d), 1, pFile)
            fwrite(iPlaneType, len(RwInt32), 1, pFile)
            fwrite(acTemp, len(RwChar) * 128, 1, pFile)
            for j in range(0, 4):
                fwrite(pOccluder.GetVertexOriginal(j), len(RwV3d), 1, pFile)

        # heathaze
        iHeatHazeObjectNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityHeatHaze.size())

        fwrite(iHeatHazeObjectNum, len(RwInt32), 1, pFile)
        for i in range(0, iHeatHazeObjectNum):
            pHeatHaze = pNtlWorldSector.m_vecNtlPLEntityHeatHaze.at(i)

            for j in range(0, 4):
                fwrite(pHeatHaze.GetVertex(j), len(RwV3d), 1, pFile)

            fDistance = pHeatHaze.GetDistance()
            fwrite(fDistance, len(RwReal), 1, pFile)

            fwrite(pHeatHaze.HeatHazeData(), len(sNTL_HEATHAZE), 1, pFile)

        # light object
        iLightObjectNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityLightObject.size())
        fwrite(iLightObjectNum, len(RwInt32), 1, pFile)
        for i in range(0, iLightObjectNum):
            pLightObject = pNtlWorldSector.m_vecNtlPLEntityLightObject.at(i)

            eType: "RpLightType" = None
            eType = pLightObject.GetLightType()
            fwrite(eType, len(RpLightType), 1, pFile)

            bTemp: "RwBool" = None
            bTemp = pLightObject.IsRealLight()
            fwrite(bTemp, len(RwBool), 1, pFile)

            vTemp: "RwV3d" = None
            vTemp = pLightObject.GetPosition()
            fwrite(vTemp, len(RwV3d), 1, pFile)

            vTemp = *pLightObject.GetRotate()
            fwrite(vTemp, len(RwV3d), 1, pFile)

            rgbafTemp: "RwRGBAReal" = None
            rgbafTemp = pLightObject.GetColor()
            fwrite(rgbafTemp, len(RwRGBAReal), 1, pFile)

            fTemp: "RwReal" = None
            fTemp = pLightObject.GetRadius()
            fwrite(fTemp, len(RwReal), 1, pFile)

            fTemp = pLightObject.GetAngle()
            fwrite(fTemp, len(RwReal), 1, pFile)

            # CZ-LO
            bTemp = pLightObject.IsEnabledDecal()
            fwrite(bTemp, len(RwBool), 1, pFile)

            bTemp = pLightObject.IsEnabledWorldLight()
            fwrite(bTemp, len(RwBool), 1, pFile)

        # decal volume
        iDecalVolumeNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityDecalVolume.size())
        fwrite(iDecalVolumeNum, len(RwInt32), 1, pFile)
        for i in range(0, iDecalVolumeNum):
            pDecalVolume = pNtlWorldSector.m_vecNtlPLEntityDecalVolume.at(i)

            acTextureName = [None] * 128  # was RwChar[128]
            strcpy_s(acTextureName, 128, pDecalVolume.GetTextureName())
            fwrite(acTextureName, len(RwChar) * 128, 1, pFile)

            vTemp: "RwV3d" = None

            vTemp = pDecalVolume.GetPosition()
            fwrite(vTemp, len(RwV3d), 1, pFile)

            vTemp = *pDecalVolume.GetRotate()
            fwrite(vTemp, len(RwV3d), 1, pFile)

            vTemp = *pDecalVolume.GetScale()
            fwrite(vTemp, len(RwV3d), 1, pFile)


            clrTemp = *pDecalVolume.GetColor()
            fwrite(clrTemp, len(RwRGBA), 1, pFile)


            fTemp: "RwReal" = None

            fTemp = pDecalVolume.GetAppendOffset()
            fwrite(fTemp, len(RwReal), 1, pFile)

            fTemp = pDecalVolume.GetVisibleDist()
            fwrite(fTemp, len(RwReal), 1, pFile)

            uiTemp: "RwUInt32" = None
            uiTemp = pDecalVolume.GetDecalVolumeFlags()
            fwrite(uiTemp, len(RwUInt32), 1, pFile)

        # game property
        iGamePropertyNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityGameProperty.size())
        fwrite(iGamePropertyNum, len(RwInt32), 1, pFile)
        for i in range(0, iGamePropertyNum):
            pGameProperty = pNtlWorldSector.m_vecNtlPLEntityGameProperty.at(i)

            uiTemp: "RwUInt32" = None
            uiTemp = pGameProperty.GetShapeType()
            fwrite(uiTemp, len(RwUInt32), 1, pFile)

            vTemp: "RwV3d" = None
            vTemp = pGameProperty.GetPosition()
            fwrite(vTemp, len(RwV3d), 1, pFile)

            vTemp = pGameProperty.GetSize()
            fwrite(vTemp, len(RwV3d), 1, pFile)

            uiTemp = pGameProperty.GetGameProperty()
            fwrite(uiTemp, len(RwUInt32), 1, pFile)

        # dojo
        iDojoNum = RwInt32(pNtlWorldSector.m_vecNtlPLEntityDojo.size())

        fwrite(iDojoNum, len(RwInt32), 1, pFile)
        for i in range(0, iDojoNum):
            pDojo = pNtlWorldSector.m_vecNtlPLEntityDojo.at(i)

            vScale = *pDojo.GetScaleVector()
            vRot = *pDojo.GetRotate()
            vPos = pDojo.GetPosition()

            fwrite(vScale, len(RwV3d), 1, pFile)
            fwrite(vRot, len(RwV3d), 1, pFile)
            fwrite(vPos, len(RwV3d), 1, pFile)

            iDojoID = pDojo.GetDojoID()
            fFadeInTime = pDojo.GetFadeInTime()
            fFadeOutTime = pDojo.GetFadeOutTime()

            fwrite(iDojoID, len(RwInt32), 1, pFile)
            fwrite(fFadeInTime, len(RwReal), 1, pFile)
            fwrite(fFadeOutTime, len(RwReal), 1, pFile)

            acTemp = [None] * dPL_DOJO_RES_NAME_LEN  # was RwChar[dPL_DOJO_RES_NAME_LEN]
            for i in range(0, dPL_DOJO_MAX_LEVEL):
                strcpy_s(acTemp, dPL_DOJO_RES_NAME_LEN, pDojo.GetResObjectName(i))
                fwrite(acTemp, len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, pFile)
                strcpy_s(acTemp, dPL_DOJO_RES_NAME_LEN, pDojo.GetResEffectNameUp(i))
                fwrite(acTemp, len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, pFile)
                strcpy_s(acTemp, dPL_DOJO_RES_NAME_LEN, pDojo.GetResEffectNameDown(i))
                fwrite(acTemp, len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, pFile)

    NTL_RETURN(True)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
