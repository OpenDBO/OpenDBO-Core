# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLApi.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLApi.cpp` (696 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlPLAttach import *  # noqa: F403 (it is fine)
from NtlPLEntityFreeList import *  # noqa: F403 (it is fine)
from NtlResourceEffect import *  # noqa: F403 (it is fine)
from NtlEffectSystemFreeList import *  # noqa: F403 (it is fine)
from NtlPLAtomicSorter import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlPLResourcePack import *  # noqa: F403 (it is fine)
from NtlPLResourceScheduling import *  # noqa: F403 (it is fine)
from NtlPLEmblemMaker import *  # noqa: F403 (it is fine)
from NtlPLPalette import *  # noqa: F403 (it is fine)
from NtlDefaultItemData import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
import crtdbg  # surely this is on PyPI
HEAP_CHECK = lambda : do { if (not _CrtCheckMemory()) { OutputDebugStringA("HEAP CORRUPTION DETECTED at " __FILE__ "\n"); __debugbreak(); } } while(0)
# #else
HEAP_CHECK = lambda : ((void)0)
# #endif

def API_PLEffectCreate() -> "RwBool":
    CNtlEffectSystemFreeList.m_strClumpTexturePath = PATH_EFFECT_TEXTURE
    CNtlEffectSystemFreeList.m_UvAnimationFileManager.AddExt(".uva")
    CNtlEffectSystemFreeList.m_UvAnimationFileManager.LoadPath(PATH_EFFECT_RESOURCE)

    CNtlEffectSystemFreeList.Create()

    return True

def API_PLEffectDestroy() -> None:
    CNtlEffectSystemFreeList.Destroy()
    CNtlResourceScheduleManager.DeAllocFreeList()

def API_PLInit() -> "RwBool":
    CNtlPLGlobal.Init()
    if not CNtlPLEntityFreeList.AllocFreeList():
        return False

    if not CNtlPLAttach.AllocFreeList():
        return False

    if not CNtlResourceScheduleManager.AllocFreeList():
        return False

    if not API_PLEffectCreate():
        return False

    return True

def TexDictDestroyCB(texDict, __RWUNUSED__) -> "RwTexDictionary":
    RwTexDictionaryDestroy(texDict)

    return (texDict)

def API_PLTerminate() -> None:
    CNtlDefaultItemTable.GetInstance().Destroy()
    CNtlPLPalette.DestoryInstance()
    CNtlPLEmblemMaker.DestoryInstance()
    CNtlPLResourceManager.GetInstance().Destroy()
    API_PLEffectDestroy()
    CNtlPLEntityFreeList.DeAllocFreeList()
    CNtlPLAttach.DeAllocFreeList()
    CNtlPLGlobal.Terminate()
    CNtlResourceScheduleManager.DeAllocFreeList()

    # Destroy any existing texture dictionaries (so that lightmaps don't get mistakenly carried across from the old world to the new one)
    RwTexDictionaryForAllTexDictionaries(TexDictDestroyCB, None)

def API_PL_PathnameCreate(srcBuffer) -> "RwChar":
    dstBuffer: "RwChar" = None
    charToConvert: "RwChar" = None

    dstBuffer = RwMalloc(len(RwChar) * (rwstrlen(srcBuffer) + 1), rwID_NAOBJECT)

    if dstBuffer:
        rwstrcpy(dstBuffer, srcBuffer)

        while (charToConvert = rwstrchr(dstBuffer, '/')):
            *charToConvert = '\\'
        # #if 0
        while (charToConvert = rwstrchr(dstBuffer, ':')):
            *charToConvert = '\\'
        # #endif

    return dstBuffer

def API_PL_PathnameDestroy(buffer) -> None:
    if buffer:
        RwFree(buffer)

    return

def SafeLoadClump(stream) -> "RpClump":
    __try
        return RpClumpStreamRead(stream)
    __except(EXCEPTION_EXECUTE_HANDLER)
        buf = [None] * 256  # was char[256]
        sprintf_s(buf, "SafeLoadClump: exception 0x%08X at address\n", GetExceptionCode())
        OutputDebugStringA(buf)
        return None

def API_PL_LoadClump(filename) -> "RpClump":
    stream = None
    clump = None
    pathName: "RwChar" = None
    buf = None

    pathName = API_PL_PathnameCreate(filename)

    sPackFileData: "SPackResFileData" = None
    bPack = GetNtlResourcePackManager().LoadObject(filename, sPackFileData)

    if bPack:
        buf = RwUInt8(RwMalloc(sPackFileData.uiSize, rwMEMHINTDUR_GLOBAL))
        if buf and GetNtlResourcePackManager().ReadEntry(sPackFileData, buf):
            mem: "RwMemory" = None
            mem.start = buf
            mem.length = sPackFileData.uiSize
            stream = RwStreamOpen(rwSTREAMMEMORY, rwSTREAMREAD, mem)
        elif buf:
            RwFree(buf)
            buf = None
    else:
        stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, pathName)

    if stream:
        RwStreamFindChunk(stream, rwID_CLUMP, None, None)
        HEAP_CHECK()
        clump = SafeLoadClump(stream)
        HEAP_CHECK()
        RwStreamClose(stream, None)
        HEAP_CHECK()

    if buf:
        RwFree(buf)

    # logged before the path name is freed
    if clump == None:
        DBO_WARNING_MESSAGE("fail: pathName: " << pathName << " filename: " << filename)

    API_PL_PathnameDestroy(pathName)
    HEAP_CHECK()

    return clump

def API_PL_LoadUVAnimDict(strFullName) -> "RtDict":
    pDict = None
    pStream = None
    buf = None

    sPackFileData: "SPackResFileData" = None
    bPack = GetNtlResourcePackManager().LoadObject(strFullName, sPackFileData)
    if bPack:
        buf = RwUInt8(RwMalloc(sPackFileData.uiSize, rwMEMHINTDUR_GLOBAL))
        if buf and GetNtlResourcePackManager().ReadEntry(sPackFileData, buf):
            mem: "RwMemory" = None
            mem.start = buf
            mem.length = sPackFileData.uiSize
            pStream = RwStreamOpen(rwSTREAMMEMORY, rwSTREAMREAD, mem)
    else:
        pStream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, strFullName)

    if pStream:
        if RwStreamFindChunk(pStream, rwID_UVANIMDICT, None, None):
            pDict = RtDictSchemaStreamReadDict(RpUVAnimGetDictSchema(), pStream)
        RwStreamClose(pStream, None)

    if buf:
        RwFree(buf)

    return pDict

def API_PL_LoadAtomic(filename, pTexturePath) -> "RpAtomic":
    RwImageSetPath( pTexturePath )

    clump = API_PL_LoadClump( filename )

    if clump == None:
        return None

    if RpClumpGetNumAtomics( clump ) == 0:
        return None

    count = RpClumpGetNumAtomics( clump )

    # atomicList is now a direct RpAtomic* pointer (not RwLinkList) after the x64 struct refactor
    pAtomic = clump.atomicList

    pAtomic = RpAtomicClone( pAtomic )

    RpAtomicSetFrame( pAtomic, RwFrameCreate() )

    pGeometry = RpAtomicGetGeometry( pAtomic )
    if pGeometry == None:
        buf = [None] * 512  # was char[512]
        sprintf_s(buf, "API_PL_LoadAtomic: NULL geometry after loading %s\n", filename)
        OutputDebugStringA(buf)
    #	RpCollisionGeometryBuildData( pGeometry, NULL );

    RpClumpDestroy( clump )

    return pAtomic

def API_PL_DeleteAtomic(pAtomic) -> "RwBool":
    NTL_FUNCTION("API_PLDeleteAtomic")

    pFrame = RpAtomicGetFrame(pAtomic)
    RpAtomicSetFrame(pAtomic, None)
    RwFrameDestroy(pFrame)
    RpAtomicDestroy(pAtomic)

    NTL_RETURN(True)

def API_PL_TranslationAtomic(pAtomic, Pos, OpCombineType) -> "RwBool":
    pFrame = RpAtomicGetFrame(pAtomic)
    pFrame = RwFrameTranslate(pFrame, Pos, OpCombineType)
    RwFrameUpdateObjects(pFrame)

    return True

def API_PL_RotationAtomic(pAtomic, Rot, OpCombineType) -> "RwBool":
    pFrame = RpAtomicGetFrame(pAtomic)
    RwFrameRotate(pFrame, CNtlPLGlobal.m_vYAxisV3, Rot, OpCombineType)
    RwFrameUpdateObjects(pFrame)

    return True

def API_PL_AtomicGetTexture(pAtomic) -> "RwTexture":
    pGeometry = RpAtomicGetGeometry(pAtomic)
    pMaterial = RpGeometryGetMaterial(pGeometry, 0)

    return RpMaterialGetTexture(pMaterial)

def API_PL_AtomicSetTexture(pAtomic, pTexture) -> "RwBool":
    pGeometry = RpAtomicGetGeometry(pAtomic)
    pMaterial = RpGeometryGetMaterial(pGeometry, 0)

    RpMaterialSetTexture(pMaterial, pTexture)

    return True

def API_PL_AtomicSetGeoFlags(pAtomic, Flags) -> None:
    if not pAtomic:
        return

    pGeometry = RpAtomicGetGeometry(pAtomic)
    if not pGeometry:
        DBO_WARNING_MESSAGE("API_PL_AtomicSetGeoFlags: atomic has no geometry")
        return

    # opcional: verificar material apenas se necessário
    # RpMaterial* pMaterial = RpGeometryGetMaterial(pGeometry, 0);

    RpGeometrySetFlags(pGeometry, Flags)

def API_PL_AtomicGetMaterial(pAtomic) -> "RpMaterial":
    pGeometry = RpAtomicGetGeometry(pAtomic)

    return RpGeometryGetMaterial(pGeometry, 0)

def API_PL_DeleteTexture(pTexture) -> "RwBool":
    if pTexture:
        RwTextureDestroy(pTexture)

    return True

def API_PL_AtomicSetMaterialSetAlpha(pAtomic, AlphaValue) -> None:
    pMaterial = API_PL_AtomicGetMaterial(pAtomic)
    RGBATmp: "RwRGBA" = None
    memcpy(RGBATmp, RpMaterialGetColor(pMaterial), len(RwRGBA))
    RGBATmp.alpha = AlphaValue
    RpMaterialSetColor(pMaterial, RGBATmp)

def API_PL_8BColorClamp(pDst, Value) -> None:
    if (RwInt32)*pDst + Value < 0:
        *pDst = 0
        return
    elif (RwInt32)*pDst + Value > 255:
        *pDst = 255
        return

    *pDst = (RwInt32)*pDst + Value

def API_PL_1BColorClamp(pDst, Value) -> None:
    if *pDst + Value < 0.0:
        *pDst = 0
        return
    elif *pDst + Value > 1.0:
        *pDst = 1.0
        return

    *pDst = *pDst + Value

def API_PL_RasterSaveImage(pRaster, pszFileName, _Width, _Height) -> None:  #/< Raster占쏙옙 Image占쏙옙 占쏙옙占쏙옙(.png, .bmp)
    image: "RwImage" = None
    imageDst: "RwImage" = None
    RwInt32 x, y

    if pRaster:
        x = RwRasterGetWidth(pRaster)
        y = RwRasterGetHeight(pRaster)
        image = RwImageCreate(x, y, 32)
        imageDst = RwImageCreate(_Width, _Height, 32)

        if image:
            RwImageAllocatePixels(image)
            RwImageAllocatePixels(imageDst)
            RwImageSetFromRaster(image, RwRaster(pRaster))
            RwImageResample(imageDst, image)
            RwImageWrite(imageDst, pszFileName)
            RwImageDestroy(image)
            RwImageDestroy(imageDst)

#
# Raster占쏙옙 Image占쏙옙 占쏙옙占쏙옙占쏙옙 占싼댐옙.
# \param pRaster: Image占쏙옙 占쏙옙占쏙옙占쏙옙 Raster
# \param pszFileName: 저장할 파일 이름 확장명(.png, .bmp)에 따라서 저장이 된다.
def API_PL_RasterSaveImage(pRaster, pszFileName) -> None:
    image: "RwImage" = None
    RwInt32 x, y

    if pRaster:
        x = RwRasterGetWidth(pRaster)
        y = RwRasterGetHeight(pRaster)
        image = RwImageCreate(x, y, 32)
        if image:
            RwImageAllocatePixels(image)
            RwImageSetFromRaster(image, RwRaster(pRaster))
            RwImageWrite(image, pszFileName)
            RwImageDestroy(image)

#
# Camera占쏙옙 Target占쏙옙 Look At 占쏙옙 占쏙옙 占쌍듸옙占쏙옙 Camera占쏙옙 Matrix占쏙옙 占쏙옙占쏙옙占싼댐옙.
# Camera의 Up이 y가 -1이 위쪽이다. 조심해서 사용
def API_PL_CameraLookAt(pCamera, pSetCameraPos, pTarget, pSentInUp, fAtAxisRot=0.0 */) -> None:
    xInternalUp = [ 0.0, -1.0, 0.0 ]
    vUp: "RwV3d" = None
    pCameraFrame: "RwFrame" = None
    pCameraMatrix: "RwMatrix" = None

    if pSentInUp == None:
        vUp = xInternalUp
    else:
        vUp = *pSentInUp

    pCameraFrame = RwCameraGetFrame( pCamera )
    pCameraMatrix = RwFrameGetMatrix( pCameraFrame )

    *RwMatrixGetPos( pCameraMatrix ) = *pSetCameraPos

    RwV3dSubMacro( RwMatrixGetAt( pCameraMatrix ), pTarget, RwMatrixGetPos( pCameraMatrix ) )
    RwV3dNormalize( RwMatrixGetAt( pCameraMatrix ), RwMatrixGetAt( pCameraMatrix ) )

    if fAtAxisRot != 0.0:
        vAt: "RwV3d" = None
        RwV3dAssign(vAt, pCameraMatrix.at)
        pRot = RwMatrixCreate()
        RwMatrixRotate(pRot, vAt, fAtAxisRot, rwCOMBINEPOSTCONCAT)
        RwMatrixUpdate( pRot )
        RwV3dTransformVector(vUp, vUp, pRot)
        RwMatrixDestroy(pRot)

    RwV3dCrossProduct( RwMatrixGetRight( pCameraMatrix ),RwMatrixGetAt( pCameraMatrix ), vUp )
    RwV3dNormalize( RwMatrixGetRight( pCameraMatrix ), RwMatrixGetRight( pCameraMatrix ) )

    RwV3dCrossProduct( RwMatrixGetUp( pCameraMatrix ),RwMatrixGetAt( pCameraMatrix ),RwMatrixGetRight( pCameraMatrix ) )
    RwV3dNormalize( RwMatrixGetUp( pCameraMatrix ), RwMatrixGetUp( pCameraMatrix ) )

    RwMatrixUpdate( pCameraMatrix )
    RwFrameUpdateObjects( pCameraFrame )

def API_PL_CameraMatrixLookAt(pMat, pSetCameraPos, pTarget) -> None:
    xInternalUp = [ 0.0, -1.0, 0.0 ]
    pUp: "RwV3d" = None

    pUp = xInternalUp

    *RwMatrixGetPos( pMat ) = *pSetCameraPos

    RwV3dSubMacro( RwMatrixGetAt( pMat ), pTarget, RwMatrixGetPos( pMat ) )
    RwV3dNormalize( RwMatrixGetAt( pMat ), RwMatrixGetAt( pMat ) )

    RwV3dCrossProduct( RwMatrixGetRight( pMat ),RwMatrixGetAt( pMat ), pUp )
    RwV3dNormalize( RwMatrixGetRight( pMat ), RwMatrixGetRight( pMat ) )

    RwV3dCrossProduct( RwMatrixGetUp( pMat ),RwMatrixGetAt( pMat ),RwMatrixGetRight( pMat ) )
    RwV3dNormalize( RwMatrixGetUp( pMat ), RwMatrixGetUp( pMat ) )

    RwMatrixUpdate( pMat )

#
# 3D占쏙옙표占쏙옙 2D占쏙옙표占쏙옙 占쏙옙환占싼댐옙.
# \param v3DPos 占쏙옙환占쏙옙 3D占쏙옙표
# \param nWidth View占쏙옙 占쏙옙占쏙옙
# \param nHeight View占쏙옙 占쏙옙占쏙옙
# \param bOutSideReturn 占쏙옙 占쏙옙占쏙옙 TRUE占싱몌옙 카占쌨띰옙 占쌜울옙 占쌍댐옙 占쏙옙占싱너쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쌔댐옙. (占쏙옙占쏙옙트占쏙옙 False). 占쌕몌옙 占싱띰옙 3D占쏙옙표占쏙옙 카占쌨띰옙 占쏙옙占쏙옙占싱몌옙 (9999,9999)占쏙옙 占쏙옙환占싼댐옙.
# return 占쏙옙환占쏙옙 2D占쏙옙표. ((0,0)占싱몌옙 카占쌨띰옙 占쌜울옙 占쌍댐옙)
def API_PL_Calc3DPosTo2D(v3DPos, nWidth, nHeight, bOutSideReturn) -> "RwV2d":
    v2dReturn: "RwV2d" = None
    v2dReturn.x = 0.0
    v2dReturn.y = 0.0

    sphere: "RwSphere" = None
    sphere.center = *v3DPos
    sphere.radius = 1.0

    if not bOutSideReturn:
        if RwCameraFrustumTestSphere( CNtlPLGlobal.m_RwCamera, sphere ) == rwSPHEREOUTSIDE:
            return v2dReturn

    v2dPoint: "RwV3d" = None
    pViewMatrix = RwCameraGetViewMatrix( CNtlPLGlobal.m_RwCamera )
    RwV3dTransformPoints( v2dPoint, sphere.center, 1, pViewMatrix )

    if v2dPoint.z <= 0.0:  # z占쏙옙 占쏙옙占싱너쏙옙占싱몌옙 카占쌨띰옙 占쏙옙占쏙옙占쏙옙 占쌍댐옙. 占싱띰옙占쏙옙 (9999, 9999)占쏙옙 占쏙옙환占싼댐옙.
        v2dReturn.x = 9999.0
        v2dReturn.y = 9999.0
        return v2dReturn

    v2dPoint.x = ( v2dPoint.x / v2dPoint.z ) * nWidth
    v2dPoint.y = ( v2dPoint.y / v2dPoint.z ) * nHeight

    v2dReturn.x = v2dPoint.x + 0.5
    v2dReturn.y = v2dPoint.y + 0.5

    return v2dReturn

def API_PL_RenderWireMesh(atomic, data) -> "RpAtomic":
    geometry: "RpGeometry" = None

    geometry = RpAtomicGetGeometry(atomic)

    if geometry:
        interpPos = 1.0, invInterpPos = 0.0
        morphTarget: "RpMorphTarget" = None
        nkf: "RwInt32" = None
        triangle: "RpTriangle" = None
        vertPosStart = None
        vertPosEnd = None
        LTM: "RwMatrix" = None
        RwInt32 numTri, numImmVert, i
        imVertex: "RwIm3DVertex" = None
        Color = [0, 255, 255, 255]

        if data != None:
            Color = *(data)

        nkf = RpGeometryGetNumMorphTargets(geometry)
        numTri = RpGeometryGetNumTriangles(geometry)
        imVertex = RwMalloc(numTri * 6 * len(RwIm3DVertex), rwID_NAOBJECT)

        if nkf > 1:
            interp: "RpInterpolator" = None
            RwInt32 startMorphTarget, endMorphTarget

            interp = RpAtomicGetInterpolator(atomic)

            interpPos = RpInterpolatorGetValue(interp) / RpInterpolatorGetScale(interp)

            invInterpPos = 1.0 - interpPos

            startMorphTarget = RpInterpolatorGetStartMorphTarget(interp)
            endMorphTarget = RpInterpolatorGetEndMorphTarget(interp)

            morphTarget = RpGeometryGetMorphTarget(geometry, startMorphTarget)
            vertPosStart = RpMorphTargetGetVertices(morphTarget)

            morphTarget = RpGeometryGetMorphTarget(geometry, endMorphTarget)
            vertPosEnd = RpMorphTargetGetVertices(morphTarget)
        else:
            morphTarget = RpGeometryGetMorphTarget(geometry, 0)
            vertPosStart = RpMorphTargetGetVertices(morphTarget)

        triangle = RpGeometryGetTriangles(geometry)

        for i in range(0, numTri):
            RwUInt16 vert0, vert1, vert2
            vertPos = [None] * 3  # was RwV3d[3]

            RpGeometryTriangleGetVertexIndices(geometry, triangle, vert0, vert1, vert2)

            if nkf > 1:
                RwV3d tempVec1, tempVec2

                RwV3dScale(tempVec1, vertPosStart[vert0], invInterpPos)
                RwV3dScale(tempVec2, vertPosEnd[vert0], interpPos)
                RwV3dAdd(vertPos[0], tempVec1, tempVec2)

                RwV3dScale(tempVec1, vertPosStart[vert1], invInterpPos)
                RwV3dScale(tempVec2, vertPosEnd[vert1], interpPos)
                RwV3dAdd(vertPos[1], tempVec1, tempVec2)

                RwV3dScale(tempVec1, vertPosStart[vert2], invInterpPos)
                RwV3dScale(tempVec2, vertPosEnd[vert2], interpPos)
                RwV3dAdd(vertPos[2], tempVec1, tempVec2)

            else:
                vertPos[0] = vertPosStart[vert0]
                vertPos[1] = vertPosStart[vert1]
                vertPos[2] = vertPosStart[vert2]

            RwIm3DVertexSetPos(imVertex[i*6+0], vertPos[0].x, vertPos[0].y, vertPos[0].z)
            RwIm3DVertexSetRGBA (imVertex[i*6+0], Color.red, Color.green, Color.blue, Color.alpha)
            RwIm3DVertexSetPos(imVertex[i*6+1], vertPos[1].x, vertPos[1].y, vertPos[1].z)
            RwIm3DVertexSetRGBA(imVertex[i*6+1], Color.red, Color.green, Color.blue, Color.alpha)


            RwIm3DVertexSetPos(imVertex[i*6+2], vertPos[1].x, vertPos[1].y, vertPos[1].z)
            RwIm3DVertexSetRGBA(imVertex[i*6+2], Color.red, Color.green, Color.blue, Color.alpha)
            RwIm3DVertexSetPos(imVertex[i*6+3], vertPos[2].x, vertPos[2].y, vertPos[2].z)
            RwIm3DVertexSetRGBA(imVertex[i*6+3], Color.red, Color.green, Color.blue, Color.alpha)

            RwIm3DVertexSetPos(imVertex[i*6+4], vertPos[2].x, vertPos[2].y, vertPos[2].z)
            RwIm3DVertexSetRGBA(imVertex[i*6+4], Color.red, Color.green, Color.blue, Color.alpha)
            RwIm3DVertexSetPos(imVertex[i*6+5], vertPos[0].x, vertPos[0].y, vertPos[0].z)
            RwIm3DVertexSetRGBA(imVertex[i*6+5], Color.red, Color.green, Color.blue, Color.alpha)

            triangle += 1

        RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)
        RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

        i = 0
        numImmVert = numTri * 6
        LTM = RwFrameGetLTM(RpAtomicGetFrame(atomic))
        while numImmVert > DISPATCHSIZE:
            if RwIm3DTransform(imVertex[i], DISPATCHSIZE, LTM, 0):
                RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)

                RwIm3DEnd()

            numImmVert -= DISPATCHSIZE
            i += DISPATCHSIZE

        if RwIm3DTransform(imVertex[i], numImmVert, LTM, 0):
            RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)

            RwIm3DEnd()

        RwFree(imVertex)

    return atomic
