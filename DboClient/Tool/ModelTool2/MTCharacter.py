# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/MTCharacter.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/MTCharacter.cpp` (1226 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿#include "StdAfx.h"
from ModelToolApplication import *  # noqa: F403 (it is fine)
from NtlText import *  # noqa: F403 (it is fine)
from NtlPLMaterialExtWrapper import *  # noqa: F403 (it is fine)
from MTCharacter import *  # noqa: F403 (it is fine)
from NtlTypeAnimData import *  # noqa: F403 (it is fine)
from NtlInstanceEffect import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlPLEntityBlend import *  # noqa: F403 (it is fine)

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

def new(size) -> "void* CMTCharacter.operator":
    return .operator new(size)


def delete(pObj) -> "void CMTCharacter.operator":
    .operator delete(pObj)

def __init__(self):
    SetClassType(PLENTITY_CHARACTER)
    m_bAnim = False
    m_nBoneCount = 0
    m_pAnimation = None
    m_bRenderBone = False
    m_uiCurrentAnimKey = 0
    m_pEventHissidianDir = None
    m_pAlphaBlend = None
    m_bRemoveColorChange = False
    m_bStretchUpdate = False
    m_bStretchPulling = False
    m_pStretchEvent = None
    m_fShakeFactor = 0.0
    m_fShakeMaxHeight = 0.0
    m_fShakeElapsedTime = 0.0

    m_pProperty = CNtlPLCharacterProperty()

def __del__(self):
    if m_pAnimation:
        RtAnimAnimationDestroy(m_pAnimation)
        m_pAnimation = None

    NTL_DELETE(m_pProperty)

def Destroy(self) -> None:
    CNtlPLCharacter.Destroy()

def Create(self, pParam=None */) -> "RwBool":
    #BoneData 변경으로 인해 수정을 했습니다(2006.4.26 HongHoDong)
    #ScaleBone Data
    m_pTypeBoneData = m_pProperty.GetBoneScaleData()

    m_pTypeBoneData.bBoneScale = False

    # Bone을 그리기위해 Vertex Indices를 초기화한다.
    RwUInt32 i, j

    for i in range(0, j=0, MAX_NUM_SCALE_BONE):
        Im3DIndices[j += 1] = 0
        Im3DIndices[j += 1] = i + 1
        RwIm3DVertexSetRGBA(Im3DVerts[i], 255, 0, 0, 255)

    return True

# !
# \brief dff 파일을 로딩한다. (path 설정 때문에)
# \param szDffName 로딩할 파일 이름 (*.dff)
# \returns 성공 유무
def CreateMesh(self, szDffName) -> "RwBool":
    USES_CONVERSION

    NTL_PRE(szDffName)

    # 필요한 초기화
    m_nCurrentSelectBoneIndex = 0

    m_pResourceClump = CNtlPLResourceManager.GetInstance().LoadClump(szDffName, CModelToolApplication.GetInstance().GetTexturePath())

    if not m_pResourceClump:
        return False

    # 프로퍼티에 Mesh 정보를 설정한다.
    if m_pProperty:
        strMeshFileName = GetFileNameFromPath(szDffName)
        strWorkPath = (CModelToolApplication.GetInstance().GetWorkDir())
        strFileName = (strMeshFileName.c_str())
        strMeshFilePath = (szDffName)
        strWorkPath.MakeUpper()
        strMeshFilePath.MakeUpper()
        strFileName.MakeUpper()

        strMeshFilePath.Replace(strWorkPath, "")
        strMeshFilePath.Replace(strFileName, "")

        m_pProperty.SetBaseMeshFilePath((strMeshFilePath))
        m_pProperty.SetBaseMeshFileName(strMeshFileName)

    # Hierarchy 정보를 가져온다.
    m_pBaseHierarchy = Helper_GetHierarchyClump(GetClump())
    NTL_ASSERTE(m_pBaseHierarchy)
    if m_pBaseHierarchy == None:
        NTL_RETURN(False)

    RpHAnimHierarchyAttach(m_pBaseHierarchy)
    m_nBoneCount = m_pBaseHierarchy.numNodes
    m_pProperty.GetBoneScaleData().nBoneCount = m_nBoneCount

    # world에 clump를 추가한다.
    AddWorld()

    #GetBone List
    RwFrameForAllChildren( RpClumpGetFrame(GetClump()), GetChildFrame, m_mapFrame)

    SetAnimUpdate(True)

    m_AnimLayer[CHARACTER_ANIM_LAYER_BASE].SetCallBack(self, CMTCharacter.CallBackBaseAnim)

    m_pEquipItem = NTL_NEW CNtlPLEquipItem
    m_pEquipItem.SetOwner(self)

    m_sScheduleResInfo.bLoadComplete = True
    m_sScheduleResInfo.bPCFlag = False

    return True


def LoadClump(self, filename) -> "RwBool":
    NTL_PRE(filename)


    # 이미 로딩되어있으면 제거해준다.
    if m_pResourceClump:
        Destroy()

    if not CreateMesh(filename):
        return False

    strcpy(m_strClumpPathName, filename)

    # Clump 관련 정보를 설정하고 표시한다.
    UpdateClumpInfo()

    # Skin Color를 위한 세팅
    Helper_SetClumpAllAtomics(GetClump(), m_vecAtomicList)

    for i in range(0, m_vecAtomicList.size()):
        pAtomic = m_vecAtomicList[i].pData
        RpNtlAtomicSetRenderCallBack( pAtomic, RpAtomicGetRenderCallBack(pAtomic) )
        RpAtomicSetRenderCallBack(pAtomic, CNtlPLCharacter.RenderCallBack)
        RpNtlAtomicSetData(pAtomic, self)
        Helper_SetAtomicAllMaterialSkinInfo(pAtomic)

    m_bAnim = False

    # Link Effect를 설정한다.
    for i in range(0, m_pProperty.m_vLinkEffect.size()):
        pEventLinkEffect = m_pProperty.m_vLinkEffect[i]
        AttachLinkEffect(pEventLinkEffect)

    return True

def SetVisible(self, bVisible) -> None:
    CNtlPLCharacter.SetVisible(bVisible)

    if m_pEquipItem:
        # 무기를 들고있으면 무기도 사라진다.
        for each(CNtlPLItem* pitem in *(m_pEquipItem.GetEquipItemList()))
            if not pitem:
                continue

            pitem.SetVisible(bVisible)

    # Link Effect도 지운다.
    m_LinkEffectInstance.SetVisible(bVisible)

    # Loop Effect도 지운다.
    if not bVisible:
        #SetAnimUpdate(FALSE);
        ClearLoopEffect()
        ClearLoopSound()

def SaveClump(self, fileName) -> "RwBool":
    return m_charInfo.Save(fileName)

def UpdateClumpInfo(self) -> None:
    m_charInfo.Destroy()
    if GetClump():
        m_charInfo.Create(GetClump(), m_strClumpPathName)

        # toon을 생성한다.
        CreateToonData("smooth.png", "texture/toon/")
        Helper_SetToonClump(GetClump(), m_ToonData)

def CreateDefaultAnimBBox(self) -> "RwBBox":
    m_pProperty.SetAnimBBox(m_charInfo.GetDefaultBBox())

    return m_charInfo.GetDefaultBBox()

def RenderAnimBBox(self) -> None:
    if not m_pProperty:
        return

    m_charInfo.RenderBB(m_pProperty.GetAnimBBox(), 0, 255, 255)

def Update(self, fElapsed) -> "RwBool":
    # 상위 클래스에서 Bone Update에 관해서 설정된 부분이 있어서, 툴에서는 무조건 True로 한다.
    GetCharScheduleResInfo().bPCFlag = True

    # 이벤트에 따른 처리
    UpdateStretch(fElapsed)
    UpdateCameraShake(fElapsed)

    if m_bAnim:
        CNtlPLCharacter.Update(fElapsed)

    # 카메라 거리에 따른 알파처리
    if CModelToolApplication.GetInstance().GetEnableCameraDistAlpha():
        fCamDist = CModelToolApplication.GetInstance().GetCamera().GetDistance()
        if fCamDist < GetAlphaDistance():
            if not m_pAlphaBlend:
                m_pAlphaBlend = GetAlphaBlendController().AddAlpha(100.0 / 255.0)
        elif m_pAlphaBlend:
            GetAlphaBlendController().RemoveAlpha(m_pAlphaBlend)
            SetWeightAlpha(1.0)
            m_pAlphaBlend = None
    elif m_pAlphaBlend:
        GetAlphaBlendController().RemoveAlpha(m_pAlphaBlend)
        SetWeightAlpha(1.0)
        m_pAlphaBlend = None

    return True

def Render(self) -> "RwBool":
    if m_bRenderBone:
        # 현재 선택된 Bone을 렌더링 한다.
        RenderSelectedBoneScale(m_pBaseHierarchy, m_nCurrentSelectBoneIndex)

    if m_pEventHissidianDir:
        # 설정된 Hissidian의 StartDirecton을 라인으로 그린다.
        RenderHissidainDir()

    return True


def DisplayInfo(self, pCharSet) -> None:
    if not pCharSet:
        return

    caption = [0,]

    # Bone 개수
    RsSprintf(caption, RWSTRING("Bones : %d"),m_nBoneCount)
    RsCharsetPrint(pCharSet, caption, 0, 0, rsPRINTPOSBOTTOMLEFT)

def RenderWireFrame(self) -> None:
    if not GetClump():
        return

    #RpClumpForAllAtomics(GetClump(), AtomicRenderWireMesh, NULL);
    RpClumpForAllAtomics(GetClump(), API_PL_RenderWireMesh, None)

def RenderHierarchy(self) -> None:
    if not GetClump():
        return

    RpClumpForAllAtomics(GetClump(), AtomicRenderSkeleton, None)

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


def SetAnim(self, uiKey) -> "RwBool":
    if not GetClump():
        return False


    # 애니메이션이 변경되면, LoopEffect를 모두 소멸시킨다.
    if m_uiCurrentAnimKey != uiKey:
        ClearLoopEffect()
        ClearLoopSound()

    m_uiCurrentAnimKey = uiKey

    if m_bAnim == False:
        m_InstanceAnimTable.Create(m_pProperty.GetAnimTable())

        if not CreateAnim(uiKey):
            NTL_RETURN(False)

        m_bAnim = True
    else:
        pTypeAnimTable = m_pProperty.GetAnimTable()
        pTypeAnimData = pTypeAnimTable.Get(uiKey)
        if pTypeAnimData != None:
            # 새로 Animaiton를 읽어들일 경우(by HoDong 2006.4.26)
            pTypeAnimData.m_bReLoad = False
            if not SetBaseAnimation(uiKey):
                return False

    SetAnimUpdate(True)

    return True

def SetBaseAnimation(self, uiAnimKey, fStartTime, bLoop) -> "RwBool":
    SetAlpha(255)

    if m_bRemoveColorChange:
        SetInkColor(0, 0, 0)
        SetColor(255, 255, 255)
        SetAddColor(0, 0, 0)

        m_bRemoveColorChange = False

    return CNtlPLCharacter.SetBaseAnimation(uiAnimKey, fStartTime, bLoop)

def RenderSelectedBoneScale(self, pHierarchy, nCurrentBone) -> None:
    if pHierarchy == None:
        return

    matrices = RpHAnimHierarchyGetMatrixArray(pHierarchy)
    rootPos: "RwV3d" = None

    #
    # Render the currently selected bone as white lines to child bones.
    # First set the vertex for the origin of the current bone.
    rootPos = RwMatrixGetPos(matrices[nCurrentBone])
    NumIm3DVerts = 0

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
        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

        RwIm3DRenderIndexedPrimitive(rwPRIMTYPELINELIST, Im3DIndices, (NumIm3DVerts - 1) << 1)
        RwIm3DEnd()

        RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

def SetSelectBone(self, nBoneIndex) -> "RwBool":
    if nBoneIndex > m_nBoneCount:
        return False

    m_nCurrentSelectBoneIndex = nBoneIndex

    return True

def ResetProperty(self) -> None:
    if not m_pProperty:
        return

    #  우선은 애니메이션 데이터와 BoneData만 초기화 한다.
    pAnimTable = m_pProperty.GetAnimTable()
    pAnimTable.Destroy()

    newBoneData: "STypeBoneData" = None
    pBoneData = m_pProperty.GetBoneScaleData()
    *pBoneData = newBoneData

def CallBackBaseAnim(self, pEventData) -> "int":
    pEventAnim = pEventData

    #  이 이벤트들은 모델툴에서는 처리하지 않는다.
    if pEventAnim.eEventID == EVENT_ANIM_END or pEventAnim.eEventID == EVENT_ANIM_FOOT_STEP or pEventAnim.eEventID == EVENT_ANIM_SUB_WEAPON:
        return True

    if pEventAnim.eEventID == EVENT_ANIM_ALPHA:
        OnEventAlphaFade(pEventData)

    return CNtlPLCharacter.CallBackBaseAnim(pEventData)


def OnEventHit(self, pEventHit) -> None:
    if CModelToolApplication.GetInstance().GetHitEffect() and strlen(pEventHit.chWordEffect) > 0:
        # Word Effect를 표시한다.
        pPLEntity = GetSceneManager().CreateEntity(PLENTITY_EFFECT, pEventHit.chWordEffect)

    # 카메라 셰이크는 모델툴에서는 따로 구현한다. (시뮬 레이어이기 때문)
    if pEventHit.bCameraShake:
        m_fShakeFactor = pEventHit.fCameraShakeFactor
        m_fShakeMaxHeight = pEventHit.fCameraShakeMaxHeight
        m_fShakeElapsedTime = 0.0

def OnEventWeightTime(self, pEventTime) -> None:
    # NOTE : 생성만하면 소멸은 시간이 되면 알아서 소멸된다.
    CreateWeightElapsedController(pEventTime.fLifeTime, pEventTime.fWeightValue)

def SetChangeEquipItemForTool(self, pItem) -> "CNtlPLItem":
    if not pItem:
        return None

    pRemoveItem = None

    # Equip Item이 아닌 맨몸일때는 Item에 해당하는 Atomic을 제거한다.
    if pItem.GetResType() == ITEM_RES_EQUIP_BODY:
        bExist = False
        for each(CNtlPLItem* pEquipItem in *(m_pEquipItem.GetEquipItemList()))
            if not pEquipItem:
                continue

            if pEquipItem.GetResType() == ITEM_RES_EQUIP_BODY and pEquipItem.GetEquipSlotType() == pItem.GetEquipSlotType():
                # 이미 아이템이 존재하면 그냥 나간다.
                pRemoveItem = pEquipItem
                bExist = True
                break

        if bExist == False:
            # 기존의 아이템이 존재하지 않으면 맨몸을 제거한다.
            pMTItem = pItem
            list vAtomicNames = pMTItem.GetClumpInfo().GetAtomicNames()
            for i in range(0, vAtomicNames.size()):
                m_charInfo.RemoveAtomic(vAtomicNames[i])


    else:
        # 무기인류 경우엔 기존의 아이템이 자동으로 제거 되지 않는다.
        # 이곳에서 수동으로 제거해 준다.
        for each(CNtlPLItem* pEquipItem in *(m_pEquipItem.GetEquipItemList()))
            if not pEquipItem:
                continue

            if pEquipItem.GetEquipSlotType() == pItem.GetEquipSlotType():
                # 이미 장착된 아이템과 장착할 아이템이 같으면 NULL을 리턴한다.
                if pEquipItem == pItem:
                    return None

                pRemoveItem = pEquipItem
                SetRemoveEquipItem(pEquipItem)
                break

    CNtlPLCharacter.SetChangeEquipItem(pItem)

    pItem.SetVisible(True)

    return pRemoveItem

def SetRemoveEquipItem(self, pItem) -> "RwBool":
    return CNtlPLCharacter.SetRemoveEquipItem(pItem)

def GetLinkEffectFromName(self, szName) -> "CNtlInstanceEffect":
    return m_LinkEffectInstance.GetLinkEffectFromName(szName)

def RenderHissidainDir(self) -> None:
    if strlen(m_pEventHissidianDir.chBoneName) <= 0:
        return

    pBoneMat = GetBoneMatrix(m_pEventHissidianDir.chBoneName)
    if not pBoneMat:
        return

    vertices = None
    nVertexCnt = 0
    pvBonePos = RwMatrixGetPos(pBoneMat)
    fDirectionLength = 10.0
    vDirEnd: "RwV3d" = None

    if m_pEventHissidianDir.uiProjectileEffectType == BEID_PROJ_HISSIDAN and m_pEventHissidianDir.uEffectTypeExtraData.hissidanData.bApplyAngle:
        matRot: "RwMatrix" = None
        RwMatrixSetIdentity(matRot)
        RwMatrixRotate(matRot, YAxis, m_pEventHissidianDir.uEffectTypeExtraData.hissidanData.v2dAngle.y, rwCOMBINEPOSTCONCAT)
        RwMatrixRotate(matRot, XAxis, m_pEventHissidianDir.uEffectTypeExtraData.hissidanData.v2dAngle.x, rwCOMBINEPOSTCONCAT)
        RwV3dTransformVector(vDirEnd, GetDirection(), matRot)
        RwV3dNormalize(vDirEnd, vDirEnd)

        vDirEnd = *pvBonePos + vDirEnd * fDirectionLength

        vertices = NTL_NEW RwIm3DVertex[2]
        nVertexCnt = 2
        vertices[0].objVertex = *pvBonePos
        vertices[1].objVertex = vDirEnd
    elif m_pEventHissidianDir.uiProjectileEffectType == BEID_PROJ_MULTI_HISSIDAN and m_pEventHissidianDir.uEffectTypeExtraData.multiHissidanData.nCount > 0:
        nMultiHissidanCnt = m_pEventHissidianDir.uEffectTypeExtraData.multiHissidanData.nCount
        vertices = NTL_NEW RwIm3DVertex[nMultiHissidanCnt * 2]

        for i in range(0, nMultiHissidanCnt):
            matRot: "RwMatrix" = None
            RwMatrixSetIdentity(matRot)
            RwMatrixRotate(matRot, YAxis, m_pEventHissidianDir.uEffectTypeExtraData.multiHissidanData.pArrayAngle[i].y, rwCOMBINEPOSTCONCAT)
            RwMatrixRotate(matRot, XAxis, m_pEventHissidianDir.uEffectTypeExtraData.multiHissidanData.pArrayAngle[i].x, rwCOMBINEPOSTCONCAT)
            RwV3dTransformVector(vDirEnd, GetDirection(), matRot)
            RwV3dNormalize(vDirEnd, vDirEnd)

            vDirEnd = *pvBonePos + vDirEnd * fDirectionLength

            vertices[i * 2].objVertex = *pvBonePos  # 시작점은 Bone의 위치
            vertices[i * 2 + 1].objVertex = vDirEnd  # 끝점은 방향.. -> 시작,1번째 방향,시작,2번째 방향... 이런식으로 배열에 채워진다. (LineList를 위해서)
            nVertexCnt += 2

    if vertices and nVertexCnt > 0:
        for i in range(0, nVertexCnt):
            RwIm3DVertexSetRGBA(vertices[i], 255, 0, 0, 255)

        RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

        if RwIm3DTransform(vertices, nVertexCnt, None, rwIM3D_ALLOPAQUE | rwIM3D_VERTEXXYZ):
            RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
            RwIm3DEnd()

        NTL_ARRAY_DELETE(vertices)

def UpdateAtomicsColor(self) -> None:
    Helper_DestroyAllAtomics(m_vecAtomicList)
    m_vecAtomicList.clear()

    Helper_SetClumpAllAtomics(GetClump(), m_vecAtomicList)

    for i in range(0, m_vecAtomicList.size()):
        pAtomic = m_vecAtomicList[i].pData
        RpNtlAtomicSetData(pAtomic, self)
        Helper_SetAtomicAllMaterialSkinInfo(pAtomic)
        #Helper_SetAtomicAllMaterialData(m_vecAtomicList[i]->pData);

    # 모델툴에서는 RenderCallBack을 사용하지 않고 그대로 적용한다
    for each(SEntityAtomicData* pAtomicData in m_vecAtomicList)
        pAtomic = pAtomicData.pData
        if not pAtomic:
            continue

        pGeom = RpAtomicGetGeometry(pAtomic)
        if pGeom:
            nMatCount = RpGeometryGetNumMaterials(pGeom)

            for i in range(0, nMatCount):
                pMaterial = RpGeometryGetMaterial(pGeom, i)
                if pMaterial:

                    sColorReal: "RwRGBAReal" = None
                    RwRGBARealFromRwRGBA(sColorReal, GetColor())

                    if NtlMatExtGetFlag(pMaterial) & rpNTL_MATERIAL_SKIN_COLOR:
                        sSkinColorReal: "RwRGBAReal" = None
                        RwRGBARealFromRwRGBA(sSkinColorReal, GetSkinColor())

                        sColorReal.red = sColorReal.red * sSkinColorReal.red
                        sColorReal.green = sColorReal.green * sSkinColorReal.green
                        sColorReal.blue = sColorReal.blue * sSkinColorReal.blue
                    elif NtlMatExtGetFlag(pMaterial) & rpNTL_MATERIAL_HEAD_COLOR:
                        sHeadColorReal: "RwRGBAReal" = None
                        RwRGBARealFromRwRGBA(sHeadColorReal, GetHeadColor())

                        sColorReal.red = sColorReal.red * sHeadColorReal.red
                        sColorReal.green = sColorReal.green * sHeadColorReal.green
                        sColorReal.blue = sColorReal.blue * sHeadColorReal.blue

                    sColor: "RwRGBA" = None
                    sColor.red = RwUInt8((sColorReal.red)*255.)
                    sColor.green = RwUInt8((sColorReal.green)*255.)
                    sColor.blue = RwUInt8((sColorReal.blue)*255.)
                    sColor.alpha = RwUInt8((sColorReal.alpha)*255.)
                    RpMaterialSetColor(pMaterial, sColor)

def SetSkinColor(self, byRed, byGreen, byBlue) -> None:
    CNtlPLCharacter.SetSkinColor(byRed, byGreen, byBlue)

    UpdateAtomicsColor()

def SetHeadColor(self, byRed, byGreen, byBlue) -> None:
    CNtlPLCharacter.SetHeadColor(byRed, byGreen, byBlue)

    UpdateAtomicsColor()

def OnEventAlphaFade(self, pEventAlpha) -> None:
    # CLUMP의 경우는 SL단에서 처리하기 때문에, Model Tool에서 테스트를 위해서 여기서 수동으로 처리한다.
    # 하지만 Atomic의 경우는 PL단(PLCharacter)에서 처리하기 때문에 상위 클래스에 넘기면 된다.
    if pEventAlpha.eAlphaEventType == SEventAlpha.E_ALPHA_EVENT_CLUMP:
        GetAlphaBlendController().AddAlpha(pEventAlpha.nStartAlpha / 255.0, pEventAlpha.nDestAlpha / 255.0, pEventAlpha.fFadeTime, pEventAlpha.fLifeTime, False)
    elif pEventAlpha.eAlphaEventType == SEventAlpha.E_ALPHA_EVENT_ATOMIC:
        CNtlPLCharacter.OnEventAlphaFade(pEventAlpha)

def SetAlpha(self, byValue) -> None:
    RpToonInkSetOverallThickness(m_ToonData.pToonInk, byValue / 255.0)

    CNtlPLCharacter.SetAlpha(byValue)

    # RunTime Alpha를 넣어준다.
    SetApplyRunTimeAlpha(True)

    # RW's DXT1 Alpha Attr check
    SetDXT1AlphaCheck(byValue)

def SetWeightAlpha(self, fWeightValue) -> None:
    CNtlPLCharacter.SetWeightAlpha(fWeightValue)

    # Clump Alpha의 처리는 모델툴용으로 여기서 한다.
    SetAlpha((255.0 * fWeightValue))

    if fWeightValue <= 0.0:
        m_LinkEffectInstance.SetVisible(False)
    else:
        m_LinkEffectInstance.SetVisible(True)

def OnEventPostEffect(self, pEventPostEffect) -> None:
    pPLEntity = GetSceneManager().CreateEntity(PLENTITY_EFFECT, pEventPostEffect.szPostEffectName)

    if not pPLEntity:
        return

    # Center Fix Enable
    pPLEntity.SetPostEffect_CenterFixEnable(pEventPostEffect.bCenterFixEnable)

    if pEventPostEffect.eTarget == POST_EFFECT_TARGET_TYPE_SELF:
        if strlen(pEventPostEffect.szPCBoneName):
            sAttachAttr: "SPLAttachAttr" = None
            sAttachAttr.vOffsetPos = pEventPostEffect.v3dOffset
            AttachBone(pPLEntity, pEventPostEffect.szPCBoneName, sAttachAttr)
        else:
            AttachWorldPos(pPLEntity, pEventPostEffect.v3dOffset)
    elif pEventPostEffect.eTarget == POST_EFFECT_TARGET_TYPE_TARGET:
        pass  # TODO(snake): port the rest of this
        # 타겟으로 설정되어 있으면 타겟에 붙인다.


def OnEventColorChange(self, pEventColorChange) -> None:
    if pEventColorChange.eType == COLOR_CHANGE_TYPE_START:
        SetInkColor(pEventColorChange.colorEdge.red, pEventColorChange.colorEdge.green, pEventColorChange.colorEdge.blue)

        SetColor(pEventColorChange.colorBody.red, pEventColorChange.colorBody.green, pEventColorChange.colorBody.blue)

        SetAddColor(pEventColorChange.colorAdd.red, pEventColorChange.colorAdd.green, pEventColorChange.colorAdd.blue)
    elif pEventColorChange.eType == COLOR_CHANGE_TYPE_END:
        SetInkColor(0, 0, 0)
        SetColor(255, 255, 255)
        SetAddColor(0, 0, 0)
    elif pEventColorChange.eType == COLOR_CHANGE_TYPE_ANIM:
        SetInkColor(pEventColorChange.colorEdge.red, pEventColorChange.colorEdge.green, pEventColorChange.colorEdge.blue)

        SetColor(pEventColorChange.colorBody.red, pEventColorChange.colorBody.green, pEventColorChange.colorBody.blue)

        SetAddColor(pEventColorChange.colorAdd.red, pEventColorChange.colorAdd.green, pEventColorChange.colorAdd.blue)

        m_bRemoveColorChange = True

def OnEventStretch(self, pEventStretch) -> None:
    SetAnimUpdate(False)
    m_bStretchUpdate = True
    m_pStretchEvent = pEventStretch
    m_fStretchPullingSpeed = pEventStretch.fStretchSpeed

    # 기존 Bone 정보 저장
    uiScaleBoneIndex = GetBoneIndex(m_pStretchEvent.szScaleBone)
    uiBone1 = GetBoneIndex(m_pStretchEvent.szBoneName[0])
    uiBone2 = GetBoneIndex(m_pStretchEvent.szBoneName[1])

    m_bOrgBoneScale = GetBoneData().bBoneScale
    GetBoneData().bBoneScale = True
    m_fOrgBoneLength[0] = GetBoneData().BoneScale[uiBone1].fLength
    m_fOrgBoneLength[1] = GetBoneData().BoneScale[uiBone2].fLength
    m_fOrgBoneLength[2] = GetBoneData().BoneScale[uiScaleBoneIndex].fLength
    m_fOrgBoneWidth[0] = GetBoneData().BoneScale[uiBone1].fWidth
    m_fOrgBoneWidth[1] = GetBoneData().BoneScale[uiBone2].fWidth
    m_fOrgBoneWidth[2] = GetBoneData().BoneScale[uiScaleBoneIndex].fWidth

def UpdateStretch(self, fElapsed) -> None:
    if not m_bStretchUpdate:
        return

    if strlen(m_pStretchEvent.szScaleBone) == 0:
        return

    # measured from the foot of the model, it does not stand at the origin of the world
    vPos = GetPosition()
    vTarget = vPos + GetDirection() * 24.0
    vTarget.y = vPos.y + 1.0

    pMatHand = GetBoneMatrix(m_pStretchEvent.szScaleBone)
    uiScaleBoneIndex = GetBoneIndex(m_pStretchEvent.szScaleBone)
    uiBone1 = GetBoneIndex(m_pStretchEvent.szBoneName[0])
    uiBone2 = GetBoneIndex(m_pStretchEvent.szBoneName[1])
    posHand = *RwMatrixGetPos(pMatHand)
    fBoneDist = CNtlMath.GetLength(vPos, posHand)
    fTargetDist = CNtlMath.GetLength(vPos, vTarget)
    SetSBoneStretchTargetPos(vTarget, m_pStretchEvent.szAxisBone)

    if not m_bStretchPulling and (fBoneDist >= fTargetDist or fBoneDist > 26.0):
        m_fStretchPullingSpeed = m_pStretchEvent.fStretchSpeed
        m_bStretchPulling = True

        # 타겟 이펙트
        if strlen(m_pStretchEvent.szTargetEffect) > 0:
            pEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, m_pStretchEvent.szTargetEffect)
            AttachBone(pEffect, m_pStretchEvent.szScaleBone)

    m_fStretchPullingSpeed += m_fStretchPullingSpeed * m_pStretchEvent.fAccel * fElapsed  # 가속도
    if m_bStretchPulling:  # 당겨오는 상태
        GetBoneData().BoneScale[uiBone1].fLength -= m_fStretchPullingSpeed * fElapsed
        GetBoneData().BoneScale[uiBone2].fLength -= m_fStretchPullingSpeed * fElapsed

        if fBoneDist <= 2.0 or GetBoneData().BoneScale[uiBone1].fLength <= 0.0 or fBoneDist > 30.0 or GetBoneData().BoneScale[uiBone2].fLength <= 0.0:
            GetBoneData().bBoneScale = m_bOrgBoneScale
            GetBoneData().BoneScale[uiBone1].fLength = m_fOrgBoneLength[0]
            GetBoneData().BoneScale[uiBone1].fWidth = m_fOrgBoneWidth[0]
            GetBoneData().BoneScale[uiBone2].fLength = m_fOrgBoneLength[1]
            GetBoneData().BoneScale[uiBone2].fWidth = m_fOrgBoneWidth[1]
            GetBoneData().BoneScale[uiScaleBoneIndex].fLength = m_fOrgBoneLength[2]
            GetBoneData().BoneScale[uiScaleBoneIndex].fWidth = m_fOrgBoneWidth[2]
            m_bStretchUpdate = False
            m_bStretchPulling = False
            SetAnimUpdate(True)

            SetSBoneStretchTargetPos(ZeroAxis, "")
    else:  # 뻗어나가는 상태
        GetBoneData().BoneScale[uiBone1].fLength += m_fStretchPullingSpeed * fElapsed
        GetBoneData().BoneScale[uiBone1].fWidth = m_pStretchEvent.fWidth
        GetBoneData().BoneScale[uiBone2].fLength += m_fStretchPullingSpeed * fElapsed
        GetBoneData().BoneScale[uiBone2].fWidth = m_pStretchEvent.fWidth
        GetBoneData().BoneScale[uiScaleBoneIndex].fLength = m_pStretchEvent.fScaleSize
        GetBoneData().BoneScale[uiScaleBoneIndex].fWidth = m_pStretchEvent.fScaleSize

def SetEnvMap(self, _pName) -> None:
    if _pName:
        if m_pSEMTex:
            if m_pSEMTex.refCount > 1:
                RwTextureDestroy(m_pSEMTex)
            else:
                RwTextureDestroy(m_pSEMTex)
                m_pSEMTex = None

        m_pSEMTex = GetNtlResourceManager().LoadTexture(_pName, ".\\Texture\\EnvMap\\")
    else:
        if m_pSEMTex:
            if m_pSEMTex.refCount > 1:
                RwTextureDestroy(m_pSEMTex)
            else:
                RwTextureDestroy(m_pSEMTex)
                m_pSEMTex = None

def UpdateCameraShake(self, fElapsed) -> None:
    if m_fShakeFactor <= 0.0:
        m_fShakeFactor = m_fShakeMaxHeight = m_fShakeElapsedTime = 0.0
        CModelToolApplication.GetInstance().GetCamera().SetCameraOffset(ZeroAxis)
        CModelToolApplication.GetInstance().GetCamera().SetCameraLookAtOffset(ZeroAxis)
        return

    fDeltaShake = cos(m_fShakeElapsedTime * 110.)*(exp(-m_fShakeElapsedTime * 110./m_fShakeFactor))*m_fShakeMaxHeight
    m_fShakeElapsedTime += fElapsed

    vOffset = ZeroAxis
    vOffset.y = fDeltaShake

    CModelToolApplication.GetInstance().GetCamera().SetCameraOffset(vOffset)
    CModelToolApplication.GetInstance().GetCamera().SetCameraLookAtOffset(vOffset)

    if fabs(fDeltaShake) < NTL_EPSILON:
        m_fShakeFactor = m_fShakeMaxHeight = m_fShakeElapsedTime = 0.0
        CModelToolApplication.GetInstance().GetCamera().SetCameraOffset(ZeroAxis)
        CModelToolApplication.GetInstance().GetCamera().SetCameraLookAtOffset(ZeroAxis)
