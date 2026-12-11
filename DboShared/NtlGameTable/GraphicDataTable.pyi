# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/GraphicDataTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/GraphicDataTable.h` (907 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	GraphicDataTable.h
#
#	Begin		:	2006-05-29
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hong Ho Dong   ( battery@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************
# #ifndef _GRAPHIC_DATA_TABLE_H_  (preprocessor? i barely know her)
_GRAPHIC_DATA_TABLE_H_ = True

from NtlVector import *  # noqa: F403 (it is fine)

MAX_UPGRADE_EFFECT_COUNT = 16
MAX_DEFAULT_NAME = 32
ANIM_EVENT_NONE_TIME = 0.

# 카메라 셰이크
CAMERA_SHAKE_FACTOR = 8.0
CAMERA_SHAKE_MAX_HEIGHT_FACTOR = 2.0

RwChar = char
RwFixed = long
RwInt32 = int
RwUInt32 = unsigned int
RwInt16 = short
RwUInt16 = unsigned short
RwUInt8 = unsigned char
RwInt8 = signed char
RwReal = float
RwBool = RwInt32


# #if _IS_SERVER_
RwV2d = struct RwV2d
@dataclass  # was a struct
class RwV2d:
    self.x: "float" = None
    self.y: "float" = None
RwV3d = struct RwV3d
@dataclass  # was a struct
class RwV3d:
    self.x: "float" = None
    self.y: "float" = None
    self.z: "float" = None

@dataclass  # was a struct
class RwRGBA:
    self.red: "RwUInt8" = None
    /**< red component */
    self.green: "RwUInt8" = None
    /**< green component */
    self.blue: "RwUInt8" = None
    /**< blue component */
    self.alpha: "RwUInt8" = None
    /**< alpha component */
# #endif

# Shared
class EGraphicAnimCommon(IntEnum):
    ATTACK_ANIMATION_SET_NUM = 6

    ATTACK_ANIMATION_START = 1000
    ATTACK_ANIMATION_DEFAULT = ATTACK_ANIMATION_START
    ATTACK_ANIMATION_GLOVE = ATTACK_ANIMATION_DEFAULT + ATTACK_ANIMATION_SET_NUM
    ATTACK_ANIMATION_GUN = ATTACK_ANIMATION_GLOVE + ATTACK_ANIMATION_SET_NUM
    ATTACK_ANIMATION_STAFF = ATTACK_ANIMATION_GUN + ATTACK_ANIMATION_SET_NUM
    ATTACK_ANIMATION_DUAL_GUN = ATTACK_ANIMATION_STAFF + ATTACK_ANIMATION_SET_NUM
    ATTACK_ANIMATION_END = ATTACK_ANIMATION_DUAL_GUN + ATTACK_ANIMATION_SET_NUM

    SKILL_ANIMATION_START = 2000
    SKILL_ANIMATION_END = SKILL_ANIMATION_START + 200

    HTB_ANIMATION_START = 3000
    HTB_ANIMATION_END = HTB_ANIMATION_START + 50

# Social
class ESocialAnimationList(IntEnum):
    SOCIAL_ANIMATION_START = 1500
    SOC_AGREE = SOCIAL_ANIMATION_START
    SOC_NO = auto()
    SOC_BYE = auto()
    SOC_HAPPY = auto()
    SOC_LAUGH = auto()
    SOC_SAD = auto()
    SOC_CLAP_HANDS = auto()
    SOC_POINT = auto()
    SOC_RUSH = auto()
    SOC_YEAH = auto()
    SOC_AMUSE = auto()
    SOC_HI = auto()
    SOC_PAFUPAFU = auto()
    SOC_COURTESY = auto()
    SOC_POKE = auto()
    SOC_CONFUSION = auto()
    SOCIAL_ANIMATION_END = SOC_CONFUSION

# Attack
class EAttackAnimationList(IntEnum):
    ATK_DEF_1 = ATTACK_ANIMATION_START
    ATK_DEF_2 = auto()
    ATK_DEF_3 = auto()
    ATK_DEF_4 = auto()
    ATK_DEF_5 = auto()
    ATK_DEF_6 = auto()
    ATK_GLOVE_1 = auto()
    ATK_GLOVE_2 = auto()
    ATK_GLOVE_3 = auto()
    ATK_GLOVE_4 = auto()
    ATK_GLOVE_5 = auto()
    ATK_GLOVE_6 = auto()
    ATK_GUN_1 = auto()
    ATK_GUN_2 = auto()
    ATK_GUN_3 = auto()
    ATK_GUN_4 = auto()
    ATK_GUN_5 = auto()
    ATK_GUN_6 = auto()
    ATK_STAFF_1 = auto()
    ATK_STAFF_2 = auto()
    ATK_STAFF_3 = auto()
    ATK_STAFF_4 = auto()
    ATK_STAFF_5 = auto()
    ATK_STAFF_6 = auto()
    ATK_DGUN_1 = auto()
    ATK_DGUN_2 = auto()
    ATK_DGUN_3 = auto()
    ATK_DGUN_4 = auto()
    ATK_DGUN_5 = auto()
    ATK_DGUN_6 = auto()

#Battle
class EBattleAnimationList(IntEnum):
    BATTLE_ANIMATION_START = 0x1F4
    BTL_DEF_FP_LOOP = 0x1F4
    BTL_DEF_FP_HURT = 0x1F5
    BTL_DEF_FP_DOT_HURT = 0x1F6
    BTL_DEF_FP_IDLE = 0x1F7
    BTL_DEF_BLOCK_DEF = 0x1F8
    BTL_DEF_BLOCK_START = 0x1F9
    BTL_DEF_BLOCK_END = 0x1FA
    BTL_DEF_DODGE = 0x1FB
    BTL_DEF_KD_FLYING = 0x1FC
    BTL_DEF_KD_LANDING = 0x1FD
    BTL_DEF_KD_HURT = 0x1FE
    BTL_DEF_KD_STAND_UP = 0x1FF
    BTL_DEF_STUN = 0x200
    BTL_DEF_COUNTER = 0x201
    BTL_DEF_GUARD_CRUSH = 0x202
    BTL_DEF_HTB_HOMING_UP = 0x203
    BTL_DEF_HTB_HOMING_IDLE = 0x204
    BTL_DEF_HTB_HOMING_DOWN = 0x205
    BTL_DEF_HTB_HOMING_LANDING = 0x206
    BTL_DEF_HTB_TOSS_UP = 0x207
    BTL_DEF_HTB_TOSS_IDLE = 0x208
    BTL_DEF_HTB_TOSS_HURT = 0x209
    BTL_DEF_HTB_FALL_DOWN = 0x20A
    BTL_DEF_HTB_FALL_DOWN_LANDING = 0x20B
    BTL_DEF_HTB_FALL_DOWN_HURT = 0x20C
    BTL_GUN_FP_LOOP = 0x20D
    BTL_GUN_FP_HURT = 0x20E
    BTL_GUN_FP_DOT_HURT = 0x20F
    BTL_GUN_FP_IDLE = 0x210
    BTL_GUN_BLOCK_DEF = 0x211
    BTL_GUN_BLOCK_START = 0x212
    BTL_GUN_BLOCK_END = 0x213
    BTL_GUN_DODGE = 0x214
    BTL_GUN_KD_FLYING = 0x215
    BTL_GUN_KD_LANDING = 0x216
    BTL_GUN_KD_HURT = 0x217
    BTL_GUN_KD_STAND_UP = 0x218
    BTL_GUN_COUNTER = 0x219
    BTL_GUN_GUARD_CRUSH = 0x21A
    BTL_STAFF_FP_LOOP = 0x21B
    BTL_STAFF_FP_HURT = 0x21C
    BTL_STAFF_FP_DOT_HURT = 0x21D
    BTL_STAFF_FP_IDLE = 0x21E
    BTL_STAFF_BLOCK_DEF = 0x21F
    BTL_STAFF_BLOCK_START = 0x220
    BTL_STAFF_BLOCK_END = 0x221
    BTL_STAFF_DODGE = 0x222
    BTL_STAFF_KD_FLYING = 0x223
    BTL_STAFF_KD_LANDING = 0x224
    BTL_STAFF_KD_HURT = 0x225
    BTL_STAFF_KD_STAND_UP = 0x226
    BTL_STAFF_COUNTER = 0x227
    BTL_STAFF_GUARD_CRUSH = 0x228
    BTL_DGUN_FP_LOOP = 0x229
    BTL_DGUN_FP_HURT = 0x22A
    BTL_DGUN_FP_DOT_HURT = 0x22B
    BTL_DGUN_FP_IDLE = 0x22C
    BTL_DGUN_BLOCK_DEF = 0x22D
    BTL_DGUN_BLOCK_START = 0x22E
    BTL_DGUN_BLOCK_END = 0x22F
    BTL_DGUN_DODGE = 0x230
    BTL_DGUN_KD_FLYING = 0x231
    BTL_DGUN_KD_LANDING = 0x232
    BTL_DGUN_KD_HURT = 0x233
    BTL_DGUN_KD_STAND_UP = 0x234
    BTL_DGUN_COUNTER = 0x235
    BTL_DGUN_GUARD_CRUSH = 0x236
    BATTLE_ANIMATION_END = 0x236

#Common Animation
class ECommonAnimationList(IntEnum):
    COMMON_ANIMATION_START = 0x1
    NML_SPAWN = 0x1
    NML_IDLE_LOOP = 0x2
    NML_IDLE_01 = 0x3
    NML_IDLE_02 = 0x4
    NML_IDLE_HURT = 0x5
    NML_IDLE_DOT_HURT = 0x6
    SIT_DOWN = 0x7
    SIT_IDLE = 0x8
    SIT_UP = 0x9
    SIT_HURT = 0xA
    JUMP_START = 0xB
    JUMP_HOVER = 0xC
    JUMP_LANDING_SHORT = 0xD
    JUMP_LANDING_LONG = 0xE
    WALK_FRONT = 0xF
    RUN_FRONT = 0x10
    IDLE_RUN_FRONT = 0x11
    RUN_BACK = 0x12
    IDLE_RUN_BACK = 0x13
    TURN_LEFT = 0x14
    TURN_RIGHT = 0x15
    SWIM_IDLE = 0x16
    SWIM_FRONT = 0x17
    SWIM_BACK = 0x18
    SWIM_IDLE_HURT = 0x19
    SWIM_FAINTING = 0x1A
    HOVER_IDLE = 0x1B
    HOVER_FRONT = 0x1C
    HOVER_IDLE_HURT = 0x1D
    HOVER_UP = 0x1E
    HOVER_DOWN = 0x1F
    HOVER_LANDING = 0x20
    FAINTING = 0x21
    FAINTING_STAND_UP = 0x22
    NML_DASH_FRONT = 0x23
    NML_DASH_FRONT_LANDING = 0x24
    NML_DASH_BACK = 0x25
    NML_DASH_BACK_LANDING = 0x26
    NML_DASH_LEFT = 0x27
    NML_DASH_LEFT_LANDING = 0x28
    NML_DASH_RIGHT = 0x29
    NML_DASH_RIGHT_LANDING = 0x2A
    NML_CHARGE_START = 0x2B
    NML_CHARGE_LOOP = 0x2C
    NML_CHARGE_END = 0x2D
    NML_RIDE = 0x2E
    NML_SCOUTER_ON_OFF = 0x2F
    NML_SCOUTER_BURST = 0x30
    NML_SKILL_ABILITY = 0x31
    NML_TRANSFORM_SEQUELA = 0x32
    NML_USE_HOIPOI_CAPSULE = 0x33
    NML_STAFF_IDLE_LOOP = 0x34
    NML_STAFF_IDLE_01 = 0x35
    NML_STAFF_IDLE_02 = 0x36
    NML_STAFF_FRONT_RUN = 0x37
    NML_STAFF_IDLE_RUN_FRONT = 0x38
    NML_STAFF_BACK_RUN = 0x39
    NML_STAFF_LEFT_TURN = 0x3A
    NML_STAFF_RIGHT_TURN = 0x3B
    NML_STAFF_SIT_DOWN = 0x3C
    NML_STAFF_SIT_IDLE = 0x3D
    NML_STAFF_SIT_UP = 0x3E
    NML_DGUN_IDLE_LOOP = 0x3F
    NML_DGUN_IDLE_01 = 0x40
    NML_DGUN_IDLE_02 = 0x41
    NML_DGUN_FRONT_RUN = 0x42
    NML_DGUN_IDLE_RUN_FRONT = 0x43
    NML_DGUN_SIT_DOWN = 0x44
    NML_DGUN_SIT_IDLE = 0x45
    NML_DGUN_SIT_UP = 0x46
    NML_RETURN_START = 0x47
    NML_RETURN_CASTING = 0x48
    NML_RETURN_END = 0x49
    NML_COMMON_ANIM_01 = 0x4A
    FLYING_MOVE_FRONT = 0x4B
    FLYING_MOVE_BACK = 0x4C
    FLYING_MOVE_RIGHT = 0x4D
    FLYING_MOVE_LEFT = 0x4E
    NML_MOVE_LEFT = 0x4F
    NML_MOVE_RIGHT = 0x50
    FLYING_DASH_FRONT = 0x56
    FLYING_DASH_BACK = 0x57
    FLYING_STAND_UP = 0x58
    FLYING_STAND_DOWN = 0x59
    FLYING_STAND_IDLE = 0x5A
    FLYING_JUMP_HIGH = 0x5B
    FLYING_POSE_1 = 0x5C  # flying front with hands out (accel in tw)
    FLYING_POSE_2 = 0x5D  # flying front with hands on body
    FLYING_POSE_3 = 0x5E  # flying front with hands front
    COMMON_ANIMATION_END_CURRENT = 0x5F
    COMMON_ANIMATION_END = 0x64

# 변신 상태의 애니메이션 리스트
class ETransformAnimationList(IntEnum):
    TRANSFORM_ANIMATION_START = 0x1194
    TRANS_IDLE = 0x1194
    TRANS_RUN_FRONT = 0x1195
    TRANS_RUN_BACK = 0x1196
    TRANS_ATK_DEF_1 = 0x1197
    TRANS_ATK_DEF_2 = 0x1198
    TRANS_SPAWN = 0x1199
    TRANSFORM_ANIMATION_END = 0x1199

# PC의 Trigger Animation List
class ETriggerAnimationList(IntEnum):
    PC_TRIGGER_ANIMATION_START = 4000
    PC_TRIGGER_ANIMATION_END = PC_TRIGGER_ANIMATION_START + 100

# PC가 비클을 탈때의 애니메이션 리스트
class EPCVehicleSRPAnimationList(IntEnum):
    VEHICLE_SRP1_ANIMATION_START = 0x1388
    VEHICLE_SRP1_IDLE = 0x1388
    VEHICLE_SRP1_RUN = 0x1389
    VEHICLE_SRP1_START = 0x138A
    VEHICLE_SRP1_STOP = 0x138B
    VEHICLE_SRP1_JUMP = 0x138C
    VEHICLE_SRP1_TURN_LEFT = 0x138D
    VEHICLE_SRP1_TURN_RIGHT = 0x138E
    VEHICLE_SRP1_LANDING = 0x138F
    VEHICLE_SRP1_ANIMATION_END = 0x138F
    VEHICLE_SRP2_ANIMATION_START = 0x13EC
    VEHICLE_SRP2_IDLE = 0x13EC
    VEHICLE_SRP2_RUN = 0x13ED
    VEHICLE_SRP2_START = 0x13EE
    VEHICLE_SRP2_STOP = 0x13EF
    VEHICLE_SRP2_JUMP = 0x13F0
    VEHICLE_SRP2_TURN_LEFT = 0x13F1
    VEHICLE_SRP2_TURN_RIGHT = 0x13F2
    VEHICLE_SRP2_LANDING = 0x13F3
    VEHICLE_SRP2_ANIMATION_END = 0x13F3

#/ SubWeapon의 Animation List
class EItemAnimationList(IntEnum):
    ITEM_ANIMATION_START = 1
    ITEM_IDLE = 1
    ITEM_ATTACK = auto()

    ITEM_ANIMATION_END = ITEM_ATTACK

#/ Trigger Object의 Animation List
class EObjectAnimationList(IntEnum):
    OBJECT_ANIMATION_START = 1
    OBJECT_ANIMATION_END = 20

#/ 탈것 애니메이션 리스트
class EVehicleAnimationList(IntEnum):
    VEHICLE_ANIMATION_START = 1
    VEHICLE_IDLE = VEHICLE_ANIMATION_START
    VEHICLE_RUN = auto()
    VEHICLE_START = auto()
    VEHICLE_STOP = auto()
    VEHICLE_JUMP = auto()
    VEHICLE_TURN_LEFT = auto()
    VEHICLE_TURN_RIGHT = auto()
    VEHICLE_LANDING = auto()
    VEHICLE_ANIMATION_END = auto()

#/ 아이템 사용 애니메이션 리스트
class EItemUseAnimationList(IntEnum):
    ITEM_USE_ANIMATION_START = 6000
    ITEM_USE_ANIMATION_END = 6050

#Animaiton Event
class EAnimEventType(IntEnum):
    EVENT_ANIM_NONE = auto()  #/< Default
    EVENT_ANIM_END = auto()  #/< Animation Play가 끝났을 때
    EVENT_ANIM_HIT = auto()  #/< Hit Event
    EVENT_ANIM_VISUAL_EFFECT = auto()  #/< Visual Effect가 나올 때 (Loop Effect의 경우 Animation이 바뀔 경우 소멸된다.)
    EVENT_ANIM_VISUAL_SOUND = auto()  #/< Sound를 Play를 해야 할 경우
    EVENT_ANIM_FOOT_STEP = auto()  #/< Character가 발이 땅에 땋았을 경우
    EVENT_ANIM_LINK_EFFECT = auto()  #/< Character가 Create가 될 때 부터 붙는 Effect (Loop Effect만 가능)
    EVENT_ANIM_WEIGHT_TIME = auto()  #/< Character간의 전투에서 특정 시간 동안 Time을 빠르게 또는 늦게 Play 할경우(HTB에서만 사용이 된다.)
    EVENT_ANIM_TRACE_EFFECT = auto()  #/< 궤적 이펙트 이벤트
    EVENT_ANIM_SUB_WEAPON = auto()  #/< SubWeapon 활성화 이벤트
    EVENT_ANIM_POST_EFFECT = auto()  #/< PostEffect Event
    EVENT_ANIM_SUMMON_PET = auto()  #/< SummonPet Effect
    EVENT_ANIM_TMQ = auto()  #/< TMQ Event
    EVENT_ANIM_ALPHA = auto()  #/< Alpha Fade Event
    EVENT_ANIM_EXPLOSION = auto()  #/< TMQ 폭발 이벤트
    EVENT_ANIM_DIRECT = auto()  #/< 연출용 이벤트
    EVENT_ANIM_COLOR_CHANGE = auto()  #/< 컬러 체인지 이벤트
    EVENT_ANIM_STRETCH = auto()  #/< 본을 늘리는 이벤트
    EVENT_ANIM_TRIGGER = auto()  #/< 스킬등에서 사용되는 트리거 이벤트
    EVENT_ANIM_SKILL_CANCEL = auto()  #/< 스킬 캔슬 타이밍 이벤트

class ETargetBehavior(IntEnum):
    #Chain Attack
    TARGET_BEHAVIOR_NONE = auto()  #/< Default
    TARGET_BEHAVIOR_PUSH = auto()  #/< Target이 뒤로 밀린다.
    TARGET_BEHAVIOR_KNOCK_DOWN = auto()  #/< Target이 뒤로 날라 간다.

    #HTB
    TARGET_BEHAVIOR_TOSS = auto()  #/< Target을 공중으로 올린다.
    TARGET_BEHAVIOR_FALL_DOWN = auto()  #/< Target을 바닥으로 내려 친다.

class EModuleSkillAnimationList(IntEnum):
    MODULE_SKILL_ANIMATION_START = 7000
    MODULE_SKILL_ANIMATION_END = 7400

class EAttackType(IntEnum):
    ATTACK_TYPE_PHYSICAL = 0x0
    ATTACK_TYPE_ENERGY = 0x1

class EHandType(IntEnum):
    HAND_TYPE_LEFT = 0x0
    HAND_TYPE_RIGHT = 0x1

# Projectile이 어디서 나갈지의 플래그
class EBoneType(IntEnum):
    BONE_CHARACTER = auto()  #/< 캐릭터의 Bone에서 발사된다.
    BONE_WEAPON = auto()  #/< Weapon의 Bone에서 발사된다. (하나의 Bone이름으로 정해져있다.)
    BONE_SUB_WEAPON = auto()  #/< Sub Weapon의 Bone에서 발사된다. (3개이상의 Bone에서 선택적으로 적용된다)

# 어느 SubWeapon Bone을 설정할지(중복설정가능)에 사용되는 Flag
class ESubWeaponBoneFlag(IntEnum):
    SUB_WEAPON_PROJECTILE_1 = 1
    SUB_WEAPON_PROJECTILE_2 = 2
    SUB_WEAPON_PROJECTILE_3 = 4

# SubWeapon Event에 사용되는 Flag
class ESubWeaponActiveFlag(IntEnum):
    SUB_WEAPON_ACTIVE = auto()  #/< SubWeapon 활성화 (SubWeapon으로 무기를 체인지 한다.)
    SUB_WEAPON_DEACTIVE = auto()  #/< SubWeapon 비활성 (일반 Weapon으로 무기를 체인지 한다.)

# PostEffect Event에 사용되는 타겟 플래그
class EPostEffectTypeFlag(IntEnum):
    POST_EFFECT_TARGET_TYPE_SELF = auto()  #/< PC에 Post Effect 위치 설정
    POST_EFFECT_TARGET_TYPE_TARGET = auto()  #/< 적에게 Post Effect 위치 설정

#/ Target에 표시될 Effect의 방향 설정 플래그
class ETargetEffectType(IntEnum):
    TARGET_EFFECT_TYPE_NONE = auto()  #/< 아무런 설정값이 없는 일반 이펙트
    TARGET_EFFECT_TYPE_SIDE = auto()  #/< 타겟의 옆방향으로 진행되는 이펙트
    TARGET_EFFECT_TYPE_FRONT = auto()  #/< 타겟의 정면 방향(or 후면 방향)으로 진행되는 이펙트

# Projectile Effect Type
class EProjectileEffectType(IntEnum):
    BEID_PROJ_BALL = 2000
    BEID_PROJ_BEAM = 2001
    BEID_PROJ_HISSIDAN = 2002
    BEID_PROJ_HELLZONE = 2003
    BEID_PROJ_MULTI_HISSIDAN = 2004
    BEID_PROJ_MAGARE = 2005

class EAnimCinematicEventType(IntEnum):
    E_ANIM_CINEMATIC_TMQ_IN = 0x0
    E_ANIM_CINEMATIC_TMQ_OUT = 0x1
    E_ANIM_CINEMATIC_DWC_IN = 0x2

# Explosion event type
class ENtlPLExplosionEventType(IntEnum):
    EXPLOSION_EVENT_TYPE_SMALL = 0  # 작은 폭발
    EXPLOSION_EVENT_TYPE_NORMAL = 1  # 중간 폭발
    EXPLOSION_EVENT_TYPE_BIG = 2  # 큰 폭발

# Direct Event Type
class ENtlPLDirectEventType(IntEnum):
    DIRECT_EVENT_TYPE_CAMERA_SHAKE = auto()

# Foot Step Type
class EFootStepType(IntEnum):
    FOOT_LEFT = 0
    FOOT_RIGHT = 1

# 발자국날때 어떤 소리가 날지 Mob 타입
class EFootStepMobType(IntEnum):
    FOOT_TYPE_NORMAL = auto()
    FOOT_TYPE_LARGE = auto()

class EColorChangeType(IntEnum):
    COLOR_CHANGE_TYPE_START = auto()
    COLOR_CHANGE_TYPE_END = auto()
    COLOR_CHANGE_TYPE_ANIM = auto()

#/ 스트레치 이벤트 타입
class EStretchEventType(IntEnum):
    E_STRETCH_PULLING = auto()  #/< 풀링 (마신완)
    E_STRETCH_HIT = auto()  #/< 히트 (서프라이즈 펀치)


# 비주얼 이펙트 Attach 타입
class EVEAttachType(IntEnum):
    VE_ATTACH_POS = 0  #/< 모델의 위치에 Attach
    VE_ATTACH_BONE = auto()  #/< 모델의 본에 Attach

#////////////////////////////////////////////////////////////////////////

@dataclass  # was a struct
class SEventAnim:
    self.fTime: "RwReal" = None
    self.eEventID: "EAnimEventType" = None

    def __init__(self, ANIM_EVENT_NONE_TIME):
        pass

# #if _IS_SERVER_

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
    self.bfAtomicList: "int" = None  #/< 알파가 적용될 아토믹들의 Index 플래그

# 칼라 체인지 이벤트
@dataclass  # was a struct
class SEventColorChange(SEventAnim):
    self.eType: "EColorChangeType" = None
    self.colorEdge: "RwRGBA" = None
    self.colorBody: "RwRGBA" = None
    self.colorAdd: "RwRGBA" = None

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


@dataclass  # was a struct
class SEventAnimEnd(SEventAnim):
    self.uiAnimKey: "RwUInt32" = None
    def __init__(self, uiAnimKey):
        eEventID = EVENT_ANIM_END



@dataclass  # was a struct
class SEventFootStep(SEventAnim):
    self.eFootStepType: "EFootStepType" = None
    self.eFootStepMobType: "EFootStepMobType" = None

    def __init__(self):
        eEventID = EVENT_ANIM_FOOT_STEP
        eFootStepType = FOOT_LEFT
        eFootStepMobType = FOOT_TYPE_NORMAL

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
    self.eSoundType: "int" = None  #/< Sound type(CHANNEL_GROUP_VOICE_SOUND or CHANNEL_GROUP_EFFECT_SOUND)
    self.bHitSoundEcho: "RwBool" = None  #/< Hit시 사운드가 Echo 적용될지 유무
    self.bCameraShake: "RwBool" = None  #/< Target Hit시 Camera Shake유무
    self.fCameraShakeFactor: "RwReal" = None  #/< 카메라 셰이크 팩터
    self.fCameraShakeMaxHeight: "RwReal" = None  #/< 카메라 셰이크 최대값 팩터
    self.chWordEffect = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]  #/< Target Hit시 나타날 Word Effect (ex. 파팍)

    self.uEffectTypeExtraData: "UEffectTypeExtraData" = None  #/< Effect Type에 따른 추가 데이터 Union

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
    self.eSrcBlend: "int" = None  #/< Src Blend State
    self.eDestBlend: "int" = None  #/< Dest Blend State
    self.colStartColor: "RwRGBA" = None  #/< 시작 Color값
    self.colEndColor: "RwRGBA" = None  #/< 끝 Color값


@dataclass  # was a struct
class SEventSound(SEventAnim):
    self.chSoundName = [None] * MAX_DEFAULT_NAME * 2  # was RwChar[MAX_DEFAULT_NAME * 2]  #/< Sound 파일명 (Sound 폴더및 경로명 포함)
    self.chSoundName2 = [None] * MAX_DEFAULT_NAME * 2  # was RwChar[MAX_DEFAULT_NAME * 2]  #/< Sound 파일명 (Sound 폴더및 경로명 포함)
    self.chSoundName3 = [None] * MAX_DEFAULT_NAME * 2  # was RwChar[MAX_DEFAULT_NAME * 2]  #/< Sound 파일명 (Sound 폴더및 경로명 포함)
    self.chSoundName4 = [None] * MAX_DEFAULT_NAME * 2  # was RwChar[MAX_DEFAULT_NAME * 2]  #/< Sound 파일명 (Sound 폴더및 경로명 포함)
    self.eSoundType: "int" = None  #/< Sound Type (CHANNEL_GROUP_VOICE_SOUND or CHANNEL_GROUP_EFFECT_SOUND)
    self.bLoop: "RwBool" = None  #/< Sound Loop 유무
    self.fSoundVolume: "RwReal" = None  #/< Sound Volume
    self.fSoundDist: "RwReal" = None  #/< 유효 거리
    self.fSoundDecayDist: "RwReal" = None  #/< 사운드 감쇠 거리
    self.fSoundPitchMin: "RwReal" = None  #/< 사운드 피치 최소값
    self.fSoundPitchMax: "RwReal" = None  #/< 사운드 피치 최대값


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

# #endif

# #endif
