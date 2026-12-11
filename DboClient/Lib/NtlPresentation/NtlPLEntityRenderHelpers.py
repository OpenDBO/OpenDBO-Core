# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLEntityRenderHelpers.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLEntityRenderHelpers.cpp` (867 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLEntityRenderHelpers import *  # noqa: F403 (it is fine)
from NtlAtomic import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLMaterialExtWrapper import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
import string  # surely this is on PyPI

def SetToonDefaultAllAtomics(pAtomic, data) -> "RpAtomic":
    pData = data
    NTL_ASSERTE(pData != None)
    NTL_ASSERTE(pData.pToonInk != None)

    g = None
    g = RpToonGeometryGetToonGeo( RpAtomicGetGeometry(pAtomic) )
    if g != None:
        RpToonAtomicEnable(pAtomic)
        RpToonGeoSetSilhouetteInk(g, pData.pToonInk)

        if pData.pToonPaint:
            RpToonGeoSetPaint(g, pData.pToonPaint)

        if RpSkinGeometryGetSkin( RpAtomicGetGeometry(pAtomic)):
            RpSkinAtomicSetType(pAtomic, rpSKINTYPETOON)

        uiRenderFlag = RpNtlAtomicGetFlag(pAtomic)

        if uiRenderFlag & NTL_TOON_NOT_EDGE:
            renderCallback = RpNtlToonNotEdgeTwoSideCallBack
            RpAtomicSetRenderCallBack(pAtomic, renderCallback)
        elif uiRenderFlag & NTL_TOON_DETAIL_EDGE:
            renderCallback = RpNtlToonEdgeTwoSideCallBack
            RpAtomicSetRenderCallBack(pAtomic, renderCallback)

        if not (uiRenderFlag & NTL_TOON_NOT_EDGE) and not (uiRenderFlag & NTL_TOON_DETAIL_EDGE):
            renderCallback = RpD3D9ToonFastSilhouetteAtomicRenderCallback
            RpAtomicSetRenderCallBack(pAtomic, renderCallback)
    return pAtomic

def Helper_SetToonClump(pClump, pToonData) -> None:
    NTL_ASSERTE(pClump != None)
    RpClumpForAllAtomics(pClump, SetToonDefaultAllAtomics, pToonData)

def Helper_SetToonAtomic(pAtomic, pToonData) -> None:
    NTL_ASSERTE(pAtomic)

    g = None
    g = RpToonGeometryGetToonGeo( RpAtomicGetGeometry(pAtomic) )
    if g != None:
        RpToonAtomicEnable(pAtomic)
        RpToonGeoSetSilhouetteInk(g, pToonData.pToonInk)

        if pToonData.pToonPaint:
            RpToonGeoSetPaint(g, pToonData.pToonPaint)

        if RpSkinGeometryGetSkin( RpAtomicGetGeometry(pAtomic)):
            RpSkinAtomicSetType(pAtomic, rpSKINTYPETOON)

        uiRenderFlag = RpNtlAtomicGetFlag(pAtomic)

def GetCloneAtomicList(pAtomic, pData) -> "RpAtomic":
    pAtomicList = pData

    count = RpGeometryGetUserDataArrayCount(RpAtomicGetGeometry(pAtomic))
    pUserData = RpGeometryGetUserDataArray(RpAtomicGetGeometry(pAtomic), 0)
    chBuffer = RpUserDataArrayGetString(pUserData, 0)

    if count > 1:
        pAtomicData = NTL_NEW SEntityAtomicData
        pAtomicData.pData = RpAtomicClone(pAtomic)
        pAtomicData.bClone = True

        pFrame = RpAtomicGetFrame(pAtomic)
        if pFrame:
            pAtomicData.pFrame = RpAtomicGetFrame(pAtomic)
        pAtomicList.push_back(pAtomicData)

    return pAtomic

def GetAtomicList(pAtomic, pData) -> "RpAtomic":
    pAtomicList = pData

    count = RpGeometryGetUserDataArrayCount(RpAtomicGetGeometry(pAtomic))
    pUserData = RpGeometryGetUserDataArray(RpAtomicGetGeometry(pAtomic), 0)
    chBuffer = RpUserDataArrayGetString(pUserData, 0)

    if count > 1:
        pAtomicData = NTL_NEW SEntityAtomicData
        pAtomicData.pData = pAtomic

        pFrame = RpAtomicGetFrame(pAtomic)
        if pFrame:
            pAtomicData.pFrame = RpAtomicGetFrame(pAtomic)

        pAtomicList.push_back(pAtomicData)
    return pAtomic

def Helper_SetClumpAllAtomics(pClump, pVecAtomicList, bClone) -> None:
    if bClone:
        RpClumpForAllAtomics(pClump, GetCloneAtomicList, pVecAtomicList)
    else:
        RpClumpForAllAtomics(pClump, GetAtomicList, pVecAtomicList)


def Helper_DestroyAllAtomics(pAtomicList) -> None:
    for i in range(0, pAtomicList.size()):
        if (*pAtomicList)[i].bClone:
            pAtomic = (*pAtomicList)[i].pData
            RpAtomicDestroy(pAtomic)  #�̻��ϰ� ������ ����. �� �켱 �����ϰ� ���� �۾��� ����

        NTL_DELETE ((*pAtomicList)[i])

    pAtomicList.clear()

def GetRemoveDestoryAtomic(pAtomic, pData) -> "RpAtomic":
    pClump = RpAtomicGetClump (pAtomic)
    RpClumpRemoveAtomic(pClump, pAtomic)
    RpAtomicDestroy(pAtomic)

    return pAtomic

def Helper_RemoveClumpAllAtomics(pClump) -> None:
    RpClumpForAllAtomics(pClump, GetRemoveDestoryAtomic, None)

def Helper_SetAtomicAllMaterialSkinInfo(pAtomic) -> None:
    pGeom = RpAtomicGetGeometry(pAtomic)
    if pGeom:
        nMatCount = RpGeometryGetNumMaterials(pGeom)

        for m in range(0, nMatCount):
            pMaterial = RpGeometryGetMaterial(pGeom, m)
            if pMaterial:
                chMatName = Helper_MaterialName(pMaterial)
                if not chMatName:
                    continue

                chBuffer = [0,]
                if chMatName:
                    strcpy_s(chBuffer, chMatName)
                    for n in range(0, strlen(chBuffer)):
                        if chBuffer[n] == '_':
                            chBuffer[n] = 0
                            break


                # temporary; for human, namek skin_jacket are different from majin's one
                MajinCheck = False
                if pMaterial.texture:
                    str strTmp(RwChar(pMaterial.texture.name), 3)
                    if not strTmp.compare("A_M"):
                        MajinCheck = True

                if _stricmp(chBuffer, "skin") == 0:
                    # only majin skin_jacket is part of the armor, elsewhere it is real skin (no upgrade emuv on it)
                    if not _stricmp(chMatName, "skin_jacket") and MajinCheck:
                        # there would be armors here
                        NtlMatExtSetFlag(pMaterial, NtlMatExtGetFlag(pMaterial) | rpNTL_MATERIAL_MIXED)

                    NtlMatExtSetFlag(pMaterial, NtlMatExtGetFlag(pMaterial) | rpNTL_MATERIAL_SKIN_COLOR)
                elif _stricmp(chBuffer, "hair") == 0:
                    NtlMatExtSetFlag(pMaterial, NtlMatExtGetFlag(pMaterial) | rpNTL_MATERIAL_HEAD_COLOR)
                elif _stricmp(chMatName, "dogi_belt") == 0:
                    NtlMatExtSetFlag(pMaterial, NtlMatExtGetFlag(pMaterial) | rpNTL_MATERIAL_BELT_COLOR)
                elif _stricmp(chMatName, "dogi_emblem") == 0:
                    NtlMatExtSetFlag(pMaterial, NtlMatExtGetFlag(pMaterial) | rpNTL_MATERIAL_EMBLEM)
                elif _stricmp(chMatName, "dogi_pants") == 0:
                    NtlMatExtSetFlag(pMaterial, NtlMatExtGetFlag(pMaterial) | rpNTL_MATERIAL_DOGI_PANTS)
                elif _stricmp(chMatName, "dogi_skirt") == 0:
                    NtlMatExtSetFlag(pMaterial, NtlMatExtGetFlag(pMaterial) | rpNTL_MATERIAL_DOGI_SKIRT)
                elif _stricmp(chMatName, "Costume_Emblem") == 0:
                    NtlMatExtSetFlag(pMaterial, NtlMatExtGetFlag(pMaterial) | rpNTL_MATERIAL_COSTUME_EMBLEM)
                else:
                    # there would be armors here
                    NtlMatExtSetFlag(pMaterial, NtlMatExtGetFlag(pMaterial) | rpNTL_MATERIAL_MIXED)

def Helper_SetToonAtomicRender(pAtomic, pToonData) -> None:
    NTL_ASSERTE(pAtomic)

    g = None
    g = RpToonGeometryGetToonGeo( RpAtomicGetGeometry(pAtomic) )
    if g != None:
        RpToonGeoSetSilhouetteInk(g, pToonData.pToonInk)
        if pToonData.pToonPaint:
            RpToonGeoSetPaint(g, pToonData.pToonPaint)

def SetHierarchyForSkinAtomic(atomic, data) -> "RpAtomic":
    RpSkinAtomicSetHAnimHierarchy(atomic, data)
    return atomic

def Helper_SetHierarchyClumpSkin(pClump, pHierarchy) -> None:
    NTL_ASSERTE(pClump != None)
    NTL_ASSERTE(pHierarchy != None)
    RpClumpForAllAtomics( pClump, SetHierarchyForSkinAtomic, pHierarchy)

def GetChildFrameHierarchy(frame, data) -> "RwFrame":
    hierarchy = *data

    hierarchy = RpHAnimFrameGetHierarchy(frame)
    if hierarchy == None:
        RwFrameForAllChildren(frame, GetChildFrameHierarchy, data)

        return frame

    *data = hierarchy

    return None

def Helper_GetHierarchyClump(pClump) -> "RpHAnimHierarchy":
    NTL_ASSERTE(pClump != None)
    pHierarchy = None

    RwFrameForAllChildren( RpClumpGetFrame(pClump), GetChildFrameHierarchy, (void *)&pHierarchy)

    return pHierarchy

def Helper_BoneName(pFrame) -> "RwChar":
    pUserData = RwFrameGetUserDataArray(pFrame, 0)
    if pUserData != None:
        chBuffer = RpUserDataArrayGetString(pUserData, 0)
        if chBuffer != None:
            return chBuffer
    return None

def Helper_AtomicName(pAtomic) -> "RwChar":
    count = RpGeometryGetUserDataArrayCount(RpAtomicGetGeometry(pAtomic))
    pUserData = RpGeometryGetUserDataArray(RpAtomicGetGeometry(pAtomic), 0)
    chBuffer = RpUserDataArrayGetString(pUserData, 0)
    if chBuffer != None:
        return chBuffer

    return None

def Helper_MaterialName(pMaterial) -> "RwChar":
    pUserData = RpMaterialGetUserDataArray(pMaterial, 0)
    if not pUserData:
        return None

    chBuffer = RpUserDataArrayGetString(pUserData, 0)
    if chBuffer != None:
        return chBuffer

    return None

def AlphaTestPalettizedTexture(raster) -> "RwBool":
    image = None
    RwInt32 width, height, depth

    #
    # Create a device-independent image from the texture's
    # device-dependent raster...

    width = RwRasterGetWidth(raster)
    height = RwRasterGetHeight(raster)
    depth = RwRasterGetDepth(raster)

    image = RwImageCreate(width, height, depth)
    if image:
        palette = None
        RwInt32 paletteSize, i

        RwImageAllocatePixels(image)
        RwImageSetFromRaster(image, raster)

        #
        # Run through the palette entries looking for an alpha
        # value less than 255...
        palette = RwImageGetPalette(image)

        paletteSize = 1 << depth

        for i in range(0, paletteSize):
            if palette.alpha < 255:
                #
                # One of the palette alphas is less than 255 so we
                # can stop checking the remaining entries...
                RwImageDestroy(image)

                return True

            palette += 1

        RwImageDestroy(image)

    return False

RwBool: "static" = None
def AlphaTestTrueColorTexture(raster):
    image: "RwImage" = None
    RwInt32 width, height

    #
    # Create a device-independent image from the texture's
    # device-dependent raster...

    width = RwRasterGetWidth(raster)
    height = RwRasterGetHeight(raster)

    image = RwImageCreate(width, height, 32)
    if image:
        RwInt32 x, y
        imagePixels: "RwUInt8" = None
        currentPixel: "RwUInt32" = None

        RwImageAllocatePixels(image)
        RwImageSetFromRaster(image, raster)
        imagePixels = RwImageGetPixels(image)

        #
        # Run through the pixel data looking for an alpha
        # value less than 255...
        for y in range(0, height):
            currentPixel = imagePixels

            for x in range(0, width):
                pixel: "RwUInt32" = None
                alpha: "RwUInt8" = None

                #
                # Pixel format for RwImage:
                # Red: bits 0 - 7
                # Green: bits 8 - 15
                # Blue: bits 16 - 23
                # Alpha: bits 24 - 31
                pixel = *currentPixel
                alpha = ((pixel >> 24) & 0xFF)

                if alpha < 255:
                    #
                    # One of the image's pixel alpha value is less than
                    # 255 so we can stop checking the remaining pixels...
                    RwImageDestroy(image)

                    return True

                currentPixel += 1

            #
            # Jump to the beginning of the next pixel row...
            imagePixels += RwImageGetStride(image)

        RwImageDestroy(image)

    return False

def Helper_AtomicTestAlpha(pAtomic) -> "RwBool":
    NTL_ASSERTE(pAtomic)

    pGeometry = RpAtomicGetGeometry(pAtomic)
    if RpGeometryGetFlags(pGeometry) & rpGEOMETRYPRELIT:
        color: "RwRGBA" = None
        i: "RwInt32" = None

        color = RpGeometryGetPreLightColors(pGeometry)

        i = RpGeometryGetNumVertices(pGeometry)-1

        while i >= 0:
            if color[i].alpha < 255:
                return True

            i -= 1

    nMatNum = RpGeometryGetNumMaterials(pGeometry)

    for i in range(0, nMatNum):
        pMaterial = RpGeometryGetMaterial(pGeometry, i)

        pColor = RpMaterialGetColor(pMaterial)

        if pColor.alpha < 255:
            return True

        pTexture: "RwTexture" = None
        pTexture = RpMaterialGetTexture(pMaterial)

        pRaster: "RwRaster" = None
        nRasterFormat: "RwInt32" = None

        pRaster = RwTextureGetRaster(pTexture)
        nRasterFormat = RwRasterGetFormat(pRaster)


        if (nRasterFormat & rwRASTERFORMATPIXELFORMATMASK) == rwRASTERFORMAT8888 or (nRasterFormat & rwRASTERFORMATPIXELFORMATMASK) == rwRASTERFORMAT4444 or (nRasterFormat & rwRASTERFORMATPIXELFORMATMASK) == rwRASTERFORMAT1555:
            if (nRasterFormat & rwRASTERFORMATPAL4) or (nRasterFormat & rwRASTERFORMATPAL8):
                return AlphaTestPalettizedTexture(pRaster)
            else:
                return AlphaTestTrueColorTexture(pRaster)


    return False

def GetChildFrame(pFrame, pData) -> "RwFrame":
    pTable = pData

    pUserData = RwFrameGetUserDataArray(pFrame, 0)
    if pUserData != None:
        chBuffer = RpUserDataArrayGetString(pUserData, 0)
        if chBuffer != None:
            (*pTable)[chBuffer] = pFrame
        RwFrameForAllChildren(pFrame, GetChildFrame, pData)

    return pFrame

def IsArmorType(pAtomic, pData) -> "RpAtomic":
    pUser = RwBool(pData)

    if *pUser:
        return pAtomic

    pGeom = RpAtomicGetGeometry(pAtomic)
    if pGeom:
        nMatCount = RpGeometryGetNumMaterials(pGeom)

        for m in range(0, nMatCount):
            pMaterial = RpGeometryGetMaterial(pGeom, m)
            if pMaterial:
                if NtlMatExtGetFlag(pMaterial) & rpNTL_MATERIAL_MIXED:
                    *pUser = True

    return pAtomic

def Helper_IsArmorType(pClump) -> "RwBool":
    UserFlag = False
    RpClumpForAllAtomics(pClump, IsArmorType, UserFlag)

    return UserFlag

def Helper_GetBoneList(pClump, pFrame) -> "RwBool":
    RwFrameForAllChildren( RpClumpGetFrame(pClump), GetChildFrame, pFrame)

    if pFrame.size() == 0:
        return False

    return True


def AtomicAddBoundingSphere(atomic, data) -> "RpAtomic":
    clumpSphere = (data)
    atomicSphere = RpAtomicGetBoundingSphere(atomic)
    atomicLTM = RwFrameGetLTM(RpAtomicGetFrame(atomic))

    vLength = clumpSphere.center - atomicLTM.pos
    fLength = RwV3dLength(vLength)
    fLength += atomicSphere.radius

    clumpSphere.radius = max(clumpSphere.radius, fLength)

    return atomic

def Helper_ClumpCalcBoundingSphere(pClump, pSphere) -> None:
    clumpLTM = RwFrameGetLTM(RpClumpGetFrame(pClump))

    pSphere.center = clumpLTM.pos
    pSphere.radius = 0.0
    RpClumpForAllAtomics(pClump, AtomicAddBoundingSphere, pSphere)


iMaxVertexCount = 100
def Helper_ClumpBoundingSphereRender(pClump, pSphere) -> None:
    imVertex = [None] * iMaxVertexCount + 1  # was RwIm3DVertex[iMaxVertexCount + 1]
    center: "RwV3d" = None
    i: "RwInt32" = None
    RwReal radius, constant


    ltm: "RwMatrix" = None

    ltm = RwFrameGetLTM(RpClumpGetFrame(pClump))

    RwV3dTransformPoint(center, &(pSphere.center), ltm)

    radius = pSphere.radius

    constant = 2.0 * rwPI / iMaxVertexCount

    for i in range(0, iMaxVertexCount+1):
        point: "RwV3d" = None

        point.x = center.x + radius * RwCos(i * constant)
        point.y = center.y + radius * RwSin(i * constant)
        point.z = center.z

        RwIm3DVertexSetPos(imVertex[i], point.x, point.y, point.z)
        RwIm3DVertexSetRGBA(imVertex[i], 196, 196, 0, 255)

    RwRenderStateSet(rwRENDERSTATESHADEMODE, rwSHADEMODEFLAT)
    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)

    if RwIm3DTransform(imVertex, iMaxVertexCount + 1, None, rwIM3D_ALLOPAQUE):
        RwIm3DRenderPrimitive(rwPRIMTYPEPOLYLINE)

        RwIm3DEnd()

    RwRenderStateSet(rwRENDERSTATESHADEMODE, rwSHADEMODEGOURAUD)

    return


def Helper_ClumpWorldBoundingSphereRender(pSphere, byR, byG, byB, byA) -> None:
    imVertex = [None] * iMaxVertexCount + 1  # was RwIm3DVertex[iMaxVertexCount + 1]
    center: "RwV3d" = None
    i: "RwInt32" = None
    RwReal radius, constant

    center.x = pSphere.center.x
    center.y = pSphere.center.y
    center.z = pSphere.center.z

    radius = pSphere.radius

    constant = 2.0 * rwPI / iMaxVertexCount

    for i in range(0, iMaxVertexCount+1):
        point: "RwV3d" = None

        point.x = center.x + radius * RwCos(i * constant)
        point.y = center.y + radius * RwSin(i * constant)
        point.z = center.z

        RwIm3DVertexSetPos(imVertex[i], point.x, point.y, point.z)
        RwIm3DVertexSetRGBA(imVertex[i], byR, byG, byB, byA)

    RwRenderStateSet(rwRENDERSTATESHADEMODE, rwSHADEMODEFLAT)
    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)

    if RwIm3DTransform(imVertex, iMaxVertexCount + 1, None, rwIM3D_ALLOPAQUE):
        RwIm3DRenderPrimitive(rwPRIMTYPEPOLYLINE)

        RwIm3DEnd()

    RwRenderStateSet(rwRENDERSTATESHADEMODE, rwSHADEMODEGOURAUD)

    return

@dataclass  # was a struct
class sSIMPLE_MATERIAL:
    self._SimpleMaterial: "RwBool" = None

@dataclass  # was a struct
class sEMUV_TMP:
    self._pTexMap: "RwTexture" = None
    self._pTexMat: "RwMatrix" = None
    self._EMUVWorking: "RwBool" = None

def ResetClumpAllAtomicsEMUV(pAtomic, data) -> "RpAtomic":
    pGeom = RpAtomicGetGeometry(pAtomic)
    if pGeom:
        nMatCount = RpGeometryGetNumMaterials(pGeom)

        for m in range(0, nMatCount):
            pMaterial = RpGeometryGetMaterial(pGeom, m)
            if pMaterial:
                RpNtlMaterialExtSetFlag(pMaterial, RpNtlMaterialExtGetFlag(pMaterial) & ~rpNTL_MATERIAL_EMUV)

    return pAtomic

def SetClumpAllAtomicsEMUV(pAtomic, data) -> "RpAtomic":
    pGeom = RpAtomicGetGeometry(pAtomic)
    if pGeom:
        nMatCount = RpGeometryGetNumMaterials(pGeom)

        for m in range(0, nMatCount):
            pMaterial = RpGeometryGetMaterial(pGeom, m)
            if pMaterial:
                pUser = sEMUV_TMP(data)

                if pUser._EMUVWorking:
                    if NtlMatExtGetFlag(pMaterial) & rpNTL_MATERIAL_MIXED:
                        RpNtlMaterialExtSetFlag(pMaterial, RpNtlMaterialExtGetFlag(pMaterial) | rpNTL_MATERIAL_EMUV)
                else:
                    if NtlMatExtGetFlag(pMaterial) & rpNTL_MATERIAL_MIXED:
                        RpNtlMaterialExtSetFlag(pMaterial, RpNtlMaterialExtGetFlag(pMaterial) & ~rpNTL_MATERIAL_EMUV)

                RpNtlMaterialExtSetUVTexture(pMaterial, pUser._pTexMap)
                RpNtlMaterialExtSetUVTransform(pMaterial, pUser._pTexMat)

    return pAtomic

def SetClumpAllAtomicsSimpleMaterial(pAtomic, data) -> "RpAtomic":
    pGeom = RpAtomicGetGeometry(pAtomic)
    if pGeom:
        nMatCount = RpGeometryGetNumMaterials(pGeom)

        for m in range(0, nMatCount):
            pMaterial = RpGeometryGetMaterial(pGeom, m)
            if pMaterial:
                pUser = sSIMPLE_MATERIAL(data)

                if pUser._SimpleMaterial:
                    RpNtlMaterialExtSetFlag(pMaterial, RpNtlMaterialExtGetFlag(pMaterial) | rpNTL_MATERIAL_SIMPLEMATERIAL)
                else:
                    RpNtlMaterialExtSetFlag(pMaterial, RpNtlMaterialExtGetFlag(pMaterial) & ~rpNTL_MATERIAL_SIMPLEMATERIAL)

    return pAtomic

def Helper_ResetClumpAllAtomicsEMUV(pClump) -> None:
    RpClumpForAllAtomics(pClump, ResetClumpAllAtomicsEMUV, None)

def Helper_SetClumpAllAtomicsEMUV(pClump, _pTexMap, _pTexMat, _EMUVWorking) -> None:
    Param: "sEMUV_TMP" = None
    Param._pTexMap = _pTexMap
    Param._pTexMat = _pTexMat
    Param._EMUVWorking = _EMUVWorking

    RpClumpForAllAtomics(pClump, SetClumpAllAtomicsEMUV, Param)

def Helper_SetClumpAllAtomicsSimpleMaterial(pClump, _SimpleMaterial) -> None:
    Param: "sSIMPLE_MATERIAL" = None
    Param._SimpleMaterial = _SimpleMaterial

    RpClumpForAllAtomics(pClump, SetClumpAllAtomicsSimpleMaterial, Param)

def Helper_IsToonClump(pClump) -> "RwBool":
    if not pClump:
        return False

    vecAtomic: "ENTITY_ATOMIC_VEC" = None
    Helper_SetClumpAllAtomics(pClump, vecAtomic)
    pToonGeo = None
    for each(SEntityAtomicData* pData in vecAtomic)
        if pData.pData:
            pToonGeo = RpToonGeometryGetToonGeo( RpAtomicGetGeometry(pData.pData))
            if pToonGeo and RpSkinGeometryGetSkin( RpAtomicGetGeometry(pData.pData)):
                return True

    return False

def Helper_GetEnvMapAtomic(pClump) -> "RpAtomic":
    vecAtomic: "ENTITY_ATOMIC_VEC" = None
    Helper_SetClumpAllAtomics(pClump, vecAtomic)
    for each(SEntityAtomicData* pData in vecAtomic)
        if RpNtlAtomicGetFlag(pData.pData) & NTL_ENVMAP_TEX:
            return pData.pData

    return None
