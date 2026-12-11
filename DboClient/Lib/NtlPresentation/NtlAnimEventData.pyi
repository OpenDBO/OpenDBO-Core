# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlAnimEventData.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlAnimEventData.h` (528 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_ANIM_EVENT_DATA_H_  (preprocessor? i barely know her)
_NTL_ANIM_EVENT_DATA_H_ = True

from GraphicDataTable import *  # noqa: F403 (it is fine)
from NtlInstanceEffect import *  # noqa: F403 (it is fine)
from NtlSoundDefines import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)



# Projectile Type에 따른 추가 파라미터들을 정의하기 위한 Union
@dataclass  # was a struct
class SHissidanData:  #/ Hissidan 타입을 위한 추가 데이터
    self.bApplyAngle: "RwBool" = None  #/< 각도 적용/비적용 유무 (비적용을 하면 Hand Type에 따라서 방향이 휜다)
    self.v2dAngle: "RwV2d" = None  #/< 발사 각도 (X축, Y축)

@dataclass  # was a struct
class SMultiHissidanData:  #/ Multi Hissidan 타입을 위한 추가 데이터
    self.nCount: "RwInt32" = None  #/< Hissidan 개수
    self.pArrayAngle: "RwV2d" = None  #/< 발사 각도들의 배열 (동적 할당한다)

@dataclass  # was a struct
class SHellZoneData:  #/ 마공 포위탄형 타입을 위한 추가 데이터
    self.vTargetEffectOffset: "RwV3d" = None  #/< Target에서의 Offset 거리
    self.fTargetEffectStartWaitTime: "RwReal" = None  #/< Target에 날아가기 전에 기다리는 시간
    self.fTargetEffectSpeed: "RwReal" = None  #/< Target에 날아가는 속도

class UEffectTypeExtraData:
    self.hissidanData: "SHissidanData" = None
    self.multiHissidanData: "SMultiHissidanData" = None
    self.hellZoneData: "SHellZoneData" = None

@dataclass  # was a struct
class SEventAnimHit(SEventAnim):
    self.uiDamage: "RwUInt32" = None
    self.bPowerEffect: "RwBool" = None
    self.eAttackType: "EAttackType" = None  #/< Attack Type
    self.eTargetBehavior: "ETargetBehavior" = None
    self.bKB2Push: "RwBool" = None  #/< 넉다운을 하지 않으면 Push로 처리할지 유무 플래그
    self.eHandType: "EHandType" = None  #/< HandType
    self.uiProjectileEffectType: "EProjectileEffectType" = None  #/< Ball, Beam, Hissidan, hell zone, Multi Hissidan

    self.eProjectileShotType: "EBoneType" = None  #/< 어느 Bone에서 Projectile이 날라가는지 설정
    self.nSubWeaponFlag: "RwInt32" = None  #/< SubWeapon의 어느 Bone에서 나갈지 체크한 플래그

    self.chBoneName = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]  #/< Character Bone Name
    self.chProjectileEffectName = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]  #/< 날라가는 Effect Name
    self.fProjectileSpeed: "RwReal" = None  #/< projectile speed
    self.bTargetAttach: "RwBool" = None  #/< Effect를 Target에 Attach를 할지의 유무
    self.fTargetHeight: "RwReal" = None  #/< Target Effect가 나올 위치 (1이 기본 100%)

    self.chTargetEffectName = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]  #/< Target에 표시될 Effect Name
    self.eTargetEffectType: "ETargetEffectType" = None  #/< Target Effct의 진행 방향 타입
    self.chSubTargetEffect = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]  #/< 범위 공격시 주위 타겟에게 표시될 이펙트
    self.chTargetSoundName = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]  #/< Target에 맞았을 경우 나오는 Sound File Name
    self.eSoundType: "eChannelGroupType" = None  #/< Sound type(CHANNEL_GROUP_VOICE_SOUND or CHANNEL_GROUP_EFFECT_SOUND)
    self.bHitSoundEcho: "RwBool" = None  #/< Hit시 사운드가 Echo 적용될지 유무
    self.bCameraShake: "RwBool" = None  #/< Target Hit시 Camera Shake유무
    self.fCameraShakeFactor: "RwReal" = None  #/< 카메라 셰이크 팩터
    self.fCameraShakeMaxHeight: "RwReal" = None  #/< 카메라 셰이크 최대값 팩터
    self.chWordEffect = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]  #/< Target Hit시 나타날 Word Effect (ex. 파팍)

    self.uEffectTypeExtraData: "UEffectTypeExtraData" = None  #/< Effect Type에 따른 추가 데이터 Union


    def __init__(self):
        eTargetBehavior(TARGET_BEHAVIOR_NONE),
    bKB2Push(False),
    uiDamage(0),
    bPowerEffect(False),
    eHandType(HAND_TYPE_LEFT),
    uiProjectileEffectType(BEID_PROJ_BALL),
    fProjectileSpeed(10.0),
    eProjectileShotType(BONE_CHARACTER),
    nSubWeaponFlag(0),
    bTargetAttach(False),
    fTargetHeight(1.0),
    eSoundType(CHANNEL_GROUP_EFFECT_SOUND),
    bCameraShake(False),
    eTargetEffectType(TARGET_EFFECT_TYPE_NONE),
    bHitSoundEcho(False),
    fCameraShakeFactor(CAMERA_SHAKE_FACTOR),
    def fCameraShakeMaxHeight(self, arg1):
        eEventID = EVENT_ANIM_HIT
        memset(chBoneName, 0, len(chBoneName))
        ZeroMemory(chProjectileEffectName, len(chProjectileEffectName))
        ZeroMemory(chTargetEffectName, len(chTargetEffectName))
        ZeroMemory(chTargetSoundName, len(chTargetSoundName))
        ZeroMemory(chWordEffect, len(chWordEffect))
        ZeroMemory(uEffectTypeExtraData, len(UEffectTypeExtraData))
        ZeroMemory(chSubTargetEffect, len(chSubTargetEffect))

    def __del__(self):
        if uiProjectileEffectType == BEID_PROJ_MULTI_HISSIDAN:
            NTL_ARRAY_DELETE(uEffectTypeExtraData.multiHissidanData.pArrayAngle)  # 동적으로 할당한것이라 Delete해줘야 한다.

    def SaveSerialize(self, sOut) -> None: ...
    def LoadSerialize(self, sIn) -> None: ...


@dataclass  # was a struct
class SEventAnimEnd(SEventAnim):
    self.uiAnimKey: "RwUInt32" = None
    def __init__(self, uiAnimKey):
        eEventID = EVENT_ANIM_END


@dataclass  # was a struct
class SEventVisualEffect(SEventAnim):
    self.chEffectName = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]  #/< Effect Name;
    self.eBoneType: "EBoneType" = None  #/< Effect가 붙을 Bone Type
    self.chBoneName = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]  #/< Attach가 될 Bone Name
    self.vOffSetPos: "RwV3d" = None  #<  Offset;
    self.bAttach: "RwBool" = None  #/< 모델에 Attach 할지 유무
    self.bAttachBone: "RwBool" = None  #/< Bone에 Attach 할지 유무 (TRUE = Bone Attach, FALSE = Pos Attach)
    self.bApplyScale: "RwBool" = None  #/< 부모 Entity의 Scale을 적용할지 유무
    self.bProjectileType: "RwBool" = None  #/< 발사체타입인지 유무

    self.uiUnknown: "int" = None

    def __init__(self, BONE_CHARACTER):
        ZeroMemory(chBoneName, len(chBoneName))
        ZeroMemory(chEffectName, len(chEffectName))
        ZeroMemory(vOffSetPos, len(vOffSetPos))
        bAttach = True
        bAttachBone = False
        bApplyScale = True
        bProjectileType = False

        uiUnknown = 0

        eEventID = EVENT_ANIM_VISUAL_EFFECT


@dataclass  # was a struct
class SEventSound(SEventAnim):
    self.chSoundName = [None] * MAX_DEFAULT_NAME * 2  # was RwChar[MAX_DEFAULT_NAME * 2]  #/< Sound 파일명 (Sound 폴더및 경로명 포함)
    self.chSoundName2 = [None] * MAX_DEFAULT_NAME * 2  # was RwChar[MAX_DEFAULT_NAME * 2]  #/< Sound 파일명 (Sound 폴더및 경로명 포함)
    self.chSoundName3 = [None] * MAX_DEFAULT_NAME * 2  # was RwChar[MAX_DEFAULT_NAME * 2]  #/< Sound 파일명 (Sound 폴더및 경로명 포함)
    self.chSoundName4 = [None] * MAX_DEFAULT_NAME * 2  # was RwChar[MAX_DEFAULT_NAME * 2]  #/< Sound 파일명 (Sound 폴더및 경로명 포함)
    self.eSoundType: "eChannelGroupType" = None  #/< Sound Type (CHANNEL_GROUP_VOICE_SOUND or CHANNEL_GROUP_EFFECT_SOUND)
    self.bLoop: "RwBool" = None  #/< Sound Loop 유무
    self.fSoundVolume: "RwReal" = None  #/< Sound Volume
    self.fSoundDist: "RwReal" = None  #/< 유효 거리
    self.fSoundDecayDist: "RwReal" = None  #/< 사운드 감쇠 거리
    self.fSoundPitchMin: "RwReal" = None  #/< 사운드 피치 최소값
    self.fSoundPitchMax: "RwReal" = None  #/< 사운드 피치 최대값

    def __init__(self):
        eEventID = EVENT_ANIM_VISUAL_SOUND
        ZeroMemory(chSoundName, len(chSoundName))
        ZeroMemory(chSoundName2, len(chSoundName2))
        ZeroMemory(chSoundName3, len(chSoundName3))
        ZeroMemory(chSoundName4, len(chSoundName4))
        eSoundType = CHANNEL_GROUP_EFFECT_SOUND
        bLoop = False
        fSoundVolume = 100.0
        fSoundDist = 15.0
        fSoundDecayDist = 30.0
        fSoundPitchMin = fSoundPitchMax = dNTLSOUND_PITCH_DEFAULT

@dataclass  # was a struct
class SEventFootStep(SEventAnim):
    self.eFootStepType: "EFootStepType" = None
    self.eFootStepMobType: "EFootStepMobType" = None

    def __init__(self):
        eEventID = EVENT_ANIM_FOOT_STEP
        eFootStepType = FOOT_LEFT
        eFootStepMobType = FOOT_TYPE_NORMAL

@dataclass  # was a struct
class SEventLinkEffect(SEventAnim):
    self.chEffectName = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]
    self.chBoneName = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]
    self.vOffsetPos: "RwV3d" = None
    self.bAttachBone: "RwBool" = None

    def __init__(self):
        eEventID = EVENT_ANIM_LINK_EFFECT
        ZeroMemory(chEffectName, len(chEffectName))
        ZeroMemory(chBoneName, len(chBoneName))
        ZeroMemory(vOffsetPos, len(vOffsetPos))
        bAttachBone = False


#/////////////////////////////////////////////////////////////////////////
# Slow Time Event
#////////////////////////////////////////////////////////////////////////
@dataclass  # was a struct
class SEventWeightTime(SEventAnim):
    self.fLifeTime: "RwReal" = None  #/< Slow 효과가 발휘될 시간
    self.fWeightValue: "RwReal" = None  #/< 얼마나 느려질지에 대한 Weight값

    def __init__(self):
        eEventID = EVENT_ANIM_WEIGHT_TIME
        fLifeTime = 0.0
        fWeightValue = 1.0


@dataclass  # was a struct
class SEventTrace(SEventAnim):
    #/ Trace가 어디에 붙을지의 타입
    class EAttachType(IntEnum):
        CHARACTER_BONE = auto()  #/< 캐릭터 본에 붙는다.
        WEAPONE_BONE = auto()  #/< 무기 본에 붙는다.
        SUB_WEAPON_BONE = auto()  #/< 보조무기 본에 붙는다.

    #/ 궤적 설정이 이벤트 설정값을 따를지, Weapon 설정값을 따를지 결겅
    class ETraceKind(IntEnum):
        EVENT_TRACE = auto()  #/< Event의 설정값을 따른다.
        ITEM_TRACE = auto()  #/< Item의 설정값을 따른다.

    self.fLifeTime: "RwReal" = None  #/< 궤적의 표시 시간
    self.fEdgeLifeTime: "RwReal" = None  #/< Edge의 Life Time
    self.eAttachType: "EAttachType" = None  #/< 궤적이 어디에 붙을지
    self.eTraceKind: "ETraceKind" = None  #/< 궤적이 Item 설정을 따를지
    self.strStartBoneName = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]  #/< 첫번째 Bone의 이름
    self.strEndBoneName = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]  #/< 두번째 Bone의 이름
    self.strTexture = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]  #/< Texture File Name
    self.v3dStartBoneOffset: "RwV3d" = None  #/< 첫번째 Bone의 Offset
    self.v3dEndBoneOffset: "RwV3d" = None  #/< 두번째 Bone의 Offset
    self.fEdgeGap: "RwReal" = None  #/< 몇초마다 Edge을 생성할지의 값
    self.nSplinePointCount: "RwInt32" = None  #/< Spline으로 생성하는 버텍스의 갯수 (두개의 Edge사이에 생성되는 버텍스의 개수이다)
    self.nMaxEdgeCount: "RwInt32" = None  #/< 최대 Edge Count
    self.fMaxLength: "RwReal" = None  #/< 궤적의 최대 길이
    self.eSrcBlend: "RwBlendFunction" = None  #/< Src Blend State
    self.eDestBlend: "RwBlendFunction" = None  #/< Dest Blend State
    self.colStartColor: "RwRGBA" = None  #/< 시작 Color값
    self.colEndColor: "RwRGBA" = None  #/< 끝 Color값

    def __init__(self):
        fEdgeLifeTime(0.3),
    fEdgeGap(0.03),
    nSplinePointCount(10),
    nMaxEdgeCount(500),
    def fMaxLength(self, f):
        eEventID = EVENT_ANIM_TRACE_EFFECT
        eSrcBlend = rwBLENDSRCALPHA
        eDestBlend = rwBLENDONE
        eAttachType = CHARACTER_BONE
        eTraceKind = EVENT_TRACE
        ZeroMemory(strStartBoneName, len(strStartBoneName))
        ZeroMemory(strEndBoneName, len(strEndBoneName))
        ZeroMemory(strTexture, len(strTexture))
        ZeroMemory(v3dStartBoneOffset, len(RwV3d))
        ZeroMemory(v3dEndBoneOffset, len(RwV3d))
        colStartColor.red = colStartColor.green = colStartColor.blue = 255
        colEndColor.red = colEndColor.green = colEndColor.blue = 255
        colStartColor.alpha = 255
        colEndColor.alpha = 0


#/ Sub Weapon 활성화 이벤트
@dataclass  # was a struct
class SEventSubWeapon(SEventAnim):
    self.eSubWeaponActiveFlag: "ESubWeaponActiveFlag" = None

    def __init__(self, SUB_WEAPON_DEACTIVE):
        eEventID = EVENT_ANIM_SUB_WEAPON


#/ Post Effect 이벤트 (화면위에 중심선 표시 이벤트)
@dataclass  # was a struct
class SEventPostEffect(SEventAnim):
    self.szPostEffectName = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]  #/< 사용될 PostEffect의 이름
    self.eTarget: "EPostEffectTypeFlag" = None  #/< PostEffect의 Target 종류
    self.v3dOffset: "RwV3d" = None  #/< PostEffect가 붙을 위치의 Offset값
    self.bCenterFixEnable: "RwBool" = None  #/< 중심점 고정 기능
    self.fTargetHeight: "RwReal" = None  #/< 대상을 타겟으로 설정한경우 높이값(바운딩박스 상대값)
    self.szPCBoneName = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]  #/< 대상을 PC로 설정한경우 Attach할 Bone의 이름

    def __init__(self):
        eEventID = EVENT_ANIM_POST_EFFECT

        ZeroMemory(szPostEffectName, len(szPostEffectName))
        ZeroMemory(v3dOffset, len(v3dOffset))
        ZeroMemory(szPCBoneName, len(szPCBoneName))
        eTarget = POST_EFFECT_TARGET_TYPE_SELF
        bCenterFixEnable = True
        fTargetHeight = 1.0


# Summon Pet Event
@dataclass  # was a struct
class SEventSummonPet(SEventAnim):
    def __init__(self):
        eEventID = EVENT_ANIM_SUMMON_PET

@dataclass  # was a struct
class SEventAnimCinematic(SEventAnim):
    self.eAnimCinematicEventType: "EAnimCinematicEventType" = None

    def __init__(self):
        eEventID = EVENT_ANIM_TMQ
        eAnimCinematicEventType = E_ANIM_CINEMATIC_TMQ_IN

# Alpha Event
@dataclass  # was a struct
class SEventAlpha(SEventAnim):
    # Alpha Event Apply Type
    class EAlphaEventType(IntEnum):
        E_ALPHA_EVENT_CLUMP = auto()
        E_ALPHA_EVENT_ATOMIC = auto()
    #////////////////////////////////////////////////////////////////////////

    self.nStartAlpha: "RwInt32" = None  #/< Fade 시작 알파값 (0~255)
    self.nDestAlpha: "RwInt32" = None  #/< Fade Dest 알파값 (0~255)
    self.fFadeTime: "RwReal" = None  #/< Fade 되는 시간
    self.fLifeTime: "RwReal" = None  #/< 이벤트가 유지되는 Life Time
    self.eAlphaEventType: "EAlphaEventType" = None  #/< 알파 이벤트 적용 타입
    self.bfAtomicList: "BITFLAG" = None  #/< 알파가 적용될 아토믹들의 Index 플래그


    def __init__(self):
        eEventID = EVENT_ANIM_ALPHA
        nStartAlpha = 255
        nDestAlpha = 0
        fFadeTime = 1.0
        fLifeTime = 1.0
        eAlphaEventType = E_ALPHA_EVENT_CLUMP
        bfAtomicList = 0

# 폭발 이벤트
@dataclass  # was a struct
class SEventExplosion(SEventAnim):
    self.eType: "ENtlPLExplosionEventType" = None

    def __init__(self):
        eEventID = EVENT_ANIM_EXPLOSION
        eType = EXPLOSION_EVENT_TYPE_NORMAL

# 연출 이벤트
@dataclass  # was a struct
class SEventDirect(SEventAnim):
    self.eType: "ENtlPLDirectEventType" = None

    def __init__(self):
        eEventID = EVENT_ANIM_DIRECT
        eType = DIRECT_EVENT_TYPE_CAMERA_SHAKE

# 칼라 체인지 이벤트
@dataclass  # was a struct
class SEventColorChange(SEventAnim):
    self.eType: "EColorChangeType" = None
    self.colorEdge: "RwRGBA" = None
    self.colorBody: "RwRGBA" = None
    self.colorAdd: "RwRGBA" = None

    def __init__(self):
        eEventID = EVENT_ANIM_COLOR_CHANGE
        eType = COLOR_CHANGE_TYPE_START
        colorEdge.red = colorEdge.green = colorEdge.blue = 0
        colorBody.red = colorBody.green = colorBody.blue = 255
        colorAdd.red = colorAdd.green = colorAdd.blue = 0
        colorEdge.alpha = colorBody.alpha = colorAdd.alpha = 255

#/ 늘어날 BONE에 대한 정보
@dataclass  # was a struct
class StretchBoneInfo:
    self.szBoneName = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]
    self.fStretchSpeed: "RwReal" = None
    self.fWidth: "RwReal" = None

    def __init__(self):
        ZeroMemory(szBoneName, len(szBoneName))
        fStretchSpeed = 100.0
        fWidth = 1.0

#/ BONE을 늘리는 이벤트
@dataclass  # was a struct
class SEventStretch(SEventAnim):
    self.eType: "EStretchEventType" = None
    RwChar szBoneName[2][MAX_DEFAULT_NAME]
    self.fStretchSpeed: "RwReal" = None
    self.fWidth: "RwReal" = None
    self.fAccel: "RwReal" = None
    self.szScaleBone = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]
    self.fScaleSize: "RwReal" = None
    self.szAxisBone = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]
    self.szTargetEffect = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]

    def __init__(self):
        eEventID = EVENT_ANIM_STRETCH
        fScaleSize = 1.0
        fStretchSpeed = 10.0
        fWidth = 1.0
        fAccel = 25.0
        sprintf_s(szBoneName[0], "Bip01 L UpperArm")
        sprintf_s(szBoneName[1], "Bip01 L Forearm")
        sprintf_s(szScaleBone, "Bip01 L Hand")
        sprintf_s(szAxisBone, "Bip01 L Clavicle")
        ZeroMemory(szTargetEffect, len(szTargetEffect))
        eType = E_STRETCH_PULLING

#/ 스킬등에서 사용되는 트리거 이벤트
@dataclass  # was a struct
class SEventTrigger(SEventAnim):
    def __init__(self):
        eEventID = EVENT_ANIM_TRIGGER

#/ 스킬 캔슬에 사용되는 이벤트
@dataclass  # was a struct
class SEventSkillCancel(SEventAnim):
    def __init__(self):
        eEventID = EVENT_ANIM_SKILL_CANCEL

#/ 각 이벤트 구조체의 사이즈를 반환한하는 함수
def GetAnimEventSize(eType) -> "RwUInt32":
    match eType:
        case EVENT_ANIM_HIT:
            return len(SEventAnimHit)
        case EVENT_ANIM_VISUAL_EFFECT:
            return len(SEventVisualEffect)
        case EVENT_ANIM_VISUAL_SOUND:
            return len(SEventSound)
        case EVENT_ANIM_FOOT_STEP:
            return len(SEventFootStep)
        case EVENT_ANIM_LINK_EFFECT:
            return len(SEventLinkEffect)
        case EVENT_ANIM_WEIGHT_TIME:
            return len(SEventWeightTime)
        case EVENT_ANIM_TRACE_EFFECT:
            return len(SEventTrace)
        case EVENT_ANIM_SUB_WEAPON:
            return len(SEventSubWeapon)
        case EVENT_ANIM_POST_EFFECT:
            return len(SEventPostEffect)
        case EVENT_ANIM_SUMMON_PET:
            return len(SEventSummonPet)
        case EVENT_ANIM_TMQ:
            return len(SEventAnimCinematic)
        case EVENT_ANIM_ALPHA:
            return len(SEventAlpha)
        case EVENT_ANIM_EXPLOSION:
            return len(SEventExplosion)
        case EVENT_ANIM_DIRECT:
            return len(SEventDirect)
        case EVENT_ANIM_COLOR_CHANGE:
            return len(SEventColorChange)
        case EVENT_ANIM_STRETCH:
            return len(SEventStretch)
        case EVENT_ANIM_TRIGGER:
            return len(SEventTrigger)
        case EVENT_ANIM_SKILL_CANCEL:
            return len(SEventSkillCancel)

    return 0


# #endif
