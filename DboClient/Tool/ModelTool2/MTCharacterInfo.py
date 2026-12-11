# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/MTCharacterInfo.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/MTCharacterInfo.cpp` (766 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlText import *  # noqa: F403 (it is fine)
from NtlAtomic import *  # noqa: F403 (it is fine)
from ModelToolApplication import *  # noqa: F403 (it is fine)
from MTCharacterInfo import *  # noqa: F403 (it is fine)

SToonData CMTClump.m_ToonData  #/< Toon에 사용될 객체
int CMTClump.m_nTotalVertices = 0
int CMTClump.m_nTotalTriangels = 0
RpAtomic* CMTClump.m_pTempAtomic = None

def __init__(self):
    m_fClumpWidth = 0.0
    m_fClumpHeight = 0.0
    m_fClumpDepth = 0.0
    m_pTempAtomic = None
    m_bVisible = True
    m_pClump = None
    m_pResourceClump = None
    ZeroMemory(m_strClumpName, len(m_strClumpName))

def __del__(self):
    Destroy()

#////////////////////////////////////////////////////////////////////////
# CallBack 함수 설정
#////////////////////////////////////////////////////////////////////////
def GetClumpAllAtomics(self, pAtomic, pData) -> "RpAtomic":
    pTable = pData

    count = RpGeometryGetUserDataArrayCount(RpAtomicGetGeometry(pAtomic))
    pUserData = RpGeometryGetUserDataArray(RpAtomicGetGeometry(pAtomic), 0)
    chBuffer = RpUserDataArrayGetString(pUserData, 0)

    Helper_SetAtomicAllMaterialSkinInfo(pAtomic)

    if count > 1:
        (*pTable)[chBuffer] = pAtomic

    # 화면에 표시될 정보들을 설정한다.
    pGeom = RpAtomicGetGeometry(pAtomic)
    if pGeom:
        m_nTotalTriangels += RpGeometryGetNumTriangles(pGeom)
        m_nTotalVertices += RpGeometryGetNumVertices(pGeom)

    return pAtomic

def GetChildFrame(self, pFrame, pData) -> "RwFrame":
    pTable = pData

    pUserData = RwFrameGetUserDataArray(pFrame, 0)
    if pUserData != None:
        chBuffer = RpUserDataArrayGetString(pUserData, 0)
        if chBuffer != None:
            (*pTable)[chBuffer] = pFrame
        RwFrameForAllChildren(pFrame, GetChildFrame, pData)

    return pFrame

def GetAllMaterials(self, material, pData) -> "RpMaterial":
    pThisCharInfo = pData

    pUserData = RpMaterialGetUserDataArray(material, 0)

    if pUserData != None:
        chBuffer = RpUserDataArrayGetString(pUserData, 0)
        if chBuffer != None:
            pThisCharInfo.m_mapMaterialtable[chBuffer] = material

            # Material - Atomic Map을 만든다.
            pThisCharInfo.m_mapMaterialAtomicTable[material] = m_pTempAtomic
    return material
#////////////////////////////////////////////////////////////////////////


def Load(self, szFileName) -> "RwBool":
    USES_CONVERSION

    if not szFileName:
        return False

    if m_pResourceClump:
        Destroy()

    m_pResourceClump = CNtlPLResourceManager.GetInstance().LoadClump(szFileName, CModelToolApplication.GetInstance().GetTexturePath())
    if not m_pResourceClump:
        return False

    m_pClump = m_pResourceClump.GetClump()
    if not m_pClump:
        return False

    sprintf_s(m_strClumpName, 1024, "%s", szFileName)

    SetClumpInfo()
    SetCartoon()

    # world에 clump를 추가한다.
    RpWorldAddClump(CNtlPLGlobal.m_pRpWorld, m_pClump)

    return True

def Save(self, szFileName) -> "RwBool":
    if not szFileName or not m_pClump:
        return False

    # the model may only be in the pack: its folder may not be on disk
    CreateFolderForFile(szFileName)

    pStream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMWRITE, szFileName)
    if not pStream:
        return False

    bWritten = (RpClumpStreamWrite(m_pClump, pStream) != None)
    RwStreamClose(pStream, None)

    return bWritten

#
# clump의 정보 테이블을 생성한다.
# \param pClump 정보를 생성할 clump
# return 성공 유무
def Create(self, pClump, szClumpName) -> "RwBool":
    NTL_PRE(pClump)

    if m_pResourceClump:
        Destroy()

    m_pClump = pClump
    sprintf_s(m_strClumpName, 1024, "%s", szClumpName)

    SetClumpInfo()  # Clump 내부 정보 생성

    return True

def Destroy(self) -> None:
    m_mapFrameTable.clear()
    m_mapMaterialtable.clear()
    m_mapAtomicTable.clear()
    m_mapMaterialAtomicTable.clear()

    for i in range(0, m_vMultiTexture.size()):
        if m_vMultiTexture[i]:
            CNtlPLResourceManager.GetInstance().UnLoadTexture(m_vMultiTexture[i])
            m_vMultiTexture[i] = None

    ClearBB()

    if m_pResourceClump:
        RpWorldRemoveClump(CNtlPLGlobal.m_pRpWorld, m_pClump)
        CNtlPLResourceManager.GetInstance().UnLoad(m_pResourceClump)
        m_pClump = None
        m_pResourceClump = None

def SetClumpInfo(self) -> None:
    NTL_PRE(m_pClump)

    m_nTotalTriangels = 0
    m_nTotalVertices = 0

    # 모든 Atomic을 맵에 담는다.
    RpClumpForAllAtomics(m_pClump, GetClumpAllAtomics, m_mapAtomicTable)
    # 모든 Frame을 맵에 답는다.
    RwFrameForAllChildren(RpClumpGetFrame(m_pClump), GetChildFrame, m_mapFrameTable)

    # 모든 Material을 맵에 담는다.
    pGeom = None
    mapIter: "ATOMIC_TABLE_ITER" = None
    for mapIter in range(m_mapAtomicTable.begin(), m_mapAtomicTable.end()):
        pGeom = RpAtomicGetGeometry(mapIter.second)
        if pGeom:
            # 현재 Atomic 포인터를 저장한다.
            m_pTempAtomic = mapIter.second

            # Material - Atomic 세트를 만들기 위해서 this 포인터를 넘겨준다.
            RpGeometryForAllMaterials(pGeom, GetAllMaterials, self)

            # 머테리얼 렌더링 파이프라인을 설정한다.
            nMatCount = RpGeometryGetNumMaterials(pGeom)
            for i in range(0, nMatCount):
                pMaterial = RpGeometryGetMaterial(pGeom, i)
                if pMaterial:
                    sColor: "RwRGBA" = None
                    sColor.red = 255
                    sColor.green = 255
                    sColor.blue = 255
                    sColor.alpha = 255
                    RpNtlMaterialExtSetSkinColor(pMaterial, sColor)

                    # get through the proper renderpipe
                    RpNtlMaterialSetRenderCB(pMaterial, CNtlPLCharacter.fpRenderCB)

    # 높이와 넓이를 갱신한다.
    UpdateHeightWidth()


def UpdateHeightWidth(self) -> None:
    m_fClumpWidth = 0.0
    m_fClumpHeight = 0.0

    # 바운딩 박스를 만들어서 계산한다.
    boundingBox: "RwBBox" = None
    boundingBox.sup.x = boundingBox.sup.y = boundingBox.sup.z = -RwRealMAXVAL
    boundingBox.inf.x = boundingBox.inf.y = boundingBox.inf.z = RwRealMAXVAL

    it: "ATOMIC_TABLE_ITER" = None
    for it in range(m_mapAtomicTable.begin(), m_mapAtomicTable.end()):
        pAtomic = it.second
        if not pAtomic:
            continue

        pGeom = None
        vertIn = None, *vertOut = None
        numVerts = 0
        transForm: "RwMatrix" = None

        pGeom = RpAtomicGetGeometry(pAtomic)
        numVerts = RpGeometryGetNumVertices(pGeom)

        # Vertex positions in atomic local-space
        vertIn = RpMorphTargetGetVertices(RpGeometryGetMorphTarget(pGeom, 0))

        vertOut = RwV3d[numVerts]

        transForm = *RwFrameGetLTM(RpAtomicGetFrame(pAtomic))

        RwV3dTransformPoints(vertOut, vertIn, numVerts, transForm)

        for i in range(0, numVerts):
            RwBBoxAddPoint(boundingBox, vertOut[i])

        del vertOut

    m_bboxCharacter = boundingBox
    m_fClumpWidth = boundingBox.sup.x - boundingBox.inf.x
    m_fClumpHeight = boundingBox.sup.y - boundingBox.inf.y
    m_fClumpDepth = boundingBox.sup.z - boundingBox.inf.z

def GetAtomicByName(self, chAtomicName) -> "RpAtomic":
    atomicName = chAtomicName

    if m_mapAtomicTable.find(atomicName) == m_mapAtomicTable.end():
        return None

    return m_mapAtomicTable[atomicName]

def GetAtomicByMaterial(self, pMaterial) -> "RpAtomic":
    if not pMaterial:
        return None

    if m_mapMaterialAtomicTable.find(pMaterial) == m_mapMaterialAtomicTable.end():
        return None

    return m_mapMaterialAtomicTable[pMaterial]


def GetMaterialByName(self, chMaterialName) -> "RpMaterial":
    materialName = chMaterialName

    if m_mapMaterialtable.find(materialName) == m_mapMaterialtable.end():
        return None

    return m_mapMaterialtable[materialName]


def GetFrameByName(self, chFrameName) -> "RwFrame":
    frameName = chFrameName

    if m_mapFrameTable.find(chFrameName) == m_mapFrameTable.end():
        return None

    return m_mapFrameTable[frameName]


def DisplayInfo(self, pCharSet) -> None:
    if not pCharSet:
        return

    caption = [0,]

    # Atomic 개수
    RsSprintf(caption, RWSTRING("Atomics : %d"),m_mapAtomicTable.size())
    RsCharsetPrint(pCharSet, caption, 0, -4, rsPRINTPOSBOTTOMRIGHT)

    # Triangle 개수
    RsSprintf(caption, RWSTRING("Triangels : %d"), m_nTotalTriangels)
    RsCharsetPrint(pCharSet, caption, 0, -3, rsPRINTPOSBOTTOMRIGHT)

    # vertices 개수
    RsSprintf(caption, RWSTRING("Vertices : %d"), m_nTotalVertices)
    RsCharsetPrint(pCharSet, caption, 0, -2, rsPRINTPOSBOTTOMRIGHT)

    # 넓이와 높이
    RsSprintf(caption, RWSTRING("Hieght : %.2f (m)"), m_fClumpHeight)
    RsCharsetPrint(pCharSet, caption, 0, -1, rsPRINTPOSBOTTOMRIGHT)
    RsSprintf(caption, RWSTRING("Width : %.2f (m)"), m_fClumpWidth)
    RsCharsetPrint(pCharSet, caption, 0, 0, rsPRINTPOSBOTTOMRIGHT)


def RemoveAtomic(self, chAtomicName) -> "RwBool":
    NTL_PRE(chAtomicName)

    pAtomic = GetAtomicByName(chAtomicName)
    if not pAtomic:
        return False

    RpClumpRemoveAtomic(m_pClump, pAtomic)
    RpSkinAtomicSetHAnimHierarchy(pAtomic, None)

    RpWorldRemoveAtomic(CNtlPLGlobal.m_pRpWorld, pAtomic)
    RpAtomicDestroy(pAtomic)

    return True

def GetAtomicNames(self) -> "list":
    list vAtomicNames

    mapIt: "ATOMIC_TABLE_ITER" = None
    for mapIt in range(m_mapAtomicTable.begin(), m_mapAtomicTable.end()):
        atomicName = (mapIt.first).c_str()
        vAtomicNames.push_back(atomicName)

    return vAtomicNames

def GetMaterialNames(self) -> "list":
    list vMaterialNames

    mapIt: "MATERIAL_TABLE_ITER" = None
    for mapIt in range(m_mapMaterialtable.begin(), m_mapMaterialtable.end()):
        chMaterialName = (mapIt.first).c_str()
        vMaterialNames.push_back(chMaterialName)

    return vMaterialNames

def SetViewEdge(self, bVisible) -> None:
    if not m_pClump:
        return

    it: "ATOMIC_TABLE_ITER" = None
    for it in range(m_mapAtomicTable.begin(), m_mapAtomicTable.end()):
        pAtomic = it.second
        if pAtomic:
            flag = RpNtlAtomicGetFlag(pAtomic)

            if not bVisible:
                flag |= NTL_TOON_NOT_EDGE
            elif flag & NTL_TOON_NOT_EDGE:
                flag ^= NTL_TOON_NOT_EDGE

            RpNtlAtomicSetFlag(pAtomic, flag)

def SetAtomicFlag(self, nFlagType, szAtomicName, bEnable) -> None:
    if not szAtomicName:
        return

    pAtomic = GetAtomicByName(szAtomicName)
    if not pAtomic:
        return

    SetAtomicFlag(nFlagType, pAtomic, bEnable)

def SetAtomicFlag(self, nFlag, pAtomic, bEnable) -> None:
    flag = RpNtlAtomicGetFlag(pAtomic)

    if bEnable:
        flag |= nFlag
    elif flag & nFlag:
        flag ^= nFlag

    RpNtlAtomicSetFlag(pAtomic, flag)

def ApplyToonFlags(self, pAtomic) -> None:
    # the toon flags only act on an atomic with toon data
    if not pAtomic or not RpToonGeometryGetToonGeo(RpAtomicGetGeometry(pAtomic)):
        return

    # the callback the engine picks when it applies the toon (Helper_SetToonClump), the ink stays
    uiFlag = RpNtlAtomicGetFlag(pAtomic)
    if uiFlag & NTL_TOON_NOT_EDGE:
        RpAtomicSetRenderCallBack(pAtomic, RpNtlToonNotEdgeTwoSideCallBack)
    elif uiFlag & NTL_TOON_DETAIL_EDGE:
        RpAtomicSetRenderCallBack(pAtomic, RpNtlToonEdgeTwoSideCallBack)
    else:
        RpAtomicSetRenderCallBack(pAtomic, RpD3D9ToonFastSilhouetteAtomicRenderCallback)

def EnableToon(self, pAtomic) -> "RwBool":
    if not pAtomic or not RpAtomicGetGeometry(pAtomic):
        return False

    # the toon data is a plugin of the geometry: Save Clump writes it in the dff
    pGeometry = RpAtomicGetGeometry(pAtomic)
    if not RpToonGeometryGetToonGeo(pGeometry) and not RpToonGeometryCreateToonGeo(pGeometry, False):
        return False

    # ink, paint and skin type as for the atomics loaded with toon data, then the callback of the flags
    Helper_SetToonAtomic(pAtomic, m_ToonData)
    ApplyToonFlags(pAtomic)
    return True

def SetMaterialColor(self, chMaterialName, r, g, b) -> None:
    NTL_PRE(chMaterialName)

    pMaterial = GetMaterialByName(chMaterialName)
    if not pMaterial:
        return

    color: "RwRGBA" = None
    color.red = r
    color.green = g
    color.blue = b
    color.alpha = 255

    #by HongHoDong (2006. 7. 19.) Material 관련 삭제
    #RpNtlToonMaterialSetColor(pMaterial, &color);

    # Color를 설정할때만 MATERIAL_COLOR Flag를 세팅한다.
    pAtomic = GetAtomicByMaterial(pMaterial)
    flag = RpNtlAtomicGetFlag(pAtomic)
    # flag |= NTL_TOON_MATERIAL_COLOR;
    RpNtlAtomicSetFlag(pAtomic, flag)

def SetMultiTexture(self, chMaterialName, chTextureName, chTexturePath) -> "RwBool":
    if not chMaterialName:
        return False

    pMaterial = GetMaterialByName(chMaterialName)
    if not pMaterial:
        return False

    # 멀티 텍스쳐 제거
    if chTextureName == None:
        bReturn = NtlMatExtSetMultiTexture(pMaterial, None)
        return bReturn


    # Texture를 생성한다.
    pMultiTexture = CNtlPLResourceManager.GetInstance().LoadTexture(chTextureName, chTexturePath)

    if not pMultiTexture:
        return False

    # 나중에 해제를 위해서 Vector에 넣는다.
    m_vMultiTexture.push_back(pMultiTexture)

    # Material에 적용한다.
    bReturn = NtlMatExtSetMultiTexture(pMaterial, pMultiTexture)

    return bReturn

def SetVisible(self, bVisible) -> None:
    if not m_pClump or m_bVisible == bVisible or not CNtlPLGlobal.m_pRpWorld:
        return

    m_bVisible = bVisible
    if m_bVisible:
        RpWorldAddClump(CNtlPLGlobal.m_pRpWorld, m_pClump)
    else:
        RpWorldRemoveClump(CNtlPLGlobal.m_pRpWorld, m_pClump)

def CreateBB(self, chAtomicName) -> None:
    NTL_PRE(chAtomicName)

    szAtomicName = RwChar[64]
    sprintf(szAtomicName,"%s", chAtomicName)
    m_vecBB.push_back(szAtomicName)

def ClearBB(self) -> None:
    for i in range(0, m_vecBB.size()):
        szChar = m_vecBB[i]
        del szChar
        szChar = None

    m_vecBB.clear()

def RenderAtomicBB(self) -> None:
    if m_bVisible:
        UpdateAtomicBB()

def UpdateAtomicBB(self) -> None:
    for i in range(0, m_vecBB.size()):
        # 1. 우선 Name에 해당하는 Atomic을 찾아낸다.
        pAtomic = GetAtomicByName(m_vecBB[i])
        if not pAtomic:
            return

        boundingBox: "RwBBox" = None
        boundingBox.sup.x = boundingBox.sup.y = boundingBox.sup.z = -RwRealMAXVAL
        boundingBox.inf.x = boundingBox.inf.y = boundingBox.inf.z = RwRealMAXVAL

        pGeom = None
        vertIn = None, *vertOut = None
        numVerts = 0
        transForm: "RwMatrix" = None

        pGeom = RpAtomicGetGeometry(pAtomic)
        numVerts = RpGeometryGetNumVertices(pGeom)

        # Vertex positions in atomic local-space
        vertIn = RpMorphTargetGetVertices(RpGeometryGetMorphTarget(pGeom, 0))

        vertOut = RwV3d[numVerts]

        transForm = *RwFrameGetLTM(RpAtomicGetFrame(pAtomic))

        RwV3dTransformPoints(vertOut, vertIn, numVerts, transForm)

        # Add bounding box
        for i in range(0, numVerts):
            RwBBoxAddPoint(boundingBox, vertOut[i])

        RenderBB(boundingBox)

        del vertOut

def RenderBB(self, pBBox, r=255*/, g=255*/, b=0*/) -> None:
    NTL_PRE(pBBox)

    imVertex = [None] * 8  # was RwIm3DVertex[8]
    ltm = None
    RwImVertexIndex indices[24] =
        0, 1, 1, 3, 3, 2, 2, 0, 4, 5, 5, 7,
        7, 6, 6, 4, 0, 4, 1, 5, 2, 6, 3, 7

    for i in range(0, 8):
        RwIm3DVertexSetPos(imVertex[i], i & 1 ? pBBox.sup.x : pBBox.inf.x, i & 2 ? pBBox.sup.y : pBBox.inf.y, i & 4 ? pBBox.sup.z : pBBox.inf.z)

        RwIm3DVertexSetRGBA(imVertex[i], r, g, b, 255)

    RwRenderStateSet(rwRENDERSTATESHADEMODE, rwSHADEMODEFLAT)
    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)

    if RwIm3DTransform(imVertex, 8, ltm, rwIM3D_ALLOPAQUE):
        RwIm3DRenderIndexedPrimitive(rwPRIMTYPELINELIST, indices, 24)
        RwIm3DEnd()

    RwRenderStateSet(rwRENDERSTATESHADEMODE, rwSHADEMODEGOURAUD)

def CreateCartoon(self) -> None:
    SetCurrentDirectoryA(CModelToolApplication.GetInstance().GetWorkDir())
    m_ToonData.pTexture = CNtlPLResourceManager.GetInstance().LoadTexture("Smooth", "texture/toon/")

    color = [0,0,0,255]
    m_ToonData.pToonInk = RpToonInkCreate()
    RpToonInkSetOverallThickness(m_ToonData.pToonInk, DEFAULT_INK_THICKNESS)
    RpToonInkSetColor(m_ToonData.pToonInk, color )
    RpToonInkSetName(m_ToonData.pToonInk, "silhouette" )

    m_ToonData.pToonPaint = RpToonPaintCreate()
    RpToonPaintSetGradientTexture(m_ToonData.pToonPaint, m_ToonData.pTexture)

def SetToonThickness(self, fThickness) -> None:
    RpToonInkSetOverallThickness(m_ToonData.pToonInk, fThickness)

def SetToonInkColor(self, color) -> None:
    RpToonInkSetColor(m_ToonData.pToonInk, color )

def SetCartoon(self) -> None:
    # Toon Setting
    Helper_SetToonClump(m_pClump, m_ToonData)

def DestroyCartoon(self) -> None:
    if m_ToonData.pToonPaint:
        RpToonPaintDestroy(m_ToonData.pToonPaint)
    if m_ToonData.pToonInk:
        RpToonInkDestroy(m_ToonData.pToonInk)
    if m_ToonData.pTexture:
        CNtlPLResourceManager.GetInstance().UnLoadTexture(m_ToonData.pTexture)


def GetMaxWidthHeight(self) -> "RwReal":
    if m_fClumpWidth > m_fClumpHeight:
        return m_fClumpWidth

    return m_fClumpHeight

def CollisionDataBuild(self, szAtomicName) -> "RwBool":
    if not szAtomicName:
        return False

    pAtomic = GetAtomicByName(szAtomicName)
    if not pAtomic:
        return False

    if RpCollisionGeometryQueryData(RpAtomicGetGeometry(pAtomic)) == False:
        if RpCollisionGeometryBuildData(RpAtomicGetGeometry(pAtomic), None) == None:
            return False
    return True

def RenderWireFrame(self) -> None:
    if not m_pClump:
        return

    RpClumpForAllAtomics(m_pClump, API_PL_RenderWireMesh, None)
