# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/MTItem.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/MTItem.cpp` (191 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from ModelToolApplication import *  # noqa: F403 (it is fine)

from MTItem import *  # noqa: F403 (it is fine)

def __init__(self):
    SetFlags(NTL_PLEFLAG_PICKING | NTL_PLEFLAG_ATTACH)
    SetClassType(PLENTITY_ITEM)

    m_pProperty = None
    m_pProperty = CNtlPLItemProperty()

    m_bEnableTrace = True
    m_bEquipView = False

def __del__(self):
    Destroy()
    NTL_DELETE(m_pProperty)

def new(size) -> "void* CMTItem.operator":
    return .operator new(size)

def delete(pObj) -> "void CMTItem.operator":
    .operator delete(pObj)

def Create(self, szDffFileName, bEquip=False */) -> "RwBool":
    if not szDffFileName:
        return False

    if m_pResourceClump:
        Destroy()

    m_pResourceClump = CNtlPLResourceManager.GetInstance().LoadClump(szDffFileName, CModelToolApplication.GetInstance().GetTexturePath())
    if not m_pResourceClump:
        return False

    # Atomic List를 보관을 하고 있는다. m_pOwner에 장착이 되는 Skin인 경우는
    # Clone을 한다 -> 왜? 캐릭터의 Clump가 atomic을 들고 있고, Item 객체도 Atomic을 들고 있기 때문에
    # Clone을 하지 않으면 두번 delete되어 뻑이난다.
    if bEquip and g_CheckItemBody(GetResType()):
        Helper_SetClumpAllAtomics(m_pResourceClump.GetClump(), m_vecAtomicList, True)
    else:
        Helper_SetClumpAllAtomics(m_pResourceClump.GetClump(), m_vecAtomicList, False)

    Helper_GetBoneList(m_pResourceClump.GetClump(), m_mapFrame)

    for i in range(0, m_vecAtomicList.size()):
        pAtomic = m_vecAtomicList[i].pData
        RpNtlAtomicSetData(pAtomic, self)
        Helper_SetAtomicAllMaterialSkinInfo(pAtomic)

        pGeom = RpAtomicGetGeometry(pAtomic)
        if pGeom:
            nMatCount = RpGeometryGetNumMaterials(pGeom)
            for i in range(0, nMatCount):
                pMaterial = RpGeometryGetMaterial(pGeom, i)
                if pMaterial:
                    # get through the proper renderpipe
                    RpNtlMaterialSetRenderCB(pMaterial, CNtlPLCharacter.fpRenderCB)


    m_sScheduleResInfo.bLoadComplete = True
    m_sScheduleResInfo.bVisible = True
    m_eInstanceEquipSlotType = m_pProperty.GetEquipSlotType()
    m_bEquipView = bEquip
    AddWorld()

    if not m_MTClump.Create(m_pResourceClump.GetClump(), szDffFileName):
        return False

    m_MTClump.SetCartoon()

    # Link Effect를 설정한다.
    for i in range(0, m_pProperty.m_vLinkEffect.size()):
        pEventLinkEffect = m_pProperty.m_vLinkEffect[i]
        AttachLinkEffect(pEventLinkEffect)

    SetPosition(m_pProperty.GetAttachOffset())

    SetEMUV()

    return True

def Destroy(self) -> None:
    CNtlPLItem.Destroy()

def GetLinkEffectFromName(self, szName) -> "CNtlInstanceEffect":
    return m_LinkEffectInstance.GetLinkEffectFromName(szName)


def SetRemoveEquip(self) -> None:
    if g_CheckItemBody(GetResType()):
        pOwnerClump = m_pOwner.GetClump()

        m_pOwner.RemoveWorld()
        for i in range(0, m_vecAtomicList.size()):
            pAtomic = m_vecAtomicList[i].pData
            NTL_ASSERTE(pAtomic)
            RpClumpRemoveAtomic(pOwnerClump, pAtomic)
            RpAtomicSetFrame(pAtomic, m_vecAtomicList[i].pFrame)
            RpSkinAtomicSetHAnimHierarchy(pAtomic, None)
        m_pOwner.AddWorld()
    else:
        SetVisible(False)
        m_pOwner.Detach(self)

    m_sScheduleResInfo.bApplyedEquip = False
    m_pOwner = None

def SetVisible(self, bVisible) -> None:
    if not m_pResourceClump:
        return

    if not m_pResourceClump.GetClump() or not CNtlPLGlobal.m_pRpWorld:
        return

    m_sScheduleResInfo.bVisible = bVisible

    CNtlPLAttach.SetVisible(bVisible)

    # Link Effect도 지운다.
    m_LinkEffectInstance.SetVisible(bVisible)

    if not bVisible:
        m_bAnimUpdate = False
        m_bVisualEffect = False
    else:
        m_bAnimUpdate = True

def AddWorld(self) -> None:
    if not m_bEquipView or not g_CheckItemBody(GetResType()):
        if RpClumpGetWorld( m_pResourceClump.GetClump() ) == None:
            RpWorldAddClump(CNtlPLGlobal.m_pRpWorld, m_pResourceClump.GetClump())

def RemoveWorld(self) -> None:
    if m_pResourceClump and (not m_bEquipView or g_CheckItemBody(GetResType())):
        if RpClumpGetWorld( m_pResourceClump.GetClump() ):
            RpWorldRemoveClump(CNtlPLGlobal.m_pRpWorld, m_pResourceClump.GetClump())
