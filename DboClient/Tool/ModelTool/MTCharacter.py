# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/MTCharacter.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool/MTCharacter.cpp` (1086 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from ModelToolApplication import *  # noqa: F403 (it is fine)
from PageClump import *  # noqa: F403 (it is fine)
from NtlText import *  # noqa: F403 (it is fine)
from NtlToonMaterial import *  # noqa: F403 (it is fine)
from MTCharacter import *  # noqa: F403 (it is fine)
from NtlTypeAnimData import *  # noqa: F403 (it is fine)
from BottomToolView import *  # noqa: F403 (it is fine)
from RightToolView import *  # noqa: F403 (it is fine)



NumIm3DVerts = 0
Im3DVerts = [None] * MAX_NUM_SCALE_BONE  # was RwIm3DVertex[MAX_NUM_SCALE_BONE]
Im3DIndices = [None] * MAX_NUM_SCALE_BONE << 1  # was RwImVertexIndex[MAX_NUM_SCALE_BONE << 1]

def GetChildFrame(pFrame, pData) -> "RwFrame":
    pTable = pData

    pUserData = RwFrameGetUserDataArray(pFrame, 0)
    if pUserData != None:
        chBuffer = RpUserDataArrayGetString(pUserData, 0)
        if chBuffer != None:
            (*pTable)[chBuffer] = pFrame
        RwFrameForAllChildren(pFrame, GetChildFrame, pData)

    return pFrame


def __init__(self):
    m_bAnim = False
    m_nBoneCount = 0
    m_pAnimation = None
    m_bRenderBone = False
    m_bVisible = False

    m_pProperty = CNtlPLCharacterProperty()

def __del__(self):
    if m_pAnimation:
        RtAnimAnimationDestroy(m_pAnimation)
        m_pAnimation = None

    if m_pProperty:
        del m_pProperty
        m_pProperty = None

    for i in range(0, m_vMultiTexture.size()):
        if m_vMultiTexture[i]:
            CNtlPLResourceManager.GetInstance().UnLoadTexture(m_vMultiTexture[i])
            m_vMultiTexture[i] = None


    m_vecBB.clear()

def new(size) -> "void* CMTCharacter.operator":
    return malloc(len(CMTCharacter))


def delete(pObj) -> "void CMTCharacter.operator":
    free(pObj)


def Create(self, pParam=None */) -> "RwBool":
    CreateCartoon()

    #BoneData 변경으로 인해 수정을 했습니다(2006.4.26 HongHoDong)
    #ScaleBone Data
    m_pTypeBoneData = m_pProperty.GetBoneScaleData()

    m_pTypeBoneData.bBoneScale = True
    #m_bBoneScaleFlag = TRUE;

    # Bone을 그리기위해 Vertex Indices를 초기화한다.
    if m_pTypeBoneData.bBoneScale:
        RwUInt32 i, j

        for i in range(0, j=0, MAX_NUM_SCALE_BONE):
            Im3DIndices[j += 1] = 0
            Im3DIndices[j += 1] = i + 1
            RwIm3DVertexSetRGBA(Im3DVerts[i], 255, 0, 0, 255)

    return True

# !
# \brief 카툰랜더링 리소스를 생성한다.
# \returns 성공 유무
def CreateCartoon(self) -> "RwBool":
    strToonPath = CModelToolApplication.GetInstance().GetWorkDir()
    strToonPath += "\\character\\toon\\Smooth"


    m_ToonData.pTexture = RwTextureRead(strToonPath.c_str(), 0)
    m_ToonData.pToonPaint = RpToonPaintCreate()
    RpToonPaintSetGradientTexture(m_ToonData.pToonPaint, m_ToonData.pTexture)

    color = [0,0,0,255]
    m_ToonData.pToonInk = RpToonInkCreate()
    RpToonInkSetOverallThickness(m_ToonData.pToonInk, 1.2)
    RpToonInkSetColor(m_ToonData.pToonInk, color )
    RpToonInkSetName(m_ToonData.pToonInk, "silhouette" )

    return True

# !
# \brief dff 파일을 로딩한다. (path 설정 때문에)
# \param szDffName 로딩할 파일 이름 (*.dff)
# \returns 성공 유무
def CreateMesh(self, szDffName) -> "RwBool":
    NTL_PRE(szDffName)

    # 필요한 초기화
    m_nCurrentSelectBoneIndex = 0

    # File Loading
    strTexPath = CModelToolApplication.GetInstance().GetWorkDir()
    SetCurrentDirectoryA(strTexPath.c_str())
    strTexPath = "Texture\\character\\Texture_HumanMale\\
    "
    strTexPath += "Texture\\character\\Texture_HumanFemale\\
    "
    strTexPath += "Texture\\character\\Texture_Namek\\
    "
    strTexPath += "Texture\\character\\Texture_MajinMale\\
    "
    strTexPath += "Texture\\character\\Texture_MajinFemale\\
    "

    strTexPath += "Texture\\character\\Texture_Mob\\
    "
    strTexPath += "Texture\\character\\Texture_Npc\\"

    m_pResourceClump = CNtlPLResourceManager.GetInstance().LoadClump(szDffName, strTexPath.c_str())

    if not m_pResourceClump:
        return False

    m_pClump = m_pResourceClump.GetClump()
    if not m_pClump:
        return False


    # Hierarchy 정보를 가져온다.
    m_pBaseHierarchy = Helper_GetHierarchyClump(m_pClump)
    NTL_ASSERTE(m_pBaseHierarchy)
    if m_pBaseHierarchy == None:
        NTL_RETURN(False)

    RpHAnimHierarchyAttach(m_pBaseHierarchy)
    m_nBoneCount = m_pBaseHierarchy.numNodes
    m_pProperty.GetBoneScaleData().nBoneCount = m_nBoneCount

    # 모델툴에선 이 맵을 쓰지 않는다.
    #RwFrameForAllChildren(RpClumpGetFrame(m_pClump), GetChildFrame, &m_mapFrame);



    # Toon Setting
    Helper_SetToonClump(m_pClump, m_ToonData)

    # world에 clump를 추가한다.
    RpWorldAddClump(CNtlPLGlobal.m_pRpWorld, m_pClump)
    #GetBone List
    RwFrameForAllChildren( RpClumpGetFrame(m_pClump), GetChildFrame, m_mapFrame)

    m_bVisible = True
    SetAnimUpdate(True)

    #Effect Test(2006. 5. 10 HongHoDong)
    #CNtlPLEntity *pPLEntity = GetSceneManager()->CreateEntity(PLENTITY_EFFECT, NTL_EFFECT_KEY_MOVEMARK);
    #AttachBone((CNtlPLAttach *)pPLEntity, NTL_BONE_RIGHT_HAND);

    return True


def LoadClump(self, filename) -> "RwBool":
    NTL_PRE(filename)


    # 이미 로딩되어있으면 제거해준다.
    if m_pResourceClump:
        RpWorldRemoveClump(CNtlPLGlobal.m_pRpWorld, m_pClump)
        CNtlPLResourceManager.GetInstance().UnLoad(m_pResourceClump)

    if not CreateMesh(filename):
        return False

    # Clump 관련 정보를 설정하고 표시한다.
    UpdateClumpInfo()

    m_bAnim = False

    return True

def SetVisible(self, bVisible) -> None:
    if m_bVisible == bVisible or not m_pClump:
        return

    m_bVisible = bVisible
    if m_bVisible:
        RpWorldAddClump(CNtlPLGlobal.m_pRpWorld, m_pClump)
    else:
        RpWorldRemoveClump(CNtlPLGlobal.m_pRpWorld, m_pClump)

def SaveClump(self, fileName) -> "RwBool":
    NTL_PRE(fileName)
    NTL_PRE(m_pClump)

    pStream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMWRITE, fileName)
    if not pStream:
        return False

    RpClumpStreamWrite(m_pClump, pStream)
    RwStreamClose(pStream, None)

    return True

def RemoveAtomic(self, chAtomicName) -> "RwBool":
    NTL_PRE(chAtomicName)

    pAtomic = m_charInfo.GetAtomicByName(chAtomicName)
    if not pAtomic:
        return False

    pRetClump = RpClumpRemoveAtomic(m_pClump, pAtomic)
    if not pRetClump:
        return False

    RpWorldRemoveAtomic(CNtlPLGlobal.m_pRpWorld, pAtomic)
    RpAtomicDestroy(pAtomic)

    return True

def UpdateClumpInfo(self) -> None:
    m_charInfo.Destroy()
    ClearBB()
    if m_pClump:
        m_charInfo.Create(m_pClump)
        DisplayClumpInfo()

def DisplayClumpInfo(self) -> None:
    NTL_PRE(m_pClump)

    USES_CONVERSION
    # 가져온 정보를 View에 표시한다.

    # 1. Atomic 정보를 표시한다.
    pAtomicListBox = CPageClump.GetInstance().GetDlgItem(IDC_LIST_ATOMIC)
    pAtomicListBox.ResetContent()

    mapIt: "ATOMIC_TABLE_ITER" = None
    for mapIt in range(m_charInfo.m_mapAtomicTable.begin(), m_charInfo.m_mapAtomicTable.end()):
        atomicName = (mapIt.first)
        pAtomicListBox.AddString(A2W(atomicName.c_str()))

    # 2. Material 정보를 표시한다.
    pMaterialListBox = CPageClump.GetInstance().GetDlgItem(IDC_LIST_MATERIAL)
    pMaterialListBox.ResetContent()

    matIt: "MATERIAL_TABLE_ITER" = None
    for matIt in range(m_charInfo.m_mapMaterialtable.begin(), m_charInfo.m_mapMaterialtable.end()):
        strMaterialName = matIt.first
        pMaterialListBox.AddString(A2W(strMaterialName.c_str()))

    # 3. 하단뷰에 내용을 표시한다.
    CBottomToolView.GetInstance().SetInit(self)

    # 4. 우측뷰에 내용을 표시한다.
    CRightToolView.GetInstance().SetInit(self)


def DisplayMaterialAttribute(self, chMaterialName) -> None:
    USES_CONVERSION

    NTL_PRE(chMaterialName)

    pColorBt = CPageClump.GetInstance().GetDlgItem(IDC_BUTTON3)

    pMaterial = m_charInfo.GetMaterialByName(chMaterialName)
    if pMaterial:
        # 텍스쳐 설정
        pTexture = RpNtlToonMaterialGetTexture(pMaterial)
        if pTexture:
            # 이름 설정
            strTextureName = RwTextureGetName(pTexture)
            pRaster = RwTextureGetRaster(pTexture)
            nWidth = RwRasterGetWidth(pRaster)
            nHeight = RwRasterGetHeight(pRaster)

            CPageClump.GetInstance().SetMultiTextureInfo(strTextureName.c_str(), nWidth, nHeight)
        else:
            # MultiTexture가 없을때
            CPageClump.GetInstance().SetMultiTextureInfo(None, 0, 0)

        # 칼라 설정
        pColor = RpNtlToonMaterialGetColor(pMaterial)
        if pColor:
            nColor: "RwRGBA" = None
            RwRGBAFromRwRGBAReal(nColor, pColor)

            pColorBt.SetColor(nColor.red, nColor.green, nColor.blue)
            CPageClump.GetInstance().Invalidate(False)

def SetMultiTexture(self, chMaterialName, chTextureName, chTexturePath) -> "RwBool":
    if not chMaterialName:
        return False

    pMaterial = m_charInfo.GetMaterialByName(chMaterialName)
    if not pMaterial:
        return False

    # 멀티 텍스쳐 제거
    if chTextureName == None:
        bReturn = RpNtlToonMaterialSetTexture(pMaterial, None)
        return bReturn


    # Texture를 생성한다.
    pMultiTexture = CNtlPLResourceManager.GetInstance().LoadTexture(chTextureName, chTexturePath)
    if not pMultiTexture:
        return False

    # 나중에 해제를 위해서 Vector에 넣는다.
    m_vMultiTexture.push_back(pMultiTexture)

    # Material에 적용한다.
    bReturn = RpNtlToonMaterialSetTexture(pMaterial, pMultiTexture)

    return bReturn

def SetMaterialColor(self, chMaterialName, r, g, b) -> None:
    NTL_PRE(chMaterialName)

    pMaterial = m_charInfo.GetMaterialByName(chMaterialName)
    if not pMaterial:
        return

    color: "RwRGBA" = None
    color.red = r
    color.green = g
    color.blue = b
    color.alpha = 255

    realColor: "RwRGBAReal" = None
    RwRGBARealFromRwRGBA(realColor, color)
    RpNtlToonMaterialSetColor(pMaterial, realColor)

    # Color를 설정할때만 MATERIAL_COLOR Flag를 세팅한다.
    pAtomic = m_charInfo.GetAtomicByMaterial(pMaterial)
    flag = RpNtlAtomicGetRenderFlag(pAtomic)
    flag |= NTL_MATERIAL_COLOR
    RpNtlAtomicSetRenderFlag(pAtomic, flag)

def CreateBB(self, chAtomicName) -> None:
    NTL_PRE(chAtomicName)

    # 1. 우선 Name에 해당하는 Atomic을 찾아낸다.
    pAtomic = m_charInfo.GetAtomicByName(chAtomicName)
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

    m_vecBB.push_back(boundingBox)

    del vertOut

def ClearBB(self) -> None:
    m_vecBB.clear()


def RenderBB(self, pBBox) -> None:
    NTL_PRE(pBBox)

    imVertex = [None] * 8  # was RwIm3DVertex[8]
    ltm = None
    RwImVertexIndex indices[24] =
        0, 1, 1, 3, 3, 2, 2, 0, 4, 5, 5, 7,
        7, 6, 6, 4, 0, 4, 1, 5, 2, 6, 3, 7

    for i in range(0, 8):
        RwIm3DVertexSetPos(imVertex[i], i & 1 ? pBBox.sup.x : pBBox.inf.x, i & 2 ? pBBox.sup.y : pBBox.inf.y, i & 4 ? pBBox.sup.z : pBBox.inf.z)

        RwIm3DVertexSetRGBA(imVertex[i], 255, 0, 0, 255)

    RwRenderStateSet(rwRENDERSTATESHADEMODE, rwSHADEMODEFLAT)
    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)

    if RwIm3DTransform(imVertex, 8, ltm, rwIM3D_ALLOPAQUE):
        RwIm3DRenderIndexedPrimitive(rwPRIMTYPELINELIST, indices, 24)
        RwIm3DEnd()

    RwRenderStateSet(rwRENDERSTATESHADEMODE, rwSHADEMODEGOURAUD)

def Update(self, fElapsed) -> "RwBool":
    if m_bAnim:
        #Update를 이런식으로 해주어야 한다.(by HoDong 2006.4.26)
        CNtlPLCharacter.Update(fElapsed)

    return True

def Render(self) -> "RwBool":
    # Bounding Box Render
    for i in range(0, m_vecBB.size()):
        RenderBB(&(m_vecBB[i]))

    #if(m_bAnim && m_bRenderBone)
    if m_bRenderBone:
        #Render 부분에서 이것을 하면 안된다. (by HoDong 2006.4.26)
        #UpdatePreBoneScale();

        # 현재 선택된 Bone을 렌더링 한다.
        RenderSelectedBoneScale(m_pBaseHierarchy, m_nCurrentSelectBoneIndex)

        #UpdatePostBoneScale();

    return True


def DisplayInfo(self, pCharSet) -> None:
    if not pCharSet:
        return

    # 화면에 관련 정보를 표시한다.
    m_charInfo.DisplayInfo(pCharSet)

    caption = [0,]

    # Atomic 개수
    RsSprintf(caption, RWSTRING("Bones : %d"),m_nBoneCount)
    RsCharsetPrint(pCharSet, caption, 0, 0, rsPRINTPOSBOTTOMLEFT)

def RenderWireFrame(self) -> None:
    if not m_pClump:
        return

    RpClumpForAllAtomics(m_pClump, AtomicRenderWireMesh, None)

def AtomicRenderWireMesh(self, atomic, __RWUNUSED__) -> "RpAtomic":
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

def RenderHierarchy(self) -> None:
    if not m_pClump:
        return

    RpClumpForAllAtomics(m_pClump, AtomicRenderSkeleton, None)

def AtomicRenderSkeleton(self, atomic, __RWUNUSED__) -> "RpAtomic":
    geometry: "RpGeometry" = None

    geometry = RpAtomicGetGeometry(atomic)

    if geometry:
        frame = RwFrameGetRoot(RpAtomicGetFrame(atomic))

        if frame != None:
            RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)
            RwRenderStateSet(rwRENDERSTATEZTESTENABLE, False)
            RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

            RwFrameForAllChildren(frame, HierarchyRender, None)

    return atomic

def SkeletonRender(self, LTM, hier) -> None:

    if hier:
        matrices: "RwMatrix" = None
        finfo: "RpHAnimNodeInfo" = None
        RwMatrix *mstack[128],*parent
        RwInt32 tos,i
        im3DVertices: "RwIm3DVertex" = None
        imVertex: "RwIm3DVertex" = None

        matrices = RpHAnimHierarchyGetMatrixArray(hier)
        finfo = hier.pNodeInfo
        tos = 0
        parent = mstack[0] = LTM

        im3DVertices = RwMalloc(len(RwIm3DVertex) * 128 * 8, rwID_NAOBJECT)
        imVertex = im3DVertices
        for i in range(0, hier.numNodes):
            tmp: "RwV3d" = None

            RwIm3DVertexSetPos(imVertex, parent.pos.x,parent.pos.y,parent.pos.z)
            RwIm3DVertexSetRGBA(imVertex, 255,255,0,255)
            imVertex += 1

            RwIm3DVertexSetPos(imVertex, matrices[i].pos.x,matrices[i].pos.y,matrices[i].pos.z)
            RwIm3DVertexSetRGBA(imVertex, 255,255,0,255)
            imVertex += 1

            # drawn bone axes
            RwIm3DVertexSetPos(imVertex, matrices[i].pos.x,matrices[i].pos.y,matrices[i].pos.z)
            RwIm3DVertexSetRGBA(imVertex, 255,0,0,255)
            imVertex += 1
            RwV3dAdd(tmp, matrices[i].pos, matrices[i].right)
            RwIm3DVertexSetPos(imVertex, tmp.x,tmp.y,tmp.z)
            RwIm3DVertexSetRGBA(imVertex, 255,0,0,255)
            imVertex += 1

            RwIm3DVertexSetPos(imVertex, matrices[i].pos.x,matrices[i].pos.y,matrices[i].pos.z)
            RwIm3DVertexSetRGBA(imVertex, 0,255,0,255)
            imVertex += 1
            RwV3dAdd(tmp, matrices[i].pos, matrices[i].up)
            RwIm3DVertexSetPos(imVertex, tmp.x,tmp.y,tmp.z)
            RwIm3DVertexSetRGBA(imVertex, 0,255,0,255)
            imVertex += 1

            RwIm3DVertexSetPos(imVertex, matrices[i].pos.x,matrices[i].pos.y,matrices[i].pos.z)
            RwIm3DVertexSetRGBA(imVertex, 0,0,255,255)
            imVertex += 1
            RwV3dAdd(tmp, matrices[i].pos, matrices[i].at)
            RwIm3DVertexSetPos(imVertex, tmp.x,tmp.y,tmp.z)
            RwIm3DVertexSetRGBA(imVertex, 0,0,255,255)
            imVertex += 1

            if finfo[i].flags & rpHANIMPUSHPARENTMATRIX:
                mstack[tos += 1] = matrices[i]

            if finfo[i].flags & rpHANIMPOPPARENTMATRIX:
                parent = mstack[tos -= 1]
            else:
                parent = matrices[i]

        if RwIm3DTransform(im3DVertices, imVertex - im3DVertices, None, 0):
            RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
            RwIm3DEnd()

        RwFree(im3DVertices)


def HierarchyRender(self, frame, __RWUNUSED__) -> "RwFrame":
    mat = [None] * 2  # was RwMatrix[2]
    imVertex = [None] * 2  # was RwIm3DVertex[2]
    Color = [255, 0, 0, 255]

    mat[0] = RwFrameGetLTM(RwFrameGetParent(frame))
    mat[1] = RwFrameGetLTM(frame)

    RwIm3DVertexSetPos(imVertex[0], (RwMatrixGetPos(mat[0])).x, (RwMatrixGetPos(mat[0])).y, (RwMatrixGetPos(mat[0])).z)

    RwIm3DVertexSetRGBA(imVertex[0], Color.red, Color.green, Color.blue, Color.alpha)

    RwIm3DVertexSetPos(imVertex[1], (RwMatrixGetPos (mat[1])).x, (RwMatrixGetPos (mat[1])).y, (RwMatrixGetPos (mat[1])).z)

    RwIm3DVertexSetRGBA(imVertex[1], Color.red, Color.green, Color.blue, Color.alpha)

    if RwIm3DTransform(imVertex, 2, None, 0):
        RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
        RwIm3DEnd()

    SkeletonRender(RwFrameGetLTM(frame), RpHAnimGetHierarchy(frame))

    return RwFrameForAllChildren(frame, HierarchyRender, None)


def Set2Side(self, chAtomicName, b2Side) -> None:
    if not chAtomicName:
        return

    pAtomic = m_charInfo.GetAtomicByName(chAtomicName)
    if not pAtomic:
        return

    flag = RpNtlAtomicGetRenderFlag(pAtomic)

    if b2Side:
        flag |= NTL_TWOSIDE
    elif flag & NTL_TWOSIDE:
        flag ^= NTL_TWOSIDE

    RpNtlAtomicSetRenderFlag(pAtomic, flag)

def Set2SideEdge(self, chAtomicName, b2SideEdge) -> None:
    if not chAtomicName:
        return

    pAtomic = m_charInfo.GetAtomicByName(chAtomicName)
    if not pAtomic:
        return

    flag = RpNtlAtomicGetRenderFlag(pAtomic)

    if b2SideEdge:
        flag |= NTL_TWOSIDE_EDGE
    elif flag & NTL_TWOSIDE_EDGE:
        flag ^= NTL_TWOSIDE_EDGE

    RpNtlAtomicSetRenderFlag(pAtomic, flag)

def SetAlphaTest(self, chAtomicName, bAlpha) -> None:
    if not chAtomicName:
        return

    pAtomic = m_charInfo.GetAtomicByName(chAtomicName)
    if not pAtomic:
        return

    flag = RpNtlAtomicGetRenderFlag(pAtomic)

    if bAlpha:
        flag |= NTL_ALPHA_TEST
    elif flag & NTL_ALPHA_TEST:
        flag ^= NTL_ALPHA_TEST

    RpNtlAtomicSetRenderFlag(pAtomic, flag)

def SetAnim(self, uiKey) -> "RwBool":
    if not m_pClump:
        return False

    #Animation 파일이 있고 다시 변경이 될경우 문제의 소지가 있음 (by HoDong 2006.4.26)
    #if(m_uiCurrentAnimKey == uiKey)
    # return TRUE;

    if m_bAnim == False:
        Helper_SetHierarchyClumpSkin(m_pClump, m_pBaseHierarchy)
        RpHAnimHierarchySetFlags( m_pBaseHierarchy, (RpHAnimHierarchyGetFlags(m_pBaseHierarchy) | rpHANIMHIERARCHYUPDATELTMS | rpHANIMHIERARCHYUPDATEMODELLINGMATRICES))
        RpHAnimHierarchyAttach(m_pBaseHierarchy)

        # Animation처리는 이런식으로 하면 된다. (by HoDong 2006.4.26)
        #m_pProperty->GetAnimTable()->SetAnimPath(m_pProperty->GetAnimPath());
        m_InstanceAnimTable.Create(m_pProperty.GetAnimTable())

        .SetCurrentDirectoryA(CModelToolApplication.GetInstance().GetWorkDir())

        if not CreateAnim(uiKey):
            NTL_RETURN(False)

        m_bAnim = True

        # Default Animation이 Load가 되고 적용이 되었을 경우(by HoDong 2006.4.26)
        m_bResourceLoad = True
    else:
        .SetCurrentDirectoryA(CModelToolApplication.GetInstance().GetWorkDir())

        pTypeAnimTable = m_pProperty.GetAnimTable()
        pTypeAnimData = pTypeAnimTable.Get(uiKey)
        if pTypeAnimData != None:
            # 새로 Animaiton를 읽어들일 경우(by HoDong 2006.4.26)
            pTypeAnimData.m_bReLoad = False
            SetBaseAnimation(uiKey)

    return True

def RenderSelectedBoneScale(self, pHierarchy, nCurrentBone) -> None:
    if pHierarchy == None:
        return

    matrices = RpHAnimHierarchyGetMatrixArray(pHierarchy)
    rootPos: "RwV3d" = None

    #
    # Render the currently selected bone as white lines to child bones.
    # First set the vertex for the origin of the current bone.
    rootPos = RwMatrixGetPos(matrices[nCurrentBone])
    RwIm3DVertexSetPos(Im3DVerts[0], rootPos.x, rootPos.y, rootPos.z)
    NumIm3DVerts = 1

    #
    # Does the current bone have any children?
    if pHierarchy.pNodeInfo[nCurrentBone].flags & rpHANIMPOPPARENTMATRIX:
        pos: "RwV3d" = None

        #
        # No children. We just draw a line along the bone's x axis.
        pos = *rootPos
        RwV3dIncrementScaled( pos, RwMatrixGetRight(matrices[nCurrentBone]), 0.1)
        RwIm3DVertexSetPos(Im3DVerts[NumIm3DVerts], pos.x, pos.y, pos.z)
        NumIm3DVerts += 1
    else:
        parentsOnStack = 0
        currentIndex = nCurrentBone

        #
        # Pick up all children of the current bone and draw a line
        # to each of them.
        while parentsOnStack > -1:
            flags: "RwUInt32" = None

            currentIndex += 1
            flags = pHierarchy.pNodeInfo[currentIndex].flags

            #
            # Is this bone an immediate child of the current bone?
            if parentsOnStack == 0:
                pos = RwMatrixGetPos(matrices + currentIndex)

                RwIm3DVertexSetPos(Im3DVerts[NumIm3DVerts], pos.x, pos.y, pos.z)
                NumIm3DVerts += 1

                if not (flags & rpHANIMPUSHPARENTMATRIX):
                    #
                    # This was the last sibling, so quit.
                    break

            if flags & rpHANIMPUSHPARENTMATRIX:
                parentsOnStack += 1

            if flags & rpHANIMPOPPARENTMATRIX:
                parentsOnStack -= 1

    #
    # Now render the lines.
    if RwIm3DTransform(Im3DVerts, NumIm3DVerts, None, rwIM3D_ALLOPAQUE | rwIM3D_VERTEXXYZ):
        RwRenderStateSet(rwRENDERSTATEZTESTENABLE, False)
        RwIm3DRenderIndexedPrimitive(rwPRIMTYPELINELIST, Im3DIndices, (NumIm3DVerts - 1) << 1)
        RwIm3DEnd()
        RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)


def GetBoneName(self, nBoneIndex) -> "RwChar":
    if nBoneIndex < 0:
        return None

    pFrame = m_pBaseHierarchy.pNodeInfo[nBoneIndex].pFrame
    if not pFrame:
        return None

    sBoneName = Helper_BoneName(pFrame)

    return sBoneName

def ResetProperty(self) -> None:
    if not m_pProperty:
        return

    #  우선은 애니메이션 데이터와 BoneData만 초기화 한다.
    pAnimTable = m_pProperty.GetAnimTable()
    pAnimTable.Destroy()

    newBoneData: "STypeBoneData" = None
    pBoneData = m_pProperty.GetBoneScaleData()
    *pBoneData = newBoneData
