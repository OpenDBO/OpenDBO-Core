# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLItem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLItem.h` (315 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLItem.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2005. 11. 2.
# Abstract		: NTL CNtlPLItem
#
# Desc         :
#
# #ifndef _CNTL_PL_ITEM_  (preprocessor? i barely know her)
_CNTL_PL_ITEM_ = True

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLAttach import *  # noqa: F403 (it is fine)
from NtlPLResource import *  # noqa: F403 (it is fine)
from NtlPLItemProperty import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)
from NtlPLEntityRenderHelpers import *  # noqa: F403 (it is fine)
from NtlPLLinkEffect import *  # noqa: F403 (it is fine)
from NtlInstanceTraceSystem import *  # noqa: F403 (it is fine)
from NtlAnimLayer import *  # noqa: F403 (it is fine)
from NtlInstanceUpgradeEffectSystem import *  # noqa: F403 (it is fine)


@dataclass  # was a struct
class SPLItemCreateParam(SPLEntityCreateParam):
    self.eItemEquipSlotType: "EItemEquipSlotType" = None
    self.byUpgrade: "RwUInt8" = None

    def __init__(self, byUpgrade):
        pass


CNtlPLCharacter = object  # forward declaration (python: "what is a forward declaration")
CNtlPLItemEMUVController = object  # forward declaration (python: "what is a forward declaration")


class CNtlPLItem(CNtlPLAttach):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    self.m_pProperty: "CNtlPLItemProperty" = None  #/< Item Property
    self.m_pResourceClump: "CNtlPLResource" = None  #/< Item Resource

    self.m_matWorld: "RwMatrix" = None  #/< Item의 World Matrix

    self.m_mapFrame: "FRAME_MAP" = None  #/< Bone Info
    self.m_vecAtomicList: "ENTITY_ATOMIC_VEC" = None  #/< Atomic List

    self.m_pOwner: "CNtlPLCharacter" = None  #/< Equip Item일 경우 소유자

    self.m_sScheduleResInfo: "SItemScheduleResInfo" = None  #/< Schedule Loading 관련 Resource 정보들
    self.m_eInstanceEquipSlotType: "EItemEquipSlotType" = None  #/< Instance Equip Slot Type


    self.m_pBaseTexture: "RwTexture" = None  #/< Base Texture
    self.m_pMultiTexture: "RwTexture" = None  #/< Multi Texture

    self.m_sColor: "RwRGBA" = None  #/< Color
    self.m_sAddColor: "RwRGBA" = None
    self.m_bRunTimeAlpha: "RwBool" = None

    self.m_ToonData: "SToonData" = None  #/< Toon Ink, Toon Paint (Item에서는 기본으로 생성이 되지 않는다.)
    #/< Character에만 적용이 되므로 Character Equip 될 때 생성이 된다.

    self.m_LinkEffectInstance: "CNtlPLLinkEffect" = None  #/< LinkEffect Instance들을 관리하는 객체
    self.m_bEnableTrace: "RwBool" = None  #/< 궤적 이펙트 표현 유무
    self.m_bEnableUpgradeEffect: "RwBool" = None  #/< Upgrade Effect 표현 유무 플래그

    # Item의 Animation 관련
    self.m_pBaseHierarchy: "RpHAnimHierarchy" = None  #/< Item의 Hierarchy
    self.m_pAnimLayer: "CNtlAnimLayer" = None  #/< 애니메이션 레이어
    self.m_pInstanceAnimTable: "CNtlInstanceAnimTable" = None  #/< Animation Resource Instance Table
    self.m_uiCurAnimKey: "RwUInt32" = None  #/< 현재 적용되고 있는 AnimKey
    self.m_bAnimUpdate: "RwBool" = None  #/< Animation Update 유무

    self.m_bVisualEffect: "RwBool" = None  #/< VisualEffect 부착 유무

    self.m_nGrade: "RwInt32" = None  #/< Item의 Grade
    list m_pUpgradeEffects  #/< 생성된 Upgrade Effect들의 벡터

    self.m_pUVTexture: "RwTexture" = None  #/< U,V Texture
    self.m_pUVMatrix: "RwMatrix" = None  #/< U,V Texture Matrix

    # fake sphere enviroment uv ani effect controller for each upgrade level
    self.m_pEMUVController: "CNtlPLItemEMUVController" = None

    # DOGI emblem textures
    self.m_pDogiEmblemTex: "RwTexture" = None

    # DOGI emblem color
    self.m_DogiBeltClr: "RwRGBA" = None

    # DOGI editing color
    self.m_DogiEditedColor: "RwRGBA" = None

    # default render callback
    self.m_fnDefRenderCallBack: "RpAtomicCallBackRender" = None

    self.m_SimpleMaterial: "RwBool" = None

    self.m_PetrifyMaterial: "RwBool" = None

    # protected:  (we are all consenting adults here)
    def CreateAnimData(self, uiAnimKey) -> "RwBool": ...  #/< Animation 관련 데이터를 설정한다.

    def SetThreadSafeProperty(self, pData) -> "RwBool": ...
    def CreateScheduling(self, pParam) -> "RwBool": ...
    def CreateThreadSafe(self) -> "RwBool": ...
    def SetApplyRunTimeAlpha(self) -> None: ...

    # set enviroment map & uv ani
    def SetEMUV(self) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    # 오버라이딩 메소드
    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> "RwBool": ...
    def Render(self) -> "RwBool": ...

    # #ifdef dNTL_WORLD_CULLING_NEW
    def CullingTest(self, pRwCamera, uiRenderFrame) -> "RwBool": ...
    # #endif

    def CallSchedulingResource(self, pResource) -> None: ...

    def SetVisible(self, bVisible) -> None: ...

    def GetItemScheduleResInfo(self) -> "SItemScheduleResInfo":
        return &m_sScheduleResInfo
    def IsSchedulingLoadingComplete(self) -> "RwBool":
        return m_sScheduleResInfo.bLoadComplete

    def RenderToTexture(self) -> "RwBool": ...

    def GetFrame(self) -> "RwFrame": ...

    def SetEMUVController(self, _Activation) -> "VOID": ...
    #virtual CNtlPLResource* GetResourceClump() { return m_pResourceClump; }
    #virtual CNtlPLItemEMUVController* GetEMUVController() { return m_pResourceClump; }
    def GetResource(self) -> "CNtlPLResource":
        return m_pResourceClump

    def SetProperty(self, pProperty) -> "RwBool": ...
    def GetProperty(self) -> "CNtlPLItemProperty":
        return m_pProperty

    def AddWorld(self) -> None: ...
    def RemoveWorld(self) -> None: ...
    def IsExistWorld(self) -> "RwBool": ...

    def SetPosition(self, pPos) -> None: ...
    def SetMatrix(self, matWorld) -> None: ...
    def GetMatrix(self) -> "RwMatrix":
        return m_matWorld

    def GetBoneMatrix(self, pszBoneName) -> "RwMatrix": ...
    def GetBoneByName(self, pszBoneName) -> "RwFrame": ...

    def GetResType(self) -> "EItemResType":
        NTL_ASSERTE(m_pProperty)
        return m_pProperty.GetResType()

    def SetEquipSlotType(self, eEquipSlotType) -> None:
        m_eInstanceEquipSlotType = eEquipSlotType
    def GetEquipSlotType(self) -> "EItemEquipSlotType":
        return m_eInstanceEquipSlotType

    def SetBaseTexture(self, pTexture) -> None: ...
    def SetMultiTexture(self, pTexture) -> None: ...

    def GetBaseTexture(self) -> "RwTexture":
        return m_pBaseTexture
    def GetMultiTexture(self) -> "RwTexture":
        return m_pMultiTexture

    def GetUVTexture(self) -> "RwTexture":
        return m_pUVTexture
    def GetUVMatrix(self) -> "RwMatrix":
        return m_pUVMatrix

    def SetAlpha(self, byValue) -> None: ...
    def SetWeightAlpha(self, fWeightValue) -> None: ...

    def SetColor(self, byRed, byGreen, byBlue) -> None: ...
    def SetAddColor(self, byRed, byGreen, byBlue) -> None: ...

    def GetColor(self) -> "RwRGBA":
        return &m_sColor
    def GetAddColor(self) -> "RwRGBA":
        return &m_sAddColor

    def GetToonData(self) -> "SToonData": ...

    def SetChangeEquip(self, pOwner, bApplyAttach=True) -> None: ...
    def SetRemoveEquip(self) -> None: ...

    def SetApplyEquipData(self) -> None: ...
    def SetApplyEquipDataOwner(self, pAtomic, pOwner) -> None: ...

    def GetOwner(self) -> "CNtlPLCharacter":
        return m_pOwner

    def GetEnableVisualEffect(self) -> "RwBool":  #/< Visual Effect 부착 유무를 반환한다.
        return m_bVisualEffect
    def AttachVisualEffect(self, pInstanceEffect, pEventVisualEffect) -> "RwBool": ...

    def GetVecLinkEffect(self) -> "VecLinkEffect":  #/< LinkEffect Vector를 반환한다.
        return &(m_LinkEffectInstance.m_vecLinkEffect)
    def AttachLinkEffect(self, pEventLinkEffect) -> "CNtlInstanceEffect": ...  #/< Link Effect를 Attach 시킨다.
    def DetachLinkEffect(self, pLinkEffect) -> "RwBool": ...

    def SetEnableTrace(self, bEnable) -> None:  #/< 궤적 이펙트 표현유무를 설정한다.
        m_bEnableTrace = bEnable
    def GetEnableTrace(self) -> "RwBool":  #/< 궤적 이펙트 표현유무를 반환한다.
        return m_bEnableTrace
    def ActiveTraceEffect(self, pEventTrace) -> "RwBool": ...  #/< 궤적 이펙트를 표현한다.

    def SetUpgradeEffect(self, eGrade) -> "RwBool": ...  #/< Item의 Grade Effect를 설정한다.
    def GetUpgradeEffect(self) -> "RwInt32":
        return m_nGrade
    def SetEnableUpgradeEffect(self, bEnable) -> None: ...  #/< Item의 Grade Effect 사용 유무를 설정한다.

    def SetEffect(self, eGrade, effect, bone1=None, bone2=None) -> None: ...

    def GetSubWeaponOffset(self) -> "RwV3d":
        return m_pProperty.GetAttachOffset()

    def SetAnimation(self, uiAnimKey, fStartTime=0.0, bLoop=True) -> "RwBool": ...  #/< Animation을 적용한다.
    def CallBackBaseAnim(self, pEventData) -> "int": ...  #/< Animation Event의 CallBack 함수

    def SetAnimUpdate(self, bAnimUpdate) -> None:  #/< Animation의 업데이트 유무를 설정한다.
        m_bAnimUpdate = bAnimUpdate
    def GetAnimUpdate(self) -> "RwBool":  #/< Animation의 업데이트 유무를 반환한다.
        return m_bAnimUpdate
    def GetBaseDurationAnimTime(self) -> "RwReal": ...  #/< Animation의 Play Time을 반환한다.
    def IsHaveAnimData(self) -> "RwBool": ...  #/< 애니메이션 데이터가 세팅되어 있는지 반환한다.

    # DOGI interfaces
    def GetDogiEmblem(self) -> "RwTexture":
        return m_pDogiEmblemTex
    def GetDogiBeltColor(self) -> "RwRGBA":
        return &m_DogiBeltClr
    def SetDogiBeltColor(self, _BeltRGBA) -> "RwBool": ...
    def SetDogiEditedColor(self, _DogiEditedColor) -> "VOID": ...
    def GetDogiEditedColor(self) -> "RwRGBA":
        return &m_DogiEditedColor
    def AttachDogiEmblem(self, _pTexture) -> "RwBool": ...
    def DetachDogiEmblem(self) -> "RwBool": ...

    def SetToonEdgeVisibility4CurEquipItem(self, _Visibility) -> "VOID": ...

    def SetSimpleMaterial(self, _SimpleMaterial) -> None:
        m_SimpleMaterial = _SimpleMaterial
    def GetSimpleMaterial(self) -> "RwBool":
        return m_SimpleMaterial
    def CreateSimpleMaterial(self) -> None: ...
    def RestoreSimpleMaterial(self) -> None: ...

    def SetPetrifyMaterial(self, _PetrifyFlag) -> "VOID":
        m_PetrifyMaterial = _PetrifyFlag
    def GetPetrifyMaterial(self) -> "RwBool":
        return m_PetrifyMaterial
    def CreatePetrifyMaterial(self) -> None: ...
    def RestorePetrifyMaterial(self) -> None: ...

    def GetMeshFilePrefixName(self, _MeshFileName) -> "RwBool": ...

# #endif
#
# #pragma once
#
#
# using std::map;
# using std::vector;
# #include <map>
# #include <vector>
#
#
# enum eTIME_LINE_LIST_ID
# {
# eTLLI_ITEM_UPGRADE_LVL_3 = 0,
# eTLLI_ITEM_UPGRADE_LVL_4,
# };
#
#
# struct sTIME_LINE_BLOCK
# {
# // allocated time for this time block
# RwReal _Time;
#
# // activation switch flag
# RwBool _Switch;
#
# sTIME_LINE_BLOCK::sTIME_LINE_BLOCK()
# {
# _Time	= 0.0f;
# _Switch	= FALSE;
# }
# };
#
# class CTimeLineActor
# {
# public:
# CTimeLineActor();
# virtual ~CTimeLineActor();
#
# private:
# RwInt32 m_CurTLBIdx;
# RwReal	m_CurTLBAccumulatedTime;
# };
#
# class CNtlTimeLine
# {
# public:
# CNtlTimeLineContainer();
# virtual ~CNtlTimeLineContainer();
#
# private:
# // time line block vector
# typedef std::vector<sTIME_LINE_BLOCK>	tTLB_VEC;
# typedef tTLB_VEC::iterator				tTLB_VEC_ITER;
#
# // time line map
# typedef std::map<eTIME_LINE_LIST_ID, tTLB_VEC>	tTLL_MAP;
# typedef tTLL_MAP::iterator						tTLL_MAP_ITER;
#
# private:
# VOID RegisterTLL();
#
# public:
# VOID Create();
# VOID Destroy();
# };
