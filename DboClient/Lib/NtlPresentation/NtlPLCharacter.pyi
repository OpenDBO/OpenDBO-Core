# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLCharacter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLCharacter.h` (403 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NTLPLCharacter.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2005. 8. 20.
# Abstract		: NTL PLCharacter
#
# Desc         :
#
# #ifndef __NTL_PL_CHARACTER_H__  (preprocessor? i barely know her)
__NTL_PL_CHARACTER_H__ = True

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLAttach import *  # noqa: F403 (it is fine)
from NtlPLResource import *  # noqa: F403 (it is fine)
from NtlPLCharacterProperty import *  # noqa: F403 (it is fine)
from NtlPLItem import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlPLEntityRenderHelpers import *  # noqa: F403 (it is fine)
from NtlDefaultItemData import *  # noqa: F403 (it is fine)
from NtlPLLinkEffect import *  # noqa: F403 (it is fine)
from NtlAnimLayer import *  # noqa: F403 (it is fine)
from NtlInstanceAnimData import *  # noqa: F403 (it is fine)
from NtlPLEquipItem import *  # noqa: F403 (it is fine)
from OccluderProxy import *  # noqa: F403 (it is fine)


dCOSTUME_BITSET_INVALID = (0xffffffff)


@dataclass  # was a struct
class SPLCharacterCreateParam(SPLEntityCreateParam):
    self.uiSerialId: "RwUInt32" = None

    self.bPcFlag: "RwBool" = None
    self.uiClass: "RwUInt32" = None
    self.uiRace: "RwUInt32" = None
    self.uiGender: "RwUInt32" = None
    self.uiHeadType: "RwUInt32" = None
    self.uiFaceType: "RwUInt32" = None
    self.uiHeadColorType: "RwUInt32" = None
    self.uiSkinColorType: "RwUInt32" = None
    self.bNotShadingFlag: "RwBool" = None
    self.bIsAdult: "RwBool" = None
    def __init__(self, FALSE):
        pass

class ECharacterAnimLayer(IntEnum):
    CHARACTER_ANIM_LAYER_BASE = 0
    CHARACTER_ANIM_LAYER_UPPER = auto()
    CHARACTER_ANIM_LAYER_END = auto()

#
# Play이 되고 있는 Animation의 정보
@dataclass  # was a struct
class SAnimPlayInfo:
    self.m_uiAnimKey: "RwUInt32" = None
    list vecAnimHit

    def __init__(self, m_uiAnimKey):
        pass


#
# \ingroup NtlPresentation
# \brief Character 관련 클래스
# \date 2006-08-21
# \author Hodong

class CNtlPLCharacter(CNtlPLAttach, COccluderProxy):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    #	RwSphere				m_BSphere;								///< Position이 연산되지 않은 BoundSphere
    self.m_BSphereCur: "RwSphere" = None  #/< Position이 연산된 BoundingSphere : GetBoundingSphere를 호출하게 되면 업데이트 된다.
    self.m_pProperty: "CNtlPLCharacterProperty" = None  #/< Character Property
    self.m_pResourceClump: "CNtlPLResource" = None  #/< Target Clump Resource Reference
    self.m_vecAtomicList: "ENTITY_ATOMIC_VEC" = None  #/< 현재 Clump를 구성하고 있는 Atomic들의 리스트

    self.m_sScheduleResInfo: "SCharScheduleResInfo" = None
    self.m_bRunTimeAlpha: "RwBool" = None

    self.m_pBaseHierarchy: "RpHAnimHierarchy" = None  #/< Base Hierarchy

    self.m_AnimLayer = [None] * CHARACTER_ANIM_LAYER_END  # was CNtlAnimLayer[CHARACTER_ANIM_LAYER_END]  #/< AnimationLayer(상, 하체)
    self.m_InstanceAnimTable: "CNtlInstanceAnimTable" = None  #/< Animation Resource InstanceData

    self.m_sBaseAnimPlayInfo: "SAnimPlayInfo" = None  #/< 현재 Play중인 Animation의 정보들
    self.m_mapFrame: "FRAME_MAP" = None  #/< Bone Info
    self.m_ToonData: "SToonData" = None  #/< Toon Ink, Toon Paint, Toon Resource

    self.m_pTypeBoneData: "STypeBoneData" = None  #/< Bone Data Reference
    self.m_nBoneCount: "RwInt32" = None  #/< Bone의 갯수
    self.m_vBoneStretchTargetPos: "RwV3d" = None  #/< Bone Stretch Target 위치
    self.m_szBoneStretchAxisBone = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]  #/< Bone Stretch 이벤트에서 회전축이 되는 본


    self.m_vCurPos: "RwV3d" = None  #/< Character의 현재 위치
    self.m_vScale: "RwV3d" = None  #/< Character의 Scale를 변경하고자 할때(Instance)
    self.m_vAngle: "RwV3d" = None  #/< Angle

    self.m_bAnimUpdate: "RwBool" = None  #/< Animation를 Update를 하는지
    self.m_bAnimLOD: "RwBool" = None  #/< tw: far or off screen, the animation is updated less often
    self.m_fAnimSpeed: "RwReal" = None  #/< Anim Speed
    self.m_fFastMaxExtent: "RwReal" = None  #/< fast max extent

    self.m_pEquipItem: "CNtlPLEquipItem" = None  #/< Equip Item

    self.m_sHeadColor: "RwRGBA" = None  #/< Head Color
    self.m_sSkinColor: "RwRGBA" = None  #/< Skin Color

    self.m_sColor: "RwRGBA" = None  #/< Base Color
    self.m_sAddColor: "RwRGBA" = None  #/< Add Color

    self.m_sInkColor: "RwRGBA" = None  #/< Ink Color;

    self.m_LinkEffectInstance: "CNtlPLLinkEffect" = None  #/< LinkEffect Instance들을 관리하는 객체
    self.m_listLoopEffect: "ListLoopEffect" = None  #/< LoopEffect의 list
    self.m_listLoopSound: "ListSoundHandle" = None  #/< LoopSound들의 HANDLE List

    self.m_ToonEdgeVisibility: "RwBool" = None

    # NPC나 MOB의 경우 m_pResourceClump를 쓰는데 이경우 PLItem에만 해당하는 SimpleMaterial를 쓸수가 없다.
    self.m_SimpleMaterial: "RwBool" = None

    # Character가 멀리 있을때 performance 증진을 위해 animation update을 skip한다.
    self.m_SkipAnimUpdateTime: "RwReal" = None
    self.m_SkipAnimUpdateElapsedTime: "RwReal" = None

    self.m_SkipAnimUpdate: "RwBool" = None

    # Off screen characters keep their animation clock and events running every frame, but the bone
    # matrices (and bone frames) wait until the character passes culling or a bone is read.
    self.m_bBoneMatricesStale: "RwBool" = None
    self.m_fBoneMatricesStaleTime: "RwReal" = None
    self.m_bDeferHiddenBones: "RwBool" = None

    def UpdateBoneMatrices(self) -> None: ...
    def CanDeferBoneMatrices(self, bVisible, bException, fElapsed) -> "RwBool": ...
    def HasAttachedEffect(self) -> "RwBool": ...
    self.m_SkipSimpleMaterial: "RwBool" = None
    self.m_SkipAdge: "RwBool" = None

    # For NPC, MOB, VEHICLE spherical enviroment mapping texture
    self.m_pSEMTex: "RwTexture" = None

    self.m_PetrifySkillActivated: "RwBool" = None

    # protected:  (we are all consenting adults here)
    def CreateToonData(self, szTexName, szTexPath) -> None: ...
    def CreateAnim(self, uiAnimKey, fStartTime=0., bLoop=True) -> "RwBool": ...

    def SetThreadSafeProperty(self, pData) -> "RwBool": ...
    def CreateScheduling(self, pParam) -> "RwBool": ...
    def CreateThreadSafe(self) -> "RwBool": ...

    def SetApplyRunTimeAlpha(self, bFlag) -> None: ...

    def GetBoundingSphere(self) -> "RwSphere": ...
    # 	virtual void		CalcBoundingSphere();

    def UpdatePreBoneScale(self) -> None: ...
    def UpdatePostBoneScale(self) -> None: ...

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

    # Animation Event 관련
    def OnEventAnimEnd(self, pEventAnimEnd) -> None: ...  #/< Anim End Event를 처리한다.
    def OnEventHit(self, pEventHit) -> None: ...
    def OnEventWeightTime(self, pEventTime) -> None: ...
    def OnEventVisualSound(self, pEventSound) -> None: ...
    def OnEventTraceEffect(self, pEventTrace) -> None: ...  #/< Trace Effect를 생성한다.
    def OnEventVisualEffect(self, pEventVisualEffect) -> None: ...  #/< Visual Effect Event를 처리하고, Visual Effect를 생성한다.
    def OnEventSubWeapon(self, pEventSubWeapon) -> None: ...  #/< SubWeapon Event를 처리한다.
    def OnEventPostEffect(self, pEventPostEffect) -> None: ...  #/< Post Effect Event를 처리한다.
    def OnEventSummonPet(self, pEventSummonPet) -> None: ...  #/< Summon Pet Event를 처리한다.
    def OnEventAlphaFade(self, pEventAlpha) -> None: ...  #/< Alpha Fade Event를 처리한다.
    def OnEventFootStep(self, pEventFootStep) -> None: ...
    def OnEventDirect(self, pEventDirect) -> None: ...  #/< 연출용 이벤트
    def OnEventColorChange(self, pEventColorChange) -> None: ...  #/< 색상 변경 이벤트 처리
    def OnEventStretch(self, pEventStretch) -> None: ...  #/< 본 늘리기 이벤트
    def OnEventTrigger(self, pEventTrigger) -> None: ...  #/< 트리거 이벤트
    def OnEventSkillCancel(self, pEventSkillCancel) -> None: ...  #/< 스킬 캔슬 이벤트

    # public:  (we are all consenting adults here)
    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    def Create(self, pParam=None) -> "RwBool": ...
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
    def Destroy(self) -> None: ...

    def CallSchedulingResource(self, pResource) -> None: ...
    def GetCharScheduleResInfo(self) -> "SCharScheduleResInfo":
        return &m_sScheduleResInfo
    def IsSchedulingLoadingComplete(self) -> "RwBool":
        return m_sScheduleResInfo.bLoadComplete

    def AddWorld(self) -> None: ...
    def RemoveWorld(self) -> None: ...
    def IsExistWorld(self) -> "RwBool": ...

    def SetVisible(self, bVisible) -> None: ...
    def SetPicking(self, bPicking) -> None: ...

    def SetCullFlags(self, uiFlag, bCulled) -> None: ...
    def SetCullFlags(self, uiFlag) -> None: ...

    def GetFrame(self) -> "RwFrame": ...
    def GetMatrix(self) -> "RwMatrix": ...
    def SetMatrix(self, matWorld) -> None: ...
    def GetClump(self) -> "RpClump": ...
    def GetAtomic(self, strName) -> "RpAtomic": ...
    def GetBaseHierarchy(self) -> "RpHAnimHierarchy": ...
    def UpdateMaterialSkinInfo(self) -> None: ...  #/< Atomic의 Material 정보를 갱신한다. (순수마인시 사용)

    # 본 관련
    def GetBoneMatrix(self, pBoneName) -> "RwMatrix": ...
    def GetBoneByName(self, pBoneName) -> "RwFrame": ...
    def GetBoneIndex(self, pBoneName) -> "RwUInt32": ...
    def GetBoneData(self) -> "STypeBoneData":
        return m_pTypeBoneData
    def GetBoneName(self, nBoneIndex) -> "RwChar": ...  #/< Bone의 이름을 반환한다.
    def SetSBoneStretchTargetPos(self, vTargetPos, szAxisBone) -> None: ...  #/< Bone Stretch이벤트의 타겟을 설정한다

    def SetPosition(self, pPos) -> None: ...
    def GetPosition(self) -> "RwV3d": ...

    def SetDirection(self, pDir) -> None: ...
    def GetDirection(self) -> "RwV3d": ...
    def GetRight(self) -> "RwV3d": ...
    def GetUp(self) -> "RwV3d": ...

    def SetAngleDelta(self, fAngleDeltaY) -> None: ...

    def SetAngleY(self, fAngleY) -> None: ...
    def GetAngleY(self) -> "RwReal":
        return m_vAngle.y

    def SetAngleX(self, fAngleX) -> None: ...
    def GetAngleX(self) -> "RwReal":
        return m_vAngle.x

    def SetScale(self, fScale) -> None: ...  #/< 임의로 Scale를 변경(Instance)
    def GetScale(self) -> "RwReal": ...  #/< 임의로 조정한 Scale을 반환

    def SetBaseScale(self, fBaseScale) -> None: ...  #/< BaseScale 변경
    def GetBaseScale(self) -> "RwReal": ...  #/< 설정된 BaseScale을 반환한다.
    def SetPosOffset(self, pPos) -> None: ...  #/< Bone Scale 했을경우 발이 떨어지면 보정하는 함수

    def SetAllAnimation(self, uiAnimKey, fStartTime=0., bLoop=True) -> "RwBool": ...  #/< Set All Animation
    def SetBaseAnimation(self, uiAnimKey, fStartTime=0., bLoop=True) -> "RwBool": ...  #/< Set Base Animation(Client 전용)
    def GetCurBaseAnimKey(self) -> "RwUInt32":  #/< 현재 플레이되고 있는 Anim Key를 반환한다.
        return m_sBaseAnimPlayInfo.m_uiAnimKey
    def IsExistAnim(self, uiAnimKey) -> "RwBool": ...  #/< uiAnimKey의 Animation이 있는지
    def SetBlend(self, eBlendType, fBlendAllpha=0., fBlendInterval=0.1) -> "RwBool": ...  #/< Animation Blend (fBlendAlpha = 1.f 이면 Blend가 안된다.)
    def SetAnimSpeed(self, fSpeed) -> None: ...  #/< Animation의 Speed Default(1.f)
    def GetAnimSpeed(self) -> "RwReal": ...  #/< Animation의 Speed를 반환한다.
    def SetAnimUpdate(self, bAnimUpdate) -> None: ...  #/< Animation를 Update를 할지 말지
    def SetAnimLOD(self, bAnimLOD) -> None:  #/< tw: update the animation less often when far or off screen
        m_bAnimLOD = bAnimLOD
    def GetAnimLOD(self) -> "RwBool":
        return m_bAnimLOD
    def GetAnimUpdate(self) -> "RwBool": ...  #/< Animation를 Update를 하는지 검사하는 함수
    def GetBaseCurrentAnimTime(self) -> "RwReal": ...  #/< 현재 Base Layer Animation의 시간을 얻는 함수
    def GetBaseDurationAnimTime(self) -> "RwReal": ...  #/< 현재 Base Layer Animation의 전체 시간을 얻는 함수
    def SetBaseCurrentAnimTime(self, fCurrTime) -> None: ...  #/< 시간을 강제로 넣는 함수도 필요
    def GetBaseCurrentAnimEnd(self) -> "RwBool": ...
    def GetBaseAnimPlayInfo(self) -> "SAnimPlayInfo": ...  #/< 현재 Animation의 간략 정보를 얻는다.
    def GetDurationAnimTime(self, uiAnimKey) -> "RwReal": ...  #/< uiAnimKey에 해당한는 Animation의 시간을 얻는다.
    def OnAfterAnimEventRun(self) -> None: ...  #/< 현재 시간 이후의 모든 Anim Event를 실행시킨다.

    def GetWidth(self) -> "RwReal": ...  #/< Character Width (x)
    def GetHeight(self) -> "RwReal": ...  #/< Character Height (y)
    def GetDepth(self) -> "RwReal": ...  #/< Character Depth (z)
    def GetMaxExtent(self) -> "RwReal": ...
    def GetFastMaxExtent(self) -> "RwReal": ...

    def SetChangeEquipCItem(self, _pItem, _bAttach, _CBitSet) -> "RwBool": ...
    def SetRemoveEquipCItem(self, _pItem, _CBitSet) -> "RwBool": ...

    #///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
    # 1. pItem		: Change 또는 Remove 하려는 Item 이다.
    # 2. bAttach	: Subweapon 관련 Flag, Subweapon 의 경우 이 Flag이 FALSE여서 실제로는 Attach 되지 않는다는 것을 의미한다.
    # 3. _CBitSet	: Costume 관련 BitFlag Set 이며 반드시 Costume 인 경우에만 입력한다.
    #				  실제 BitFlag Set 값이 0xFFFFFFFF 인 경우는 기존의 방식을 따르며 0xFFFFFFFF가 아닌 경우는 무언가 Attach 또는 Detach 된다는 의미이다.
    #///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
    # < 주의 >
    # 현재 Interface를 사용할때 주의해야 할 사항은 다음과 같다.
    # BitSet에 해당하는 모든메쉬는 단순히 Lib내부적으로 attach, detach된다. 때문에 이 함수를 항상 마지막에 실행시켜야 한다.
    # 이 함수를 먼저 실행한 후 기존방식으로 item을 입거나 벗게되면 다시 그 item때문에 default item부분이 입혀지거나 벗겨지기 때문이다.
    # 항상 Costume관련된 입기 interface는 마지막에 실행한다. 반대로 벗을때는 항상 먼저 실행한다. 동일한 이유이다.
    #///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
    def SetChangeEquipItem(self, pItem, bAttach=True, _CBitSet=dCOSTUME_BITSET_INVALID) -> "RwBool": ...
    def SetRemoveEquipItem(self, pItem, _CBitSet=dCOSTUME_BITSET_INVALID) -> "RwBool": ...

    #///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
    # Toon edge visibiltity를 결정하는 함수
    #///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
    # 호출하면 Toon edge rendering을 끄거나 켤수 있다.
    # 이 함수를 호출하게 되면 내부적으로 Atomic에 Flag를 갖게 되므로 유지보수에 주의하여야 한다.
    # Edge를 끈 상태에서 서버로 부터 부분 mesh를 입는경우, 벗는경우등등 캐릭터의 외관상태변화에 따라 이 함수가 호출되어야 할것이다.
    #///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
    def SetToonEdgeVisibility4CurEquipItem(self, _Visibility) -> "VOID": ...

    def UpdateCharacterAtomicList(self) -> None: ...

    def GetEquipItem(self) -> "CNtlPLEquipItem":
        return m_pEquipItem
    def SetItemGradeEffect(self, eGrade) -> "RwBool": ...  #/< 현재 장착하고 있는 무기에 Grade Effect를 적용한다.

    def GetToonData(self) -> "SToonData":  #/< Toon Data를 얻는다.
        return &m_ToonData

    def SetColor(self, byRed, byGreen, byBlue) -> None: ...  #/< Base Color
    def GetColor(self) -> "RwRGBA":
        return &m_sColor

    def SetAddColor(self, byRed, byGreen, byBlue) -> None: ...
    def GetAddColor(self) -> "RwRGBA":
        return &m_sAddColor

    def SetAlpha(self, byValue) -> None: ...  #/< Base Alpha
    def SetWeightAlpha(self, fWeightValue) -> None: ...  #/< Weight Alpha
    def SetAtomicWeightAlpha(self, pAtomicName, fWeightValue) -> None: ...  #/< Atomic Weight Alpha Value를 세팅한다.

    def SetSkinColor(self, byRed, byGreen, byBlue) -> None: ...  #/< Skin Color
    def GetSkinColor(self) -> "RwRGBA":
        return &m_sSkinColor

    def SetHeadColor(self, byRed, byGreen, byBlue) -> None: ...  #/< Head Color
    def GetHeadColor(self) -> "RwRGBA":
        return &m_sHeadColor

    def SetInkColor(self, byRed, byGreen, byBlue) -> None: ...  #/< Ink Color
    def SetInkThickness(self, fThickness=DEFAULT_INK_THICKNESS) -> None: ...  #/< Ink Thickness

    def CallBackBaseAnim(self, pAnimEvent) -> "int": ...  #/< Animation Event를 받는 Callback 함수
    def RenderCallBack(self, pAtomic) -> "RpAtomic": ...

    # Link Effect 관련
    def GetVecLinkEffect(self) -> "VecLinkEffect":  #/< LinkEffect Vector를 반환한다.
        return &(m_LinkEffectInstance.m_vecLinkEffect)
    def AttachLinkEffect(self, pEventLinkEffect) -> "CNtlInstanceEffect": ...  #/< Link Effect를 Attach 시킨다.
    def DetachLinkEffect(self, pLinkEffect) -> "RwBool": ...  #/< Link Effect를 Detach 시킨다.

    def GetFaceCameraPos(self) -> "RwV3d":  #/< Get Face Camera Position
        return m_pProperty.GetFaceCameraPos()
    def GetFaceCameraLookAt(self) -> "RwV3d":  #/< Set Face Camera LookAt Height
        return m_pProperty.GetFaceCameraLookAt()
    def GetAlphaDistance(self) -> "RwReal": ...

    def IsApplyGroundPitchAngle(self) -> "RwBool": ...

    def fpRenderCB(self, _pParam) -> None: ...

    # Animation update를 skip할때 문제가 발생할 소지가 있다. ex) 튜토리얼에서 월드 트랜스폼이 이루어지지 못하고 char animation으로만 처리할때등등
    # 구간 구간 문제가 생기는 부분에 설정하고 해제한다; Renderstate설정및 복원과 같은 개념으로 사용하면 된다.
    def SetSkipAnimUpdate(self, _Skip=True) -> None: ...
    def SetDeferHiddenBones(self, bDefer) -> None:
        m_bDeferHiddenBones = bDefer

    # Simple material부분의 game option check에 따른 유무를 판단하기 위함 함수이다.
    def SetSkipSimpleMaterial(self, _Skip=True) -> None: ...
    def GetSkipSimpleMaterial(self) -> "RwBool": ...

    # edge를 skip 시킨다.(형석)
    def SetSkipEdge(self, _Skip=False) -> None: ...
    def GetSkipEdge(self) -> "RwBool": ...

    def SetDXT1AlphaCheck(self, _DXT1AlphaCheck) -> None: ...

    # simple material; simplify textures
    def GetSimpleMaterial(self) -> "RwBool":
        return m_SimpleMaterial
    def SetSimpleMaterial(self, _SimpleMaterial) -> "VOID": ...

    # Petrify
    def GetPetrifyMaterial(self) -> "RwBool":
        return m_PetrifySkillActivated
    def SetPetrifyMaterial(self, _PetrifyFlag) -> "VOID": ...

    # Spherical Enviroment Map
    def GetSEM(self) -> "RwTexture":
        return m_pSEMTex

    # enviroment map uv ani toggling
    def ToggleEMUVAni(self, _Visibility) -> "VOID": ...

# #endif
