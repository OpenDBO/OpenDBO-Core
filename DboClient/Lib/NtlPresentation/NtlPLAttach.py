# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLAttach.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLAttach.cpp` (499 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLAttach import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

RwFreeList* CNtlPLAttach.m_pAttachAttrFreeList = None

def AllocFreeList(self) -> "RwBool":
    NTL_FUNCTION("CNtlPLEntityFreeList::Create")

    NTL_PRE(m_pAttachAttrFreeList == 0)

    iBlockSize = 50
    m_pAttachAttrFreeList = RwFreeListCreate(len(SPLAttachAttr), iBlockSize, 16, rwMEMHINTDUR_GLOBAL)
    RWS_ASSERT(m_pAttachAttrFreeList, "attach entity failed to allocate free list")

    NTL_RETURN(True)

def DeAllocFreeList(self) -> None:
    NTL_FUNCTION("CNtlPLEntityFreeList::Destroy")


    if m_pAttachAttrFreeList:
        RwFreeListDestroy(m_pAttachAttrFreeList)
        m_pAttachAttrFreeList = 0

    NTL_RETURNVOID()

def __init__(self):
    m_pAttachParent = None
    SetFlags(NTL_PLEFLAG_ATTACH)

def __del__(self):
    AttachDestroy()

def Find(self, pPLAttachEntity) -> "RwBool":
    it: "ListAttachAttr.iterator" = None
    for it in range(m_listAttachAttr.begin(), m_listAttachAttr.end()):
        pAttachAttr = (*it)
        if pAttachAttr.pPLEntity == pPLAttachEntity:
            return True

    return False

def AttachDestroy(self) -> None:
    if m_pAttachParent:
        m_pAttachParent.Detach(self)
        m_pAttachParent = None

    it: "ListAttachAttr.iterator" = None
    for it in range(m_listAttachAttr.begin(), m_listAttachAttr.end()):
        pAttachAttr = (*it)
        if pAttachAttr.pPLEntity:
            pAttachAttr.pPLEntity.SetAttachParent(None)
        RwFreeListFree(m_pAttachAttrFreeList, pAttachAttr)

    m_listAttachAttr.clear()

def Update(self, fElapsed) -> "RwBool":
    it: "ListAttachAttr.iterator" = None
    for it in range(m_listAttachAttr.begin(), m_listAttachAttr.end()):
        pAttachAttr = (*it)
        if pAttachAttr.eType == PL_ATTACH_BONE:
            if GetBoneMatrix(pAttachAttr.chBoneName):
                pMatBone = RwMatrixCreate()

                RwMatrixCopy(pMatBone, GetBoneMatrix(pAttachAttr.chBoneName))
                RwMatrixScale(pMatBone, pAttachAttr.vScale, rwCOMBINEPRECONCAT)
                RwMatrixRotate(pMatBone, CNtlPLGlobal.m_vXAxisV3, pAttachAttr.vRot.x, rwCOMBINEPRECONCAT)
                RwMatrixTranslate(pMatBone, pAttachAttr.vOffsetPos, rwCOMBINEPRECONCAT)
                pAttachAttr.pPLEntity.SetMatrix(*pMatBone)

                RwMatrixDestroy(pMatBone)
        elif pAttachAttr.eType == PL_ATTACH_BONE_OFFSET_POS_ROOT_ROTATE_Y:
            pMatBone = GetBoneMatrix(pAttachAttr.chBoneName)
            pFrame = GetFrame()

            if pMatBone:
                pMat1 = RwMatrixCreate()
                RwMatrixCopy(pMat1, pFrame.ltm)
                pPos = RwMatrixGetPos(pMat1)

                pPos.x = pMatBone.pos.x + pAttachAttr.vOffsetPos.x
                pPos.y = pMatBone.pos.y + pAttachAttr.vOffsetPos.y
                pPos.z = pMatBone.pos.z + pAttachAttr.vOffsetPos.z
                pAttachAttr.pPLEntity.SetMatrix(*pMat1)

                RwMatrixDestroy(pMat1)
        elif pAttachAttr.eType == PL_ATTACH_WORLD_POS:
            vPos = GetPosition() + pAttachAttr.vOffsetPos
            pAttachAttr.pPLEntity.SetPosition(vPos)
        elif pAttachAttr.eType == PL_ATTACH_WORLD_POSANDROTATE:
            vResultOffset = ZeroAxis

            mat = GetMatrix()

            vPos = mat.pos
            mat.pos = ZeroAxis

            RwV3dTransformPoint(vResultOffset, pAttachAttr.vOffsetPos, mat)
            mat.pos = vPos + vResultOffset
            RwMatrixUpdate(mat)

            pAttachAttr.pPLEntity.SetMatrix(mat)
        elif pAttachAttr.eType == PL_ATTACH_WORLD_POS_HEIGHT:
            vPos = GetPosition()
            fWorldHeight = 0.0
            GetSceneManager().GetWorldHeight(vPos, fWorldHeight, None)
            vPos.y = fWorldHeight
            pAttachAttr.pPLEntity.SetPosition(vPos)

    CNtlPLEntity.Update(fElapsed)

    return True

def RenderToTexture(self) -> "RwBool":
    it: "ListAttachAttr.iterator" = None
    for it in range(m_listAttachAttr.begin(), m_listAttachAttr.end()):
        pAttachAttr = (*it)
        pAttachAttr.pPLEntity.RenderToTexture()

    return CNtlPLEntity.RenderToTexture()

def AttachBone(self, pPLAttachEntity, pBoneName, _pSPLAttachAttr=None*/) -> "RwBool":
    if Find(pPLAttachEntity):
        return False

    if pPLAttachEntity.GetAttachParent():
        DBO_TRACE(pPLAttachEntity.GetName(), "already attached other presentation object")
        DBO_TRACE(not pPLAttachEntity.GetName(), pPLAttachEntity.GetName() << "- already attached other presentation object")
        return False

    pMatBone = GetBoneMatrix(pBoneName)
    if pMatBone == None:
        DBO_TRACE(GetName(), "presentation object not exist bone")
        DBO_TRACE(not GetName(), GetName() << "- presentation object not exist bone")
        return False

    pAttachAttr = SPLAttachAttr(RwFreeListAlloc(m_pAttachAttrFreeList, rwMEMHINTDUR_GLOBAL))
    pAttachAttr.pPLEntity = pPLAttachEntity
    pAttachAttr.eType = PL_ATTACH_BONE

    if _pSPLAttachAttr:
        pAttachAttr.vOffsetPos = _pSPLAttachAttr.vOffsetPos
        pAttachAttr.vScale = _pSPLAttachAttr.vScale
        pAttachAttr.vRot = _pSPLAttachAttr.vRot
    else:
        pAttachAttr.vOffsetPos.x = 0.0
        pAttachAttr.vOffsetPos.y = 0.0
        pAttachAttr.vOffsetPos.z = 0.0
        pAttachAttr.vScale.x = 1.0
        pAttachAttr.vScale.y = 1.0
        pAttachAttr.vScale.z = 1.0
        pAttachAttr.vRot.x = 0.0
        pAttachAttr.vRot.y = 0.0
        pAttachAttr.vRot.z = 0.0

    DBO_ASSERT(strlen(pBoneName) < MAX_ATTR_BONE_NAME, pPLAttachEntity.GetName() << "(" << pBoneName << ") - AttachBone Name length MAX_ATTR_BONE_NAME over")

    strcpy_s(pAttachAttr.chBoneName, MAX_ATTR_BONE_NAME, pBoneName)

    pPLAttachEntity.SetAttachParent(self)

    m_listAttachAttr.push_back(pAttachAttr)

    # Items and effects apply immediately.
    if pPLAttachEntity.GetClassType() == PLENTITY_ITEM or pPLAttachEntity.GetClassType() == PLENTITY_EFFECT or pPLAttachEntity.GetClassType() == PLENTITY_LIGHT_OBJECT:
        CNtlPLAttach.Update(0.0)

    return True

#
# RwBool CNtlPLAttach::AttachBoneOffset( CNtlPLAttach* pPLAttachEntity, const RwChar* pBoneName, RwV3d vOffset )
# {
# if(AttachBone(pPLAttachEntity, pBoneName))
# {
# SPLAttachAttr* pAttachAttr = *(m_listAttachAttr.rbegin());
# if(pAttachAttr)
# {
# pAttachAttr->vOffsetPos = vOffset;
# }
#
# return TRUE;
# }
#
# return FALSE;
# }

def AttachBoneOffsetPosRootRotateY(self, pPLAttachEntity, pBoneName, vOffset) -> "RwBool":
    if Find(pPLAttachEntity):
        return False

    if pPLAttachEntity.GetAttachParent():
        DBO_TRACE(pPLAttachEntity.GetName(), "already attached other presentation object")
        DBO_TRACE(not pPLAttachEntity.GetName(), pPLAttachEntity.GetName() << "- already attached other presentation object")
        return False

    pAttachAttr = SPLAttachAttr(RwFreeListAlloc(m_pAttachAttrFreeList, rwMEMHINTDUR_GLOBAL))
    pAttachAttr.pPLEntity = pPLAttachEntity
    pAttachAttr.eType = PL_ATTACH_BONE_OFFSET_POS_ROOT_ROTATE_Y
    pAttachAttr.vOffsetPos = vOffset

    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
    strcpy_s(pAttachAttr.chBoneName, MAX_ATTR_BONE_NAME, pBoneName)
    # #else
    strcpy(pAttachAttr.chBoneName, pBoneName)
    # #endif

    pPLAttachEntity.SetAttachParent(self)

    m_listAttachAttr.push_back(pAttachAttr)

    if pPLAttachEntity.GetClassType() == PLENTITY_EFFECT:
        CNtlPLAttach.Update(0.0)

    return True

def AttachWorldPos(self, pPLAttachEntity, vOffset) -> "RwBool":
    if Find(pPLAttachEntity):
        return False

    if pPLAttachEntity.GetAttachParent():
        DBO_TRACE(pPLAttachEntity.GetName(), "already attached other presentation object")
        DBO_TRACE(not pPLAttachEntity.GetName(), pPLAttachEntity.GetName() << "- already attached other presentation object")
        return False

    pAttachAttr = SPLAttachAttr(RwFreeListAlloc(m_pAttachAttrFreeList, rwMEMHINTDUR_GLOBAL))
    pAttachAttr.pPLEntity = pPLAttachEntity
    pAttachAttr.eType = PL_ATTACH_WORLD_POS
    pAttachAttr.vOffsetPos = vOffset

    pPLAttachEntity.SetAttachParent(self)

    m_listAttachAttr.push_back(pAttachAttr)

    if pPLAttachEntity.GetClassType() == PLENTITY_EFFECT:
        CNtlPLAttach.Update(0.0)

    return True

def AttachWorldPosAndRotate(self, pPLAttachEntity, vOffset) -> "RwBool":
    if Find(pPLAttachEntity):
        return False

    if pPLAttachEntity.GetAttachParent():
        DBO_TRACE(pPLAttachEntity.GetName(), "already attached other presentation object")
        DBO_TRACE(not pPLAttachEntity.GetName(), pPLAttachEntity.GetName() << "- already attached other presentation object")
        return False

    pAttachAttr = SPLAttachAttr(RwFreeListAlloc(m_pAttachAttrFreeList, rwMEMHINTDUR_GLOBAL))
    pAttachAttr.pPLEntity = pPLAttachEntity
    pAttachAttr.eType = PL_ATTACH_WORLD_POSANDROTATE
    pAttachAttr.vOffsetPos = vOffset

    pPLAttachEntity.SetAttachParent(self)

    m_listAttachAttr.push_back(pAttachAttr)

    if pPLAttachEntity.GetClassType() == PLENTITY_EFFECT:
        CNtlPLAttach.Update(0.0)

    return True

def AttachWorldPosHeight(self, pPLAttachEntity) -> "RwBool":
    if Find(pPLAttachEntity):
        return False

    if pPLAttachEntity.GetAttachParent():
        DBO_TRACE(pPLAttachEntity.GetName(), "already attached other presentation object")
        DBO_TRACE(not pPLAttachEntity.GetName(), pPLAttachEntity.GetName() << "- already attached other presentation object")
        return False

    pAttachAttr = SPLAttachAttr(RwFreeListAlloc(m_pAttachAttrFreeList, rwMEMHINTDUR_GLOBAL))
    pAttachAttr.pPLEntity = pPLAttachEntity
    pAttachAttr.eType = PL_ATTACH_WORLD_POS_HEIGHT

    pPLAttachEntity.SetAttachParent(self)

    m_listAttachAttr.push_back(pAttachAttr)

    if pPLAttachEntity.GetClassType() == PLENTITY_EFFECT:
        CNtlPLAttach.Update(0.0)

    return True

def Attach(self, pPLAttachEntity) -> "RwBool":
    if not pPLAttachEntity or Find(pPLAttachEntity):
        return False

    if pPLAttachEntity.GetAttachParent():
        DBO_TRACE(pPLAttachEntity.GetName(), "already attached other presentation object")
        DBO_TRACE(not pPLAttachEntity.GetName(), pPLAttachEntity.GetName() << "- already attached other presentation object")
        return False

    pAttachAttr = SPLAttachAttr(RwFreeListAlloc(m_pAttachAttrFreeList, rwMEMHINTDUR_GLOBAL))
    ZeroMemory(pAttachAttr, len(SPLAttachAttr))

    pAttachAttr.pPLEntity = pPLAttachEntity
    pAttachAttr.eType = PL_ATTACH_NONE

    pPLAttachEntity.SetAttachParent(self)

    m_listAttachAttr.push_back(pAttachAttr)

    return True

def Detach(self, pPLAttachEntity) -> None:
    it: "ListAttachAttr.iterator" = None
    for it in range(m_listAttachAttr.begin(), m_listAttachAttr.end()):
        pAttachAttr = (*it)
        if pAttachAttr.pPLEntity == pPLAttachEntity:
            RwFreeListFree(m_pAttachAttrFreeList, pAttachAttr)
            m_listAttachAttr.erase(it)
            pPLAttachEntity.SetAttachParent(None)
            return

def SetAttachParent(self, pPLAttachEntity) -> None:
    m_pAttachParent = pPLAttachEntity

    # If the parent is hidden, the child is also hidden
    if pPLAttachEntity:
        SetVisible(pPLAttachEntity.IsVisible(0))  # < 0 so effects like quest icon work, when npc is not in camera

def GetAttachParent(self) -> "CNtlPLAttach":
    return m_pAttachParent

def CreateWeightElapsedController(self, fLifeTime, fWeightValue) -> None:
    CNtlPLEntity.CreateWeightElapsedController(fLifeTime, fWeightValue)

    it: "ListAttachAttr.iterator" = None
    for it in range(m_listAttachAttr.begin(), m_listAttachAttr.end()):
        pAttachAttr = (*it)
        pAttachAttr.pPLEntity.CreateWeightElapsedController(fLifeTime, fWeightValue)

def DeleteWeightElapsedController(self) -> None:
    CNtlPLEntity.DeleteWeightElapsedController()

    it: "ListAttachAttr.iterator" = None
    for it in range(m_listAttachAttr.begin(), m_listAttachAttr.end()):
        pAttachAttr = (*it)
        pAttachAttr.pPLEntity.DeleteWeightElapsedController()

def SetVisible(self, bVisible) -> None:
    CNtlPLEntity.SetVisible(bVisible)

    it: "ListAttachAttr.iterator" = None
    for it in range(m_listAttachAttr.begin(), m_listAttachAttr.end()):
        pAttachAttr = (*it)
        if pAttachAttr and pAttachAttr.pPLEntity:
            pAttachAttr.pPLEntity.SetVisible(bVisible)


def SetCullFlags(self, uiFlag, bCulled) -> None:
    CNtlPLEntity.SetCullFlags(uiFlag, bCulled)

    it: "ListAttachAttr.iterator" = None
    for it in range(m_listAttachAttr.begin(), m_listAttachAttr.end()):
        pAttachAttr = (*it)
        if pAttachAttr and pAttachAttr.pPLEntity:
            pAttachAttr.pPLEntity.SetCullFlags(uiFlag, bCulled)


def SetCullFlags(self, uiFlag) -> None:
    CNtlPLEntity.SetCullFlags(uiFlag)

    it: "ListAttachAttr.iterator" = None
    for it in range(m_listAttachAttr.begin(), m_listAttachAttr.end()):
        pAttachAttr = (*it)
        if pAttachAttr and pAttachAttr.pPLEntity:
            pAttachAttr.pPLEntity.SetCullFlags(uiFlag)
