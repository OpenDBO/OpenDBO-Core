# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLObject.h` (778 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLObject.h
# Author		: HyungSuk Jang
# Copyright	: (주)NTL
# Date			: 2005. 8. 11
# Abstract		: Presentation layer object entity class
#
# Desc         :
#

# #ifndef __NTL_PLOBJECT_H__  (preprocessor? i barely know her)
__NTL_PLOBJECT_H__ = True

# 형석 잠시 주석처리.
# #define FADE_OBJECT_TIME        2.0f                ///< Object가 Fade In/Out에 걸리는 시간
FADE_EFFECT_GAP_TIME = 1.0 ///< Effect가 표시된후 얼마후에 Object를 표시할지의 Gap

from NtlPLAttach import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlAtomic import *  # noqa: F403 (it is fine)
from NtlPLResource import *  # noqa: F403 (it is fine)
from NtlPLObjectProperty import *  # noqa: F403 (it is fine)
from NtlPLUVAnim import *  # noqa: F403 (it is fine)
from NtlPLLinkEffect import *  # noqa: F403 (it is fine)
from NtlAnimLayer import *  # noqa: F403 (it is fine)
from NtlPLEntityRenderHelpers import *  # noqa: F403 (it is fine)
from OccluderProxy import *  # noqa: F403 (it is fine)
from NtlPLObjectType import *  # noqa: F403 (it is fine)

# #include <vector>
# using std::vector;

# typedef union
if True:  # scoped block (python does not have those, so here is an if)
    uv: "RwTexCoords" = None
    intUV = [None] * 2  # was RwUInt32[2]
LtMapIntUV_

@dataclass  # was a struct
class sSCHEDULING_LM_ATOM_PROP:
    def __init__(self):
        _pTexCoords = None

    def __del__(self):
        NTL_ARRAY_DELETE(_pTexCoords)

    self._szAtomName = [None] * 64  # was RwChar[64]
    self._szTexName = [None] * 64  # was RwChar[64]
    self._UVCnt: "RwInt32" = None
    self._pTexCoords: "RwTexCoords" = None

@dataclass  # was a struct
class sSCHEDULING_LM_PROP:
    self._uiLtMapObjectFlags: "RwUInt32" = None
    self._uiLtMapMaterialFlags: "RwUInt32" = None

    vector<sSCHEDULING_LM_ATOM_PROP*> _vecSchedulingLMAtomProp

#/ 스케쥴링 로딩시 필요한 정보를 담는 구조체
@dataclass  # was a struct
class SObjectSchedulingInfo:
    self.bLoadComplete: "RwBool" = None
    self.uiAnimKey: "RwUInt32" = None
    self.fAnimStartTime: "RwReal" = None
    self.bAnimLoop: "RwBool" = None

    def __init__(self):
        bLoadComplete = False
        uiAnimKey = 0
        fAnimStartTime = 0.0
        bAnimLoop = False

CNtlPLEntityAlphaWeightBlend = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class SPLObjectCreateParam(SPLEntityCreateParam):
    self.bLoadMap: "RwBool" = None  # 맵을 로드할때(Fade가 적용되지 않아야 할때)는 True, 아니면 False

SCollisionInfo = object  # forward declaration (python: "what is a forward declaration")
RpHAnimHierarchy = object  # forward declaration (python: "what is a forward declaration")
RwFrame = object  # forward declaration (python: "what is a forward declaration")
SPLLightObjectCreateParam = object  # forward declaration (python: "what is a forward declaration")

CNtlPLResource = object  # forward declaration (python: "what is a forward declaration")
CNtlWorldShadow = object  # forward declaration (python: "what is a forward declaration")

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE

class CNtlPLObject(CNtlPLAttach, COccluderProxy):
    # public:  (we are all consenting adults here)
    #/ Fade System에 사용될 Flag값
    class EObjectFadeState(IntEnum):
        FADE_VISIBLE = auto()
        FADE_IN_OBJECT = auto()
        FADE_IN_EFFECT = auto()
        FADE_OUT_OBJECT = auto()
        FADE_OUT_EFFECT = auto()
        FADE_NOT_VISIBLE = auto()

    # public:  (we are all consenting adults here)
    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> "RwBool": ...

    def Render(self) -> "RwBool": ...
    def RenderToTexture(self) -> "RwBool": ...

    # Occluder Proxy 생성 관련.
    def CreateOccluderProxy(self) -> "RwBool": ...

    # #ifdef dNTL_WORLD_CULLING_NEW
    def CullingTest(self, pRwCamera, uiRenderFrame) -> "RwBool": ...
    # #else
    def CullingTest(self, pRwCamera) -> "RwBool": ...
    # #endif
    def IsCullingTestAllAtomic(self) -> "RwBool": ...  #/< 현재 설정된 애니메이션이 Culling Atomic 체크인지 반환한다.

    def SetProperty(self, pData) -> "RwBool": ...
    def GetProperty(self) -> "CNtlPLObjectProperty":
        return m_pProperty

    def AddWorld(self) -> None: ...
    def RemoveWorld(self) -> None: ...

    def CallPreSchedulingResource(self) -> None: ...
    def CallSchedulingResource(self, pResource) -> None: ...
    def CallSchedulingResourceOnly(self) -> None: ...

    def SetPosition(self, pPos) -> None: ...
    def GetPosition(self) -> "RwV3d": ...

    def SetScale(self, pScale) -> None: ...
    def GetScale(self) -> "RwV3d": ...
    def SetRotate(self, fXAngle, fYAngle, fZAngle) -> None: ...
    def GetRotate(self) -> "RwV3d": ...
    def GetDirection(self) -> "RwV3d": ...

    def GetVisibleCullingDistance(self) -> "RwReal": ...

    def SetVisible(self, bVisible) -> None: ...  #/< 오브젝트의 표현 유무를 설정한다.
    def SetEffectVisible(self, bVisible) -> None: ...  #/< 이펙트의 표현 유무를 설정한다.

    def SetAlpha(self, byValue) -> None: ...  #/< 오브젝트의 Alpha를 설정한다.
    def SetColor(self, byRed, byGreen, byBlue) -> None: ...  #/< 오브젝트에 Color를 설정한다.
    def GetColor(self) -> "RwRGBA":  #/< 오브젝트의 Color를 얻는다.
        return &m_sColor

    def SetAddColor(self, byRed, byGreen, byBlue) -> None: ...
    def GetAddColor(self) -> "RwRGBA":
        return &m_sAddColor

    def GetFrame(self) -> "RwFrame": ...

    def SetMatrix(self, matWorld) -> None: ...
    def GetMatrix(self) -> "RwMatrix": ...
    def GetBoneMatrix(self, pBoneName) -> "RwMatrix": ...

    def GetBoneName(self, vecBoneName) -> None: ...

    def GetBoundingSphere(self) -> "RwSphere": ...
    def CalcBoundingSphere(self) -> None: ...

    def IsActiveUpdate(self) -> "RwBool":
        return m_bActiveUpdate
    def IsSchedulingLoadingComplete(self) -> "RwBool":  #/< 스케쥴 로딩이 완료
        return m_sScheduleInfo.bLoadComplete

    def GetClump(self) -> "RpClump": ...

    def SetUVAnim(self, szUVAnimFileName) -> "RwBool": ...  #/< UVAnim을 설정한다.
    def GetUVAnim(self) -> "CNtlPLUVAnim":  #/< UVAnim 객체를 반환한다.
        return m_pUVAnim

    def SetAnimation(self, szAnimFileName) -> "RwBool": ...  #/< 애니메이션을 적용한다.
    def SetTriggerAnimation(self, uiAnimKey, fStartTime=0.0, bLoop=True) -> "RwBool": ...  #/< Trigger Animation을 재생한다.
    def CallBackBaseAnim(self, pEventData) -> "int": ...  #/< Animation Event의 CallBack 함수
    def SetAnimUpdate(self, bPlay) -> None:  #/< 애니메이션 플레이/스톱을 적용한다.
        m_bAnimPlay = bPlay
    def GetPlayAnim(self) -> "RwBool":  #/< 애니메이션이 플레이가 되는지
        return m_bAnimPlay
    def SetPlayAnimTime(self, fStartAnimTime) -> "RwBool": ...  #/< Animation Play 시작 시간 (0.f - 1.f)
    def SetPlayAnimSpeed(self, fAnimSpeed) -> "RwBool": ...  #/< Animaiton Speed (1.f: Default )
    def GetBaseCurrentAnimTime(self) -> "RwReal": ...  #/< 현재 Base Layer Animation의 시간을 얻는 함수
    def GetAnimPlayTime(self, uiAnimKey) -> "RwReal": ...  #/< Key에 해당하는 Anim의 Play Time을 반환한다.
    def GetBaseDurationAnimTime(self) -> "RwReal": ...  #/< Animation의 Play Time을 반환한다.
    def SetBaseCurrentAnimTime(self, fCurrTime) -> None: ...  #/< 시간을 강제로 넣는 함수도 필요

    def GetEnableShadow(self) -> "RwBool": ...  #/< Shadow를 만들것인지

    # Doodads PSM
    def GetEnableGenShadowMap(self) -> "RwBool": ...  #/< ShadowMap을 생성을 해야 하는지
    def AreThereObjPSMap(self) -> "RwBool": ...
    def DeleteDoodadShadow(self) -> "VOID": ...
    def GetAtomicList(self) -> "ENTITY_ATOMIC_VEC": ...  #/< Atomic List Return을 한다.
    def SetAtomicPSMap(self) -> "VOID": ...

    def GetBoundingBox(self) -> "RwBBox":  #/< Bounding Box를 반환한다.
        return &m_bbox

    # Link Effect 관련
    def GetVecLinkEffect(self) -> "VecLinkEffect":  #/< LinkEffect Vector를 반환한다.
        return &(m_LinkEffectInstance.m_vecLinkEffect)
    def AttachLinkEffect(self, pEventLinkEffect) -> "CNtlInstanceEffect": ...  #/< Link Effect를 Attach 시킨다.
    def DetachLinkEffect(self, pLinkEffect) -> "RwBool": ...  #/< Link Effect를 Detach 시킨다.

    # World Editor를 위한 함수
    def GetTriggerAABBInfo(self) -> "RwBBox": ...  #/< 월드에디터의 트리거 정보에 사용하기 위한 AABB의 정보를 반환한다.
    def GetTriggerAABBInfo(self, vPos, vRotate, vScale) -> "RwBBox": ...

    # Fade System 관련
    def UpdateFadeSystem(self) -> "RwBool": ...  #/< 설정된 Culling Distance에 따라서 Object를 Fade 시킨다.
    def SetFadeEnable(self, bEnable) -> None: ...  #/< Fade Enable 유무를 설정한다

    def SetTransform(self) -> None: ...

    # Milepost 관련 프로퍼티
    def GetMilepostID(self) -> "RwUInt32":  #/< Milepost Text ID를 반환한다.
        return m_uiMilepostTextID
    def SetMilepostID(self, uiMilepostTextID) -> None:  #/< Milepost Text ID를 설정한다.
        m_uiMilepostTextID = uiMilepostTextID

    # Toon 관련
    def CheckToonData(self) -> None: ...  #/< Toon 적용이 가능한지 확인한다.
    def GetToonData(self) -> "SToonData":
        return m_pToonData

    def ResetUV(self) -> None: ...
    def CheckUVsSetUpForLightMapping(self) -> "RwBool": ...
    def GetObjectSerialID(self) -> "RwUInt32":
        return m_uiObjectSerialID
    def SetObjectSerialID(self, uiObjectSerialID) -> None:
        m_uiObjectSerialID = uiObjectSerialID
    def DeleteLightmapFile(self) -> None: ...
    def CheckLightmapFlags(self) -> None: ...

    # attach light
    def AttachLightObject(self) -> None: ...

    def GetDefaultAABB(self) -> "RwBBox": ...

    # object type
    def GetObjectType(self) -> "RwUInt32": ...
    def SetObjectType(self, uiObjectType) -> None: ...
    def GetObjectTypePtr(self) -> "CNtlPLObjectType":
        return m_pObjectType

    # protected:  (we are all consenting adults here)

    def SetThreadSafeProperty(self, pData) -> "RwBool": ...
    def CreateScheduling(self, pParam) -> "RwBool": ...
    def CreateThreadSafe(self) -> "RwBool": ...

    def CreateAnim(self) -> "RwBool": ...  #/< Anim 관련 정보및 객체를 생성한다.
    def CreateDefaultAABB(self) -> "RwBBox": ...  #/< Property에 AABB정보가 없을때 기본 AABB정보를 생성한다
    def UpdateFading(self, fElapsedTime) -> "RwBool": ...  #/< 페이딩한다.

    # Loop Effect 관련
    def AddLoopEffect(self, pLoopEffect) -> None:  #/< LoopEffect List에 LoopEffect를 추가한다.
        m_listLoopEffect.push_back(pLoopEffect)
    def ClearLoopEffect(self) -> None: ...  #/< LoopEffect List에 들어있는 EffectInstance들을 소멸시킨다.
    def IsExistLoopEffect(self, szEffectName, szBoneName) -> "RwBool": ...  #/< LoopEffect List안에 이름-Bone 쌍의 LoopEffect가 있는지 확인한다.

    # Loop Sound 관련
    def AddLoopSound(self, hSound) -> None:  #/< LoopSound List에 SoundHandle을 추가한다.
        m_listLoopSound.push_back(hSound)
    def ClearLoopSound(self) -> None: ...  #/< LoopSound List에 들어있는 LoopSound들을 소멸한다.
    def IsExistLoopSound(self, szSoundName) -> "RwBool": ...  #/< LoopSound List에 동일한 SoundHandle이 있는지 확인한다.
    def UpdateLoopSoundPos(self) -> None: ...  #/< LoopSound 위치를 업데이트 한다.

    # Animation Event 관련
    def OnEventAnimEnd(self, pEventAnimEnd) -> None: ...
    def OnEventVisualSound(self, pEventSound) -> None: ...
    def OnEventVisualEffect(self, pEventVisualEffect) -> None: ...
    def OnEventAlphaFade(self, pEventAlpha) -> None: ...
    def OnEventTMQ(self, pEventTMQ) -> None: ...
    def OnEventExplosion(self, pEventExplosion) -> None: ...

    def SetAtomicWeightAlpha(self, pAtomicName, fWeightValue) -> None: ...  #/< Atomic Weight Alpha Value를 세팅한다.

    def AddSceneUpdate(self) -> None: ...
    def RemoveSceneUpdate(self) -> None: ...

    # public:  (we are all consenting adults here)
    def SetLightMapMaterialFlags(self, uiFlags) -> None: ...
    def SetLightMapObjectFlags(self, uiFlags) -> None: ...
    def GetLightMapMaterialFlags(self) -> "RwUInt32": ...
    def GetLightMapObjectFlags(self) -> "RwUInt32": ...
    def FreeSchedulingLTProp(self) -> None: ...
    def AllocSchedulingLTProp(self) -> None: ...
    def IsRpWorldSectorList(self, pRpWorldSector) -> "RwBool": ...
    def UpdateRpSectorOBBCheck(self) -> None: ...

    # attach dogi gym. emblem texture. careful for Destroy()
    def SetAtomicEmblemMap(self, _pEmblemMap) -> "RwBool": ...
    def GetEmblemMarkEnabled(self) -> "RwBool": ...
    def DestroyEmblemMap(self) -> None: ...

    # dojo
    def GetDojo(self) -> "CNtlPLEntity":
        return m_pDojoEntity
    def SetDojo(self, pDojoEntity) -> None:
        m_pDojoEntity = pDojoEntity

    # public:  (we are all consenting adults here)
    def RenderCallBack(self, pAtomic) -> "RpAtomic": ...

    # public:  (we are all consenting adults here)
    #static void					SetFarPlane(RwReal fFarDist);

    # protected:  (we are all consenting adults here)
    #static RwPlane				g_planeFar;

    # #ifdef dNTL_WORLD_TOOL_MODE
    # public:  (we are all consenting adults here)
    def SaveSwapFile(self, x, y, z) -> None: ...
    def LoadSwapFile(self, x, y, z) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)
    self.m_pSchedulingLMProp: "sSCHEDULING_LM_PROP" = None
    self.m_sScheduleInfo: "SObjectSchedulingInfo" = None  #/< 스케쥴링 로딩 관련 정보
    self.m_uiObjectSerialID: "RwUInt32" = None

    self.m_pObjectType: "CNtlPLObjectType" = None

    self.m_bActiveUpdate: "RwBool" = None
    self.m_bLoadMap: "RwBool" = None

    self.m_pClumpResource: "CNtlPLResource" = None
    self.m_vecAtomicList: "ENTITY_ATOMIC_VEC" = None  #/< 현재 Clump를 구성하고 있는 Atomic들의 리스트
    self.m_mapFrame: "FRAME_MAP" = None  #/< Bone Info

    self.m_vModelAngle: "RwV3d" = None
    self.m_vModelScale: "RwV3d" = None
    self.m_vWorldPosition: "RwV3d" = None

    self.m_pProperty: "CNtlPLObjectProperty" = None  #/< 오브젝트 프로퍼티 객체

    self.m_pUVAnim: "CNtlPLUVAnim" = None  #/< UVAnim 파일 객체
    self.m_pBaseHierarchy: "RpHAnimHierarchy" = None  #/< Base Hierarchy
    self.m_pAnimResource: "CNtlPLResource" = None  #/< Anim Resource
    self.m_bAnimPlay: "RwBool" = None  #/< Anim Play 유무
    self.m_bHaveAnim: "RwBool" = None  #/< Anim 존재 유무.

    self.m_fAnimSpeed: "RwReal" = None  #/< Anim Speed

    self.m_sColor: "RwRGBA" = None  #/< Color
    self.m_sAddColor: "RwRGBA" = None  #/< AddColor

    self.m_BSphere: "RwSphere" = None  #/< Position이 연산되지 않은 BoundSphere
    self.m_BSphereCur: "RwSphere" = None  #/< Position이 연산된 BoundingSphere : GetBoundingSphere를 호출하게 되면 업데이트 된다.

    self.m_LinkEffectInstance: "CNtlPLLinkEffect" = None  #/< LinkEffect Instance들을 관리하는 객체

    self.m_bbox: "RwBBox" = None  #/< Object의 Bounding Box

    # Fade System 관련
    self.m_eFadeState: "EObjectFadeState" = None  #/< 현재 Object의 Fade State
    self.m_fPrevCameraDistance: "RwReal" = None  #/< 이전의 카메라와의 거리
    self.m_fFadeTime: "RwReal" = None  #/< Fade Time
    self.m_pFadeBlend: "CNtlPLEntityAlphaWeightBlend" = None  #/< Fade Blend 설정용 알파 블렌딩 객체

    # Trigger Object의 Animation 관련
    self.m_pAnimLayer: "CNtlAnimLayer" = None  #/< 애니메이션 레이어
    self.m_pInstanceAnimTable: "CNtlInstanceAnimTable" = None  #/< Animation Resource Instance Table
    self.m_uiCurAnimKey: "RwUInt32" = None  #/< 현재 적용되고 있는 AnimKey

    self.m_listLoopSound: "ListSoundHandle" = None  #/< LoopSound들의 HANDLE List
    self.m_listLoopEffect: "ListLoopEffect" = None  #/< LoopEffect의 list

    # 지형 오브젝트 그림자 관련
    vector<CNtlWorldShadow*> m_vecNtlWorldShadow

    self.m_uiMilepostTextID: "RwUInt32" = None  #/< 이정표로 사용될때 연결될 텍스트 테이블의 ID

    # 툰관련
    self.m_pToonData: "SToonData" = None  #/< Toon Ink, Toon Paint, Toon Resource

    # 인도어
    self.m_OBB: "CNtlOBB" = None  #/< 인도어에서 사용되며, RpWorldSector를 검색하기 위해 사용.
    vector<RpWorldSector*> m_vecRpWorldSector  #/< 인도어에서 사용되며, 포함되어 있는 RpWorldSectorlist

    # Dojo
    self.m_pDojoEntity: "CNtlPLEntity" = None

    # attach light
    @dataclass  # was a struct
    class SLightObjectAttachData:
        self.vPos: "RwV3d" = None
        self.chBoneName = [None] * MAX_ATTR_BONE_NAME  # was RwChar[MAX_ATTR_BONE_NAME]
        self.pPLLightObjectCreateParam: "SPLLightObjectCreateParam" = None
    list m_vecAttachLightParam

    # public:  (we are all consenting adults here)
    def LoadFromFile(self, pFile, eActiveWorldType) -> "RwBool": ...
    def SaveIntoFile(self, pFile, eActiveWorldType) -> "RwBool": ...
    def SkipToFile(self, pFile, eActiveWorldType, uiObjectType) -> "RwInt32": ...

    def SaveIntoFileFromFileMem(self, pFile, pFileMem, eActiveWorldType, uiObjectType) -> "BYTE": ...
    def SaveIntoFileFromFileMemVisibilityDistance(self, pFile, pFileMem, eActiveWorldType, uiObjectType, fVD, fMinVD, fMaxVD) -> "BYTE": ...
    def SkipToFileMem(self, pFileMem, eActiveWorldType, uiObjectType) -> "BYTE": ...
    def SkipToFileMemGetEnabledTrigger(self, pFileMem, eActiveWorldType, uiObjectType, pResult) -> "BYTE": ...
    def SkipToFileMemGetEnabledPEC(self, pFileMem, eActiveWorldType, uiObjectType, pResult) -> "BYTE": ...

    # Projection Shadow
    def SavePSMap(self, pFile) -> "RwBool": ...
    def LoadPSMap(self, pFile) -> "RwBool": ...
    def SkipPSMap(self, pFile) -> "RwInt32": ...

    def SavePSMapFromFileMem(self, pFile, pFileMem) -> "BYTE": ...
    def SkipPSMapToFileMem(self, pFileMem) -> "BYTE": ...

    # lightmap 관련
    def SaveLightmap(self, pFile) -> "RwBool": ...
    def LoadLightmap(self, pFile) -> "RwBool": ...
    def SkipLightmap(self, pFile) -> "RwInt32": ...

    def SaveLightmapFromFileMem(self, pFile, pFileMem) -> "BYTE": ...
    def SkipLightmapToFileMem(self, pFileMem) -> "BYTE": ...

    def LoadSchedulingLightmapProp(self, pFile) -> "RwBool": ...

    # Attach LightObject
    def LoadLightObjectAttachData(self, pFile) -> "RwBool": ...
    def SaveLightObjectAttachData(self, pFile) -> "RwBool": ...
    def SkipLightObjectAttachData(self, pFile) -> "RwInt32": ...

    def SaveLightObjectAttachDataFromFileMem(self, pFile, pFileMem) -> "BYTE": ...
    def SkipLightObjectAttachDataToFileMem(self, pFileMem) -> "BYTE": ...

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

class CNtlPLObject(CNtlPLAttach, COccluderProxy):
    # public:  (we are all consenting adults here)
    #/ Fade System에 사용될 Flag값
    class EObjectFadeState(IntEnum):
        FADE_VISIBLE = auto()
        FADE_IN_OBJECT = auto()
        FADE_IN_EFFECT = auto()
        FADE_OUT_OBJECT = auto()
        FADE_OUT_EFFECT = auto()
        FADE_NOT_VISIBLE = auto()

    # public:  (we are all consenting adults here)
    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> "RwBool": ...

    def Render(self) -> "RwBool": ...
    def RenderToTexture(self) -> "RwBool": ...

    # Occluder Proxy 생성 관련.
    def CreateOccluderProxy(self) -> "RwBool": ...

    # #ifdef dNTL_WORLD_CULLING_NEW
    def CullingTest(self, pRwCamera, uiRenderFrame) -> "RwBool": ...
    # #else
    def CullingTest(self, pRwCamera) -> "RwBool": ...
    # #endif
    def IsCullingTestAllAtomic(self) -> "RwBool": ...  #/< 현재 설정된 애니메이션이 Culling Atomic 체크인지 반환한다.

    def SetProperty(self, pData) -> "RwBool": ...
    def GetProperty(self) -> "CNtlPLObjectProperty":
        return m_pProperty

    def AddWorld(self) -> None: ...
    def RemoveWorld(self) -> None: ...

    def CallPreSchedulingResource(self) -> None: ...
    def CallSchedulingResource(self, pResource) -> None: ...
    def CallSchedulingResourceOnly(self) -> None: ...

    def SetPosition(self, pPos) -> None: ...
    def GetPosition(self) -> "RwV3d": ...

    def SetScale(self, pScale) -> None: ...
    def GetScale(self) -> "RwV3d": ...
    def SetRotate(self, fXAngle, fYAngle, fZAngle) -> None: ...
    def GetRotate(self) -> "RwV3d": ...
    def GetDirection(self) -> "RwV3d": ...

    def GetVisibleCullingDistance(self) -> "RwReal": ...

    def SetVisible(self, bVisible) -> None: ...  #/< 오브젝트의 표현 유무를 설정한다.
    def SetEffectVisible(self, bVisible) -> None: ...  #/< 이펙트의 표현 유무를 설정한다.

    def SetAlpha(self, byValue) -> None: ...  #/< 오브젝트의 Alpha를 설정한다.
    def SetColor(self, byRed, byGreen, byBlue) -> None: ...  #/< 오브젝트에 Color를 설정한다.
    def GetColor(self) -> "RwRGBA":  #/< 오브젝트의 Color를 얻는다.
        return &m_sColor

    def SetAddColor(self, byRed, byGreen, byBlue) -> None: ...
    def GetAddColor(self) -> "RwRGBA":
        return &m_sAddColor

    def GetFrame(self) -> "RwFrame": ...

    def SetMatrix(self, matWorld) -> None: ...
    def GetMatrix(self) -> "RwMatrix": ...
    def GetBoneMatrix(self, pBoneName) -> "RwMatrix": ...

    def GetBoneName(self, vecBoneName) -> None: ...

    def GetBoundingSphere(self) -> "RwSphere": ...
    def CalcBoundingSphere(self) -> None: ...

    def IsActiveUpdate(self) -> "RwBool":
        return m_bActiveUpdate
    def IsSchedulingLoadingComplete(self) -> "RwBool":  #/< 스케쥴 로딩이 완료
        return m_sScheduleInfo.bLoadComplete

    def GetClump(self) -> "RpClump": ...

    def SetUVAnim(self, szUVAnimFileName) -> "RwBool": ...  #/< UVAnim을 설정한다.
    def GetUVAnim(self) -> "CNtlPLUVAnim":  #/< UVAnim 객체를 반환한다.
        return m_pUVAnim

    def SetAnimation(self, szAnimFileName) -> "RwBool": ...  #/< 애니메이션을 적용한다.
    def SetTriggerAnimation(self, uiAnimKey, fStartTime=0.0, bLoop=True) -> "RwBool": ...  #/< Trigger Animation을 재생한다.
    def CallBackBaseAnim(self, pEventData) -> "int": ...  #/< Animation Event의 CallBack 함수
    def SetAnimUpdate(self, bPlay) -> None:  #/< 애니메이션 플레이/스톱을 적용한다.
        m_bAnimPlay = bPlay
    def GetPlayAnim(self) -> "RwBool":  #/< 애니메이션이 플레이가 되는지
        return m_bAnimPlay
    def SetPlayAnimTime(self, fStartAnimTime) -> "RwBool": ...  #/< Animation Play 시작 시간 (0.f - 1.f)
    def SetPlayAnimSpeed(self, fAnimSpeed) -> "RwBool": ...  #/< Animaiton Speed (1.f: Default )
    def GetBaseCurrentAnimTime(self) -> "RwReal": ...  #/< 현재 Base Layer Animation의 시간을 얻는 함수
    def GetAnimPlayTime(self, uiAnimKey) -> "RwReal": ...  #/< Key에 해당하는 Anim의 Play Time을 반환한다.
    def GetBaseDurationAnimTime(self) -> "RwReal": ...  #/< Animation의 Play Time을 반환한다.
    def SetBaseCurrentAnimTime(self, fCurrTime) -> None: ...  #/< 시간을 강제로 넣는 함수도 필요

    def GetEnableShadow(self) -> "RwBool": ...  #/< Shadow를 만들것인지

    # Doodads PSM
    def GetEnableGenShadowMap(self) -> "RwBool": ...  #/< ShadowMap을 생성을 해야 하는지
    def AreThereObjPSMap(self) -> "RwBool": ...
    def DeleteDoodadShadow(self) -> "VOID": ...
    def GetAtomicList(self) -> "ENTITY_ATOMIC_VEC": ...  #/< Atomic List Return을 한다.
    def SavePSMap(self, _pFile) -> "VOID": ...
    def LoadPSMap(self, _pFile) -> "VOID": ...
    def SetAtomicPSMap(self) -> "VOID": ...

    def GetBoundingBox(self) -> "RwBBox":  #/< Bounding Box를 반환한다.
        return &m_bbox

    # Link Effect 관련
    def GetVecLinkEffect(self) -> "VecLinkEffect":  #/< LinkEffect Vector를 반환한다.
        return &(m_LinkEffectInstance.m_vecLinkEffect)
    def AttachLinkEffect(self, pEventLinkEffect) -> "CNtlInstanceEffect": ...  #/< Link Effect를 Attach 시킨다.
    def DetachLinkEffect(self, pLinkEffect) -> "RwBool": ...  #/< Link Effect를 Detach 시킨다.

    # World Editor를 위한 함수
    def GetTriggerAABBInfo(self) -> "RwBBox": ...  #/< 월드에디터의 트리거 정보에 사용하기 위한 AABB의 정보를 반환한다.
    def GetTriggerAABBInfo(self, vPos, vRotate, vScale) -> "RwBBox": ...

    # Fade System 관련
    def UpdateFadeSystem(self) -> "RwBool": ...  #/< 설정된 Culling Distance에 따라서 Object를 Fade 시킨다.
    def SetFadeEnable(self, bEnable) -> None: ...  #/< Fade Enable 유무를 설정한다

    def SetTransform(self) -> None: ...

    # Milepost 관련 프로퍼티
    def GetMilepostID(self) -> "RwUInt32":  #/< Milepost Text ID를 반환한다.
        return m_uiMilepostTextID
    def SetMilepostID(self, uiMilepostTextID) -> None:  #/< Milepost Text ID를 설정한다.
        m_uiMilepostTextID = uiMilepostTextID

    # Toon 관련
    def CheckToonData(self) -> None: ...  #/< Toon 적용이 가능한지 확인한다.
    def GetToonData(self) -> "SToonData":
        return m_pToonData

    # lightmap 관련
    def SaveLightmap(self, pFile) -> "RwBool": ...
    def LoadLightmap(self, pFile) -> "RwBool": ...
    def SkipLightmap(self, pFile) -> "RwInt32": ...

    def SaveLightmapFromFileMem(self, pFile, pFileMem) -> "BYTE": ...
    def SkipLightmapToFileMem(self, pFileMem) -> "BYTE": ...

    def LoadSchedulingLightmapProp(self, pFile) -> "RwBool": ...

    def ResetUV(self) -> None: ...
    def CheckUVsSetUpForLightMapping(self) -> "RwBool": ...
    def GetObjectSerialID(self) -> "RwUInt32":
        return m_uiObjectSerialID
    def SetObjectSerialID(self, uiObjectSerialID) -> None:
        m_uiObjectSerialID = uiObjectSerialID
    def DeleteLightmapFile(self) -> None: ...
    def CheckLightmapFlags(self) -> None: ...

    # attach light
    def AttachLightObject(self) -> None: ...
    def LoadLightObjectAttachData(self, pFile) -> "RwBool": ...
    def SaveLightObjectAttachData(self, pFile) -> "RwBool": ...
    def SkipLightObjectAttachData(self, pFile) -> "RwInt32": ...

    def SaveLightObjectAttachDataFromFileMem(self, pFile, pFileMem) -> "BYTE": ...
    def SkipLightObjectAttachDataToFileMem(self, pFileMem) -> "BYTE": ...

    def GetDefaultAABB(self) -> "RwBBox": ...

    # object type
    def GetObjectType(self) -> "RwUInt32": ...
    def SetObjectType(self, uiObjectType) -> None: ...
    def GetObjectTypePtr(self) -> "CNtlPLObjectType":
        return m_pObjectType

    # protected:  (we are all consenting adults here)

    def SetThreadSafeProperty(self, pData) -> "RwBool": ...
    def CreateScheduling(self, pParam) -> "RwBool": ...
    def CreateThreadSafe(self) -> "RwBool": ...

    def CreateAnim(self) -> "RwBool": ...  #/< Anim 관련 정보및 객체를 생성한다.
    def CreateDefaultAABB(self) -> "RwBBox": ...  #/< Property에 AABB정보가 없을때 기본 AABB정보를 생성한다
    def UpdateFading(self, fElapsedTime) -> "RwBool": ...  #/< 페이딩한다.

    # Loop Effect 관련
    def AddLoopEffect(self, pLoopEffect) -> None:  #/< LoopEffect List에 LoopEffect를 추가한다.
        m_listLoopEffect.push_back(pLoopEffect)
    def ClearLoopEffect(self) -> None: ...  #/< LoopEffect List에 들어있는 EffectInstance들을 소멸시킨다.
    def IsExistLoopEffect(self, szEffectName, szBoneName) -> "RwBool": ...  #/< LoopEffect List안에 이름-Bone 쌍의 LoopEffect가 있는지 확인한다.

    # Loop Sound 관련
    def AddLoopSound(self, hSound) -> None:  #/< LoopSound List에 SoundHandle을 추가한다.
        m_listLoopSound.push_back(hSound)
    def ClearLoopSound(self) -> None: ...  #/< LoopSound List에 들어있는 LoopSound들을 소멸한다.
    def IsExistLoopSound(self, szSoundName) -> "RwBool": ...  #/< LoopSound List에 동일한 SoundHandle이 있는지 확인한다.
    def UpdateLoopSoundPos(self) -> None: ...  #/< LoopSound 위치를 업데이트 한다.

    # Animation Event 관련
    def OnEventAnimEnd(self, pEventAnimEnd) -> None: ...
    def OnEventVisualSound(self, pEventSound) -> None: ...
    def OnEventVisualEffect(self, pEventVisualEffect) -> None: ...
    def OnEventAlphaFade(self, pEventAlpha) -> None: ...
    def OnEventTMQ(self, pEventTMQ) -> None: ...
    def OnEventExplosion(self, pEventExplosion) -> None: ...

    def SetAtomicWeightAlpha(self, pAtomicName, fWeightValue) -> None: ...  #/< Atomic Weight Alpha Value를 세팅한다.

    def AddSceneUpdate(self) -> None: ...
    def RemoveSceneUpdate(self) -> None: ...

    # public:  (we are all consenting adults here)
    def SetLightMapMaterialFlags(self, uiFlags) -> None: ...
    def SetLightMapObjectFlags(self, uiFlags) -> None: ...
    def GetLightMapMaterialFlags(self) -> "RwUInt32": ...
    def GetLightMapObjectFlags(self) -> "RwUInt32": ...
    def FreeSchedulingLTProp(self) -> None: ...
    def AllocSchedulingLTProp(self) -> None: ...
    def IsRpWorldSectorList(self, pRpWorldSector) -> "RwBool": ...
    def UpdateRpSectorOBBCheck(self) -> None: ...

    # attach dogi gym. emblem texture. careful for Destroy()
    def SetAtomicEmblemMap(self, _pEmblemMap) -> "RwBool": ...
    def GetEmblemMarkEnabled(self) -> "RwBool": ...
    def DestroyEmblemMap(self) -> None: ...

    # dojo
    def GetDojo(self) -> "CNtlPLEntity":
        return m_pDojoEntity
    def SetDojo(self, pDojoEntity) -> None:
        m_pDojoEntity = pDojoEntity

    # public:  (we are all consenting adults here)
    def RenderCallBack(self, pAtomic) -> "RpAtomic": ...

    # public:  (we are all consenting adults here)
    #static void					SetFarPlane(RwReal fFarDist);

    # protected:  (we are all consenting adults here)
    #static RwPlane				g_planeFar;

    # #ifdef dNTL_WORLD_TOOL_MODE
    # public:  (we are all consenting adults here)
    def SaveSwapFile(self, x, y, z) -> None: ...
    def LoadSwapFile(self, x, y, z) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)
    self.m_pSchedulingLMProp: "sSCHEDULING_LM_PROP" = None
    self.m_sScheduleInfo: "SObjectSchedulingInfo" = None  #/< 스케쥴링 로딩 관련 정보
    self.m_uiObjectSerialID: "RwUInt32" = None

    self.m_pObjectType: "CNtlPLObjectType" = None

    self.m_bActiveUpdate: "RwBool" = None
    self.m_bLoadMap: "RwBool" = None

    self.m_pClumpResource: "CNtlPLResource" = None
    self.m_vecAtomicList: "ENTITY_ATOMIC_VEC" = None  #/< 현재 Clump를 구성하고 있는 Atomic들의 리스트
    self.m_mapFrame: "FRAME_MAP" = None  #/< Bone Info

    self.m_vModelAngle: "RwV3d" = None
    self.m_vModelScale: "RwV3d" = None
    self.m_vWorldPosition: "RwV3d" = None

    self.m_pProperty: "CNtlPLObjectProperty" = None  #/< 오브젝트 프로퍼티 객체

    self.m_pUVAnim: "CNtlPLUVAnim" = None  #/< UVAnim 파일 객체
    self.m_pBaseHierarchy: "RpHAnimHierarchy" = None  #/< Base Hierarchy
    self.m_pAnimResource: "CNtlPLResource" = None  #/< Anim Resource
    self.m_bAnimPlay: "RwBool" = None  #/< Anim Play 유무
    self.m_bHaveAnim: "RwBool" = None  #/< Anim 존재 유무.

    self.m_fAnimSpeed: "RwReal" = None  #/< Anim Speed

    self.m_sColor: "RwRGBA" = None  #/< Color
    self.m_sAddColor: "RwRGBA" = None  #/< AddColor

    self.m_BSphere: "RwSphere" = None  #/< Position이 연산되지 않은 BoundSphere
    self.m_BSphereCur: "RwSphere" = None  #/< Position이 연산된 BoundingSphere : GetBoundingSphere를 호출하게 되면 업데이트 된다.

    self.m_LinkEffectInstance: "CNtlPLLinkEffect" = None  #/< LinkEffect Instance들을 관리하는 객체

    self.m_bbox: "RwBBox" = None  #/< Object의 Bounding Box

    # Fade System 관련
    self.m_eFadeState: "EObjectFadeState" = None  #/< 현재 Object의 Fade State
    self.m_fPrevCameraDistance: "RwReal" = None  #/< 이전의 카메라와의 거리
    self.m_fFadeTime: "RwReal" = None  #/< Fade Time
    self.m_pFadeBlend: "CNtlPLEntityAlphaWeightBlend" = None  #/< Fade Blend 설정용 알파 블렌딩 객체

    # Trigger Object의 Animation 관련
    self.m_pAnimLayer: "CNtlAnimLayer" = None  #/< 애니메이션 레이어
    self.m_pInstanceAnimTable: "CNtlInstanceAnimTable" = None  #/< Animation Resource Instance Table
    self.m_uiCurAnimKey: "RwUInt32" = None  #/< 현재 적용되고 있는 AnimKey

    self.m_listLoopSound: "ListSoundHandle" = None  #/< LoopSound들의 HANDLE List
    self.m_listLoopEffect: "ListLoopEffect" = None  #/< LoopEffect의 list

    # 지형 오브젝트 그림자 관련
    vector<CNtlWorldShadow*> m_vecNtlWorldShadow

    self.m_uiMilepostTextID: "RwUInt32" = None  #/< 이정표로 사용될때 연결될 텍스트 테이블의 ID

    # 툰관련
    self.m_pToonData: "SToonData" = None  #/< Toon Ink, Toon Paint, Toon Resource

    # 인도어
    self.m_OBB: "CNtlOBB" = None  #/< 인도어에서 사용되며, RpWorldSector를 검색하기 위해 사용.
    vector<RpWorldSector*> m_vecRpWorldSector  #/< 인도어에서 사용되며, 포함되어 있는 RpWorldSectorlist

    # Dojo
    self.m_pDojoEntity: "CNtlPLEntity" = None

    # attach light
    @dataclass  # was a struct
    class SLightObjectAttachData:
        self.vPos: "RwV3d" = None
        self.chBoneName = [None] * MAX_ATTR_BONE_NAME  # was RwChar[MAX_ATTR_BONE_NAME]
        self.pPLLightObjectCreateParam: "SPLLightObjectCreateParam" = None
    list m_vecAttachLightParam

    # public:  (we are all consenting adults here)
    def LoadFromFile(self, pFile, eActiveWorldType) -> "RwBool": ...
    def SaveIntoFile(self, pFile, eActiveWorldType) -> "RwBool": ...
    def SkipToFile(self, pFile, eActiveWorldType, uiObjectType) -> "RwInt32": ...

    def SaveIntoFileFromFileMem(self, pFile, pFileMem, eActiveWorldType, uiObjectType) -> "BYTE": ...
    def SaveIntoFileFromFileMemVisibilityDistance(self, pFile, pFileMem, eActiveWorldType, uiObjectType, fVD, fMinVD, fMaxVD) -> "BYTE": ...
    def SkipToFileMem(self, pFileMem, eActiveWorldType, uiObjectType) -> "BYTE": ...
    def SkipToFileMemGetEnabledTrigger(self, pFileMem, eActiveWorldType, uiObjectType, pResult) -> "BYTE": ...
    def SkipToFileMemGetEnabledPEC(self, pFileMem, eActiveWorldType, uiObjectType, pResult) -> "BYTE": ...

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif

# #endif
