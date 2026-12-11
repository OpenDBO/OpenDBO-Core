# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorData.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorData.h` (782 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlBehaviorBase.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 2. 13
# Abstract		: actor behavior data stuff
#
# Desc         :
#

# #ifndef __NTL_BEHAVIORDATA_H__  (preprocessor? i barely know her)
__NTL_BEHAVIORDATA_H__ = True

# shared
from NtlBattle import *  # noqa: F403 (it is fine)
from NtlSkill import *  # noqa: F403 (it is fine)

# PL
from NtlAnimEventData import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

SNtlEventSobMoveSync = object  # forward declaration (python: "what is a forward declaration")

#//////////////////////////////////////////////////////////////////////////////////////////////
# attack behavior stuff
#//////////////////////////////////////////////////////////////////////////////////////////////

#/////////////////////////////////////////////////////////////////////////////
# 공격

# 공격 성공의 형태.
NTL_ATTACK_RESULT_SUCCESS = 0 // 공격 성공
NTL_ATTACK_RESULT_BLOCK = 1 // 공격 방어
NTL_ATTACK_RESULT_DODGE = 2 // 공격 회피
NTL_ATTACK_RESULT_KNOCKDOWN = 3 // 공격 knockdown
NTL_ATTACK_RESULT_SLIDING = 4 // 공격 sliding ( NTL_ATTACK_RESULT_KNOCKDOWN | NTL_ATTACK_RESULT_BLOCK )
NTL_ATTACK_RESULT_HEALING = 5 // heading
NTL_ATTACK_RESULT_BUFF = 6 // heading
NTL_ATTACK_RESULT_STEAL = 7 // 공격한 대상의 체력을 뺏서온다. (이 플래그는 Projectile 전용 플래그다)
NTL_ATTACK_RESULT_IMMUNE = 8 //
NTL_ATTACK_RESULT_RESIST = 9 //


# behavior 형태
NTL_ATTACK_NORMAL = 0 // 일반적인 공격형태.
NTL_ATTACK_PUSH = 1 // push
NTL_ATTACK_KNOCKDOWN = 2 // knock down
NTL_ATTACK_SLIDING = 3 // sliding
NTL_ATTACK_TOSS_UP = 4 // 공중으로 띄우는 공격
NTL_ATTACK_TOSS_DOWN = 5 // 공중에서 아래로 내려 꽂는 공격.

# 물리적 공격 형태
NTL_ATTACK_PHYSIC_MELEE = 0 // 직접 공격.
NTL_ATTACK_PHYSIC_PROJECTILE = 1 // 발사체 공격.
NTL_ATTACK_PHYSIC_SPELL = 2 // 마법 공격

# 논리적 공격 형태
NTL_ATTACK_LOGIC_NORMAL = 0 // 일반 공격(기본으로 설정된 공격 방식)
NTL_ATTACK_LOGIC_SKILL = 1 // skill 공격

# attribute 공격 형태
NTL_ATTACK_ATTR_NORMAL = 0 // 일반 공격
NTL_ATTACK_ATTR_CRITICAL = 1 // critical 공격.


@dataclass  # was a struct
class SAttackDamageStuff:
    self.iDamage: "RwInt32" = None  #/< 일반 데미지

    # DD/DOT
    self.iAbsorbedDamage: "RwInt32" = None
    self.iReflectedDamage: "RwInt32" = None

    self.lpEpRecovered: "sDBO_LP_EP_RECOVERED" = None  # attacked target recover

    # 스틸 스킬
    self.LP_EP_STEAL_fLpDamage: "float" = None
    self.LP_EP_STEAL_fEpDamage: "float" = None
    self.LP_EP_STEAL_fAbsorbedDamage: "float" = None
    self.LP_EP_STEAL_fReflectedDamage: "float" = None
    self.LP_EP_STEAL_fLpGained: "float" = None
    self.LP_EP_STEAL_fEpGained: "float" = None

class _UAttackAttr:
    struct
        RwUInt32 bitResult : 4  # 공격 성공의 result.
        RwUInt32 bitPhysic : 2  # 물리적 공격 형태
        RwUInt32 bitBehavior : 4  # behavior 형태
        RwUInt32 bitLogic : 4  # 논리적 공격 형태
        RwUInt32 bitCritical : 1  # attribute 공격 형태
        RwUInt32 bitChainAttack : 1  # chain attack
        RwUInt32 bitHitSeq : 4  # hit sequence
        RwUInt32 bitPowerEffect : 1  # power effect
        RwUInt32 bitBlocking : 8  # blocking mode 종류.
        RwUInt32 bitReserved : 5
    self.uiFlags: "RwUInt32" = None


@dataclass  # was a struct
class SHitStuff:
    def DECLEAR_MEMORY_POOL(self, arg1, arg2): ...

    # public:  (we are all consenting adults here)

    self.uiAttr: "UAttackAttr" = None  # 공격의 모든 속성
    self.hAttackerSerialId: "SERIAL_HANDLE" = None  # attacker serial id
    self.hDefenderSerialId: "SERIAL_HANDLE" = None  # defender serial id
    self.sDamageStuff: "SAttackDamageStuff" = None  # damage stuff
    self.uiAttrLogicTblId: "RwUInt32" = None  # 무기 공격 : item id, skill 공격 : skill idRw
    self.uiProjectileBehaviorId: "RwUInt32" = None  # projectile이 존재하면 id를 setting 한다.
    self.byShotType: "RwUInt8" = None  # projectile  발사 위치(character, weapon, sub weapon)
    self.bySubWeaponShotFlag: "RwUInt8" = None  # projectile  발사 위치가 sub weapon일 경우.(character, weapon, sub weapon)
    self.fSpeed: "RwReal" = None  # projectile speed
    self.bLeftHand: "RwBool" = None  # left or right hand
    self.bCreateHitStuffEffect: "RwBool" = None  # Projectile or Target Effct or Word Effect를 생성할 것인가?
    self.chBoneName = [None] * NTL_MAX_BONE_NAME  # was RwChar[NTL_MAX_BONE_NAME]  # bone name
    self.chProjEffName = [None] * NTL_MAX_EFFECT_NAME  # was RwChar[NTL_MAX_EFFECT_NAME]  # projectile effect name

    self.chTargetEffName = [None] * NTL_MAX_EFFECT_NAME  # was RwChar[NTL_MAX_EFFECT_NAME]  # target effect name
    self.byTargetAttach: "RwUInt8" = None  # target에 attach할 것인가?
    self.fTargetLocHeight: "RwReal" = None  # target effect  터질 높이 값(persent이며, 1.0이 100%이다.)
    self.byTargetEffectDir: "RwUInt8" = None  # target effect 방향(character anim event 참조)
    self.chWordEffName = [None] * NTL_MAX_EFFECT_NAME  # was RwChar[NTL_MAX_EFFECT_NAME]  # target word effect name

    self.vPushDir: "RwV3d" = None  # push 방향.
    self.bCameraShake: "RwBool" = None  # 카메라 흔들기.
    self.fShakeFactor: "RwReal" = None  # 카메라 흔들기 팩터
    self.fShakeMaxHeight: "RwReal" = None  # 카메라 흔들기 최대치 팩터
    self.hSyncEventId: "SYNCEVENT_HANDLE" = None
    self.pProjExtData: "void" = None
    self.bHitSoundEcho: "RwBool" = None  # Hit Sound의 Echo 적용 유무

    self.operator = (const SHitStuff& stuff)
        uiAttr.uiFlags = stuff.uiAttr.uiFlags
        hAttackerSerialId = stuff.hAttackerSerialId
        hDefenderSerialId = stuff.hDefenderSerialId
        sDamageStuff = stuff.sDamageStuff
        uiAttrLogicTblId = stuff.uiAttrLogicTblId
        uiProjectileBehaviorId = stuff.uiProjectileBehaviorId
        byShotType = stuff.byShotType
        bySubWeaponShotFlag = stuff.bySubWeaponShotFlag
        fSpeed = stuff.fSpeed
        bLeftHand = stuff.bLeftHand
        bCreateHitStuffEffect = stuff.bCreateHitStuffEffect
        memcpy(chBoneName, stuff.chBoneName, NTL_MAX_BONE_NAME)
        memcpy(chProjEffName, stuff.chProjEffName, NTL_MAX_EFFECT_NAME)

        memcpy(chTargetEffName, stuff.chTargetEffName, NTL_MAX_EFFECT_NAME)
        byTargetAttach = stuff.byTargetAttach
        fTargetLocHeight = stuff.fTargetLocHeight
        byTargetEffectDir = 0
        memcpy(chWordEffName, stuff.chWordEffName, NTL_MAX_EFFECT_NAME)

        RwV3dAssignMacro(vPushDir, stuff.vPushDir)
        bCameraShake = stuff.bCameraShake
        fShakeFactor = stuff.fShakeFactor
        fShakeMaxHeight = stuff.fShakeMaxHeight
        hSyncEventId = INVALID_SYNCEVENT_ID
        pProjExtData = stuff.pProjExtData
        bHitSoundEcho = stuff.bHitSoundEcho

    def Reset(self) -> None:
        uiAttr.uiFlags = 0
        hAttackerSerialId = INVALID_SERIAL_ID
        hDefenderSerialId = INVALID_SERIAL_ID
        sDamageStuff.iDamage = 0
        sDamageStuff.iAbsorbedDamage = 0
        sDamageStuff.iReflectedDamage = 0
        sDamageStuff.lpEpRecovered.Reset()
        uiAttrLogicTblId = 0
        uiProjectileBehaviorId = 0
        byShotType = 0
        bySubWeaponShotFlag = 0
        fSpeed = 10.0
        bLeftHand = True
        bCreateHitStuffEffect = True
        chBoneName[0] = 0
        chProjEffName[0] = 0
        chTargetEffName[0] = 0
        byTargetAttach = False
        fTargetLocHeight = 0.7
        chWordEffName[0] = 0
        vPushDir.x = 0.0
        vPushDir.y = 0.0
        vPushDir.z = 0.0
        bCameraShake = False
        fShakeFactor = CAMERA_SHAKE_FACTOR
        fShakeMaxHeight = CAMERA_SHAKE_MAX_HEIGHT_FACTOR
        pProjExtData = None
        bHitSoundEcho = False


@dataclass  # was a struct
class SAttackStuff:
    self.uiType: "UAttackAttr" = None  # 공격의 모든 속성
    self.hAttackerSerialId: "SERIAL_HANDLE" = None  # attacker
    self.hDefenderSerialId: "SERIAL_HANDLE" = None  # defender
    self.byAttSeq: "RwUInt8" = None  # chain attack sequence
    self.sDamage: "SAttackDamageStuff" = None  # damage stuff
    self.uiAttrLogicTblId: "RwUInt32" = None  # 무기 공격 : item id, skill 공격 : skill id
    self.vPushDir: "RwV3d" = None
    self.bAnimSpeedApply: "RwBool" = None  # 공격 animation speed를 적용할 것인가?
    self.uiSyncEventId: "RwUInt32" = None
    self.vFinalLoc: "RwV3d" = None

    def Reset(self) -> None:
        uiType.uiFlags = 0
        hAttackerSerialId = INVALID_SERIAL_ID
        hDefenderSerialId = INVALID_SERIAL_ID
        byAttSeq = 0
        sDamage.iDamage = 0
        sDamage.iAbsorbedDamage = 0
        sDamage.iReflectedDamage = 0
        sDamage.lpEpRecovered.Reset()
        uiAttrLogicTblId = 0
        vPushDir.x = 0.0
        vPushDir.y = 0.0
        vPushDir.z = 0.0
        bAnimSpeedApply = False
        uiSyncEventId = INVALID_SYNCEVENT_ID
        vFinalLoc.x = 0.0
        vFinalLoc.y = 0.0
        vFinalLoc.z = 0.0

class CNtlAttackData:
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    class AnonymousEnum5662(IntEnum):
        MAX_ATTACK_STUFF = NTL_MAX_NUMBER_OF_SKILL_TARGET

    self.m_byAttCount: "RwUInt8" = None
    self.m_byAttLogic: "RwUInt8" = None
    self.m_sStuff = [None] * MAX_ATTACK_STUFF  # was SAttackStuff[MAX_ATTACK_STUFF]

    # public:  (we are all consenting adults here)

    def Reset(self) -> None:
        m_byAttCount = 0
        m_byAttLogic = NTL_ATTACK_LOGIC_NORMAL

    def SetAttackStuffCount(self, byAttCount) -> None:
        m_byAttCount = byAttCount

    def SetAttackStuffLogic(self, byLogic) -> None:
        m_byAttLogic = byLogic

    def GetAttackStuffCount(self) -> "RwInt32":
        return m_byAttCount

    def GetAttackStuffLogic(self) -> "RwUInt8":
        return m_byAttLogic

    def GetAttackStuff(self, iIdx) -> "SAttackStuff":
        if iIdx < 0 and iIdx >= MAX_ATTACK_STUFF:
            return None

        return &m_sStuff[iIdx]


#//////////////////////////////////////////////////////////////////////////////////////////////
# move behavior stuff
#//////////////////////////////////////////////////////////////////////////////////////////////

# move form
NTL_MOVEFORM_GROUND = 0
NTL_MOVEFORM_SWIMMING = 1
NTL_MOVEFORM_FLY = 2
NTL_MOVEFORM_SPLINE = 3
NTL_MOVEFORM_BUS = 4 // 버스 이동


# move target
NTL_MOVETARGET_NONE = 0
NTL_MOVETARGET_DIR = 1 // move keyboard (?)
NTL_MOVETARGET_LOC = 2 // move dest (?)
NTL_MOVETARGET_ACTOR = 3 // follow (?)
NTL_MOVETARGET_DASH = 4
NTL_MOVETARGET_DASH_ACTOR = 5 // dash by skill
NTL_MOVETARGET_AIR_DASH = 6 // air-jump dash

# move result
NTL_MOVE_RESULT_COLLISION = 0x01
NTL_MOVE_RESULT_FALLING = 0x02

# move behavior stuff
@dataclass  # was a struct
class SMoveStuff:
    self.byType: "RwUInt8" = None  # direction, location, actor
    self.byForm: "RwUInt8" = None  # ground, fly
    self.byFormFlag: "RwUInt8" = None  # Walking, running, swimming, etc.
    self.byMoveFlags: "RwUInt8" = None  # byMoveDirection
    self.vCurrLoc: "RwV3d" = None  # 이동 현재 위치.
    self.vDir: "RwV3d" = None  # dash일 경우 방향 vector로 사용된다.
    self.vDest: "RwV3d" = None  # mouse 및 dash 이동일 경우 최종 목적지.
    self.vSendDest: "RwV3d" = None  # Second shift destination (on bus)
    self.fFollowRange: "RwReal" = None  # follow range
    self.hFollowSerialId: "SERIAL_HANDLE" = None  # follow serial
    self.byPathNodeNum: "RwUInt8" = None  # path node number
    self.arrPathNode = [None] * DBO_MAX_NEXT_DEST_LOC_COUNT  # was RwV3d[DBO_MAX_NEXT_DEST_LOC_COUNT]
    self.byMoveResult: "RwUInt8" = None  # Results after moving.
    self.bSplineGroundCheck: "RwBool" = None
    self.bSplineRunMove: "RwBool" = None  # run 이동.
    self.chSpline = [None] * NTL_MAX_SPLINE_NAME  # was RwChar[NTL_MAX_SPLINE_NAME]

    def Reset(self) -> None:
        byType = NTL_MOVETARGET_NONE
        byForm = NTL_MOVEFORM_GROUND
        byFormFlag = NTL_MOVE_FLAG_WALK
        hFollowSerialId = INVALID_SERIAL_ID
        byMoveFlags = 0
        byPathNodeNum = 0
        byMoveResult = 0

#/ Move Sync 정보를 가지고 있는 구조체 (클라이언트에서만 사용한다)
@dataclass  # was a struct
class SMoveSyncStuff:
    list m_MoveSyncQ  #/< Move Sync 패킷 큐
    self.m_pMoveSyncCurr: "SNtlEventSobMoveSync" = None  #/< 현재 Move Sync값

    def __init__(self):
        m_pMoveSyncCurr = None

    def __del__(self): ...

    def Clear(self) -> None: ...
    def Next(self) -> "SNtlEventSobMoveSync": ...
    def Pop(self) -> "SNtlEventSobMoveSync": ...

class ECharJumpState(IntEnum):
    JUMPSTATE_NONE = auto()
    JUMPSTATE_START = auto()
    JUMPSTATE_LOOP = auto()
    JUMPSTATE_STAND_LANDING = auto()
    JUMPSTATE_MOVE_LANDING = auto()
    JUMPSTATE_WATER_LANDING = auto()
    JUMPSTATE_END = auto()


# jump behavior stuff
@dataclass  # was a struct
class SJumpStuff:
    self.vJumpDir: "RwV3d" = None
    self.eState: "ECharJumpState" = None

    def Reset(self) -> None:
        vJumpDir.x = 1.0
        vJumpDir.y = 0.0
        vJumpDir.z = 0.0
        eState = JUMPSTATE_NONE

# skill, item use bahavior stuff
@dataclass  # was a struct
class SSkillStuff:
    self.hTargetSerialId: "SERIAL_HANDLE" = None
    self.hSkillSerialId: "SERIAL_HANDLE" = None
    self.uiSkillTblId: "RwUInt32" = None
    self.bySlotIdx: "RwUInt8" = None
    self.byRpBonusType: "RwUInt8" = None
    self.fCurrCastingTime: "RwReal" = None
    self.fMaxCastingTime: "RwReal" = None
    self.vFinalLoc: "RwV3d" = None  # caster final location
    self.vFinalSubjectLoc: "RwV3d" = None  # target final location

    def Reset(self) -> None:
        hTargetSerialId = INVALID_SERIAL_ID
        hSkillSerialId = INVALID_SERIAL_ID
        uiSkillTblId = 0
        bySlotIdx = 0
        byRpBonusType = 0xff
        fCurrCastingTime = 0.0
        fMaxCastingTime = 0.0

        vFinalLoc.x = 0.0
        vFinalLoc.y = 0.0
        vFinalLoc.z = 0.0

        vFinalSubjectLoc.x = 0.0
        vFinalSubjectLoc.y = 0.0
        vFinalSubjectLoc.z = 0.0

@dataclass  # was a struct
class SHTBStuff:
    self.hAttackSerialId: "SERIAL_HANDLE" = None
    self.hTargetSerialId: "SERIAL_HANDLE" = None
    self.uiSkillTblId: "RwUInt32" = None
    self.bySlotIdx: "RwUInt8" = None
    self.byCurrStep: "RwUInt8" = None
    self.byStepCount: "RwUInt8" = None
    self.byResultCount: "RwUInt8" = None
    self.sResult = [None] * NTL_HTB_MAX_SKILL_COUNT_IN_SET  # was sHTBSKILL_RESULT[NTL_HTB_MAX_SKILL_COUNT_IN_SET]

    def Reset(self) -> None:
        hAttackSerialId = INVALID_SERIAL_ID
        hTargetSerialId = INVALID_SERIAL_ID
        uiSkillTblId = 0
        bySlotIdx = 0
        byCurrStep = 0
        byStepCount = 0
        byResultCount = 0

    def FindResult(self, byStep) -> "sHTBSKILL_RESULT":
        for i in range(0, byResultCount):
            if sResult[i].byStep == byStep:
                return &sResult[i]

        return None

#//////////////////////////////////////////////////////////////////////////////////////////////
# input control behavior stuff
#//////////////////////////////////////////////////////////////////////////////////////////////
@dataclass  # was a struct
class SCtrlStuffFalling:
    self.byMoveDirection: "RwUInt8" = None
    self.vFallingDir: "RwV3d" = None
    self.fSearchHeight: "RwReal" = None
    self.fSpeed: "RwReal" = None

@dataclass  # was a struct
class SCtrlStuffFollow:
    pass  # TODO(snake): port the rest of this


@dataclass  # was a struct
class SCtrlStuffRotate:
    self.fDeltaAngleY: "RwReal" = None

    self.bSetAngleX: "bool" = None
    self.fDeltaAngleX: "RwReal" = None


@dataclass  # was a struct
class SCtrlStuffPrivateShop:
    self.wchShopName = [None] * NTL_MAX_PRIVATESHOP_NAME  # was WCHAR[NTL_MAX_PRIVATESHOP_NAME]  # shop name.
    self.bShopOwnerEmpty: "RwBool" = None  # shop owner empty.
    self.byShopState: "RwUInt8" = None  # shop state.

@dataclass  # was a struct
class SCtrlStuffTeleport:
    self.byTeleportType: "RwUInt8" = None  # teleport type
    self.hTeleportNpc: "SERIAL_HANDLE" = None

@dataclass  # was a struct
class SCtrlStuffDirection:
    self.bAnimUse: "RwBool" = None
    self.bTimeLoop: "RwBool" = None
    self.fLoopTime: "RwReal" = None
    self.byDirectType: "RwUInt8" = None
    self.uiTblId: "RwUInt32" = None
    self.uiAnimId: "RwUInt32" = None

@dataclass  # was a struct
class SCtrlStuffOperate:
    self.hTargetSerialId: "RwUInt32" = None
    self.uiOperateTime: "RwUInt32" = None
    self.uiTblId: "RwUInt32" = None

#
# \brief 겜블 Npc에 대한 정보
@dataclass  # was a struct
class SCtrlStuffGamble:
    self.hGambleNpc: "SERIAL_HANDLE" = None

#/ 스턴 타입
@dataclass  # was a struct
class SCtrlStuffStun:
    self.byStunType: "BYTE" = None

# 버스 및 탈것에 대한 정보
@dataclass  # was a struct
class SCtrlStuffRide:
    self.hTargetSerialId: "RwUInt32" = None

#/ Pushing 상태 정보
@dataclass  # was a struct
class SCtrlStuffPushing:
    self.byAttackResult: "BYTE" = None
    self.wAttackResultValue: "WORD" = None
    self.vDestPos: "RwV3d" = None

# Vehicle에 대한 정보

class eVehicleEngineMessgeType(IntEnum):
    VEHICLE_READY = auto()
    VEHICLE_ENGINE_ASK_REG_FROM_BAG = auto()
    VEHICLE_ENGINE_REG_FUEL = auto()
    VEHICLE_ENGINE_UNREG_FUEL = auto()
    VEHICLE_ENGINE_UPDATE_FUEL = auto()
    VEHICLE_ENGINE_START = auto()
    VEHICLE_ENGINE_STOP = auto()
    VEHICLE_ENGINE_END = auto()

    VEHICLE_ENGINE_FAIL_REQUEST_STOP = auto()

@dataclass  # was a struct
class SCtrlStuffVehicle:
    self.bCreateUpdate: "RwBool" = None
    self.bRideOn: "RwBool" = None
    self.bEngineOn: "RwBool" = None
    self.vSpawnPos: "RwV3d" = None
    self.hVehicleItem: "SERIAL_HANDLE" = None
    self.idxVehicleItem: "TBLIDX" = None

class UCtrlStuffExtra:
    self.sFalling: "SCtrlStuffFalling" = None
    self.sFollow: "SCtrlStuffFollow" = None
    self.sRotate: "SCtrlStuffRotate" = None
    self.sPrivateShop: "SCtrlStuffPrivateShop" = None
    self.sTeleport: "SCtrlStuffTeleport" = None
    self.sDirection: "SCtrlStuffDirection" = None
    self.sOperate: "SCtrlStuffOperate" = None
    self.sGamble: "SCtrlStuffGamble" = None
    self.sStun: "SCtrlStuffStun" = None
    self.sPushing: "SCtrlStuffPushing" = None

@dataclass  # was a struct
class SCtrlStuff:
    self.fTime: "RwReal" = None
    self.hTargetSerialId: "SERIAL_HANDLE" = None  # attack serial.
    self.fFollowRange: "RwReal" = None

    self.uExtra: "UCtrlStuffExtra" = None
    self.sRide: "SCtrlStuffRide" = None
    self.sVehicle: "SCtrlStuffVehicle" = None

    def Reset(self) -> None:
        fTime = 0.0
        hTargetSerialId = INVALID_SERIAL_ID
        sRide.hTargetSerialId = INVALID_SERIAL_ID

#//////////////////////////////////////////////////////////////////////////////////////////////
# time sequence
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlTimeSequence:
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def SetTime(self, fTime) -> None:
        m_fTime = fTime
    def GetTime(self) -> "RwReal":
        return m_fTime

    def Add(self, pSeq) -> None: ...
    def Remove(self, pSeq) -> None: ...

    def SetPrev(self, pSeq) -> None: ...
    def GetPrev(self) -> "CNtlTimeSequence": ...

    def SetNext(self, pSeq) -> None: ...
    def GetNext(self) -> "CNtlTimeSequence": ...

    def GetData(self, fTime) -> None:
        return None
    def GetDeltaData(self, fPrevTime, fCurrTime) -> None:
        return None

    # protected:  (we are all consenting adults here)
    self.m_pPrev: "CNtlTimeSequence" = None
    self.m_pNext: "CNtlTimeSequence" = None
    self.m_fTime: "RwReal" = None


class CNtlDistTimeSequence(CNtlTimeSequence):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    self.m_fDist: "RwReal" = None

    self.m_fCurrDist: "RwReal" = None
    self.m_fOldDist: "RwReal" = None
    self.m_fDeltaDist: "RwReal" = None
    self.m_bCalcOld: "RwBool" = None
    self.m_iOldTimeNode: "RwInt32" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def SetDistance(self, fDist) -> None: ...
    def GetDistance(self) -> "RwReal": ...

    def RecursiveData(self, fTime) -> "RwReal": ...
    def RecursiveDeltaData(self, fOldTime, fCurrTime) -> "RwReal": ...

    def GetData(self, fTime) -> None: ...
    def GetDeltaData(self, fOldTime, fCurrTime) -> None: ...



class CNtl2DTimeSequence(CNtlTimeSequence):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    @dataclass  # was a struct
    class _S2DDist:
        self.fX: "RwReal" = None
        self.fY: "RwReal" = None

    # private:  (we are all consenting adults here)
    self.m_sDist: "S2DDist" = None
    self.m_sCurrDist: "S2DDist" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def SetDistance(self, fDistX, fDistY) -> None: ...
    def GetDistance(self) -> "S2DDist": ...

    def RecursiveData(self, fTime) -> "S2DDist": ...

    def GetData(self, fTime) -> None: ...

# 3차원 좌표계의 Time Sequence 클래스 (by agebreak)
class CNtl3DTimeSequence(CNtlTimeSequence):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2): ...

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetData(self, fTime) -> None: ...
    def GetHaveData(self) -> "RwV3d":
        return m_vData
    def SetData(self, vData) -> None:
        m_vData = vData

    # protected:  (we are all consenting adults here)
    def RecursiveData(self, fTime) -> "RwV3d": ...

    # protected:  (we are all consenting adults here)
    self.m_vData: "RwV3d" = None  #/< 현재 시퀀스의 데이터

    self.m_svCurrData: "RwV3d" = None  #/< 포인터형 반환을 위해서 가지고 있어야하는 정적 데이터


#//////////////////////////////////////////////////////////////////////////////////////////////
# behavior data class
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlBeCharData:
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    self.m_sCtrlStuff: "SCtrlStuff" = None
    self.m_sMoveStuff: "SMoveStuff" = None
    self.m_sMoveSyncStuff: "SMoveSyncStuff" = None  #/< Move Sync 정보를 담고 있는 구조체
    self.m_sJumpStuff: "SJumpStuff" = None
    self.m_sHitStuff: "SHitStuff" = None
    self.m_sSkillStuff: "SSkillStuff" = None
    self.m_sHTBStuff: "SHTBStuff" = None
    self.m_AttData: "CNtlAttackData" = None
    self.m_byAirUpDown: "RwUInt8" = None  # tw: fly up/down key held (eAVATAR_AIR_UPDOWN), the air move tilts the flight with it

    # public:  (we are all consenting adults here)

    def __init__(self):
        m_sCtrlStuff.Reset()
        m_sMoveStuff.Reset()
        m_sJumpStuff.Reset()  # an uninitialized jump state refused item use (vehicle)
        m_sHitStuff.Reset()
        m_sSkillStuff.Reset()
        m_sHTBStuff.Reset()
        m_byAirUpDown = 0

    def GetCtrlStuff(self) -> "SCtrlStuff":
        return &m_sCtrlStuff
    def GetMoveStuff(self) -> "SMoveStuff":
        return &m_sMoveStuff
    def GetMoveSyncStuff(self) -> "SMoveSyncStuff":  # no longer used
        return &m_sMoveSyncStuff
    def GetJumpStuff(self) -> "SJumpStuff":
        return &m_sJumpStuff
    def GetHitStuff(self) -> "SHitStuff":
        return &m_sHitStuff
    def GetSkillStuff(self) -> "SSkillStuff":
        return &m_sSkillStuff
    def GetHTBStuff(self) -> "SHTBStuff":
        return &m_sHTBStuff

    def GetAttackData(self) -> "CNtlAttackData":
        return &m_AttData

    def GetAirUpDown(self) -> "RwUInt8":
        return m_byAirUpDown
    def SetAirUpDown(self, byAirUpDown) -> None:
        m_byAirUpDown = byAirUpDown





#//////////////////////////////////////////////////////////////////////////////////////////////
# behavior logic function
#//////////////////////////////////////////////////////////////////////////////////////////////

CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")

# actor 좌표 보정에 관한 함수.
def Behavior_AdjustPositionJumping(pActor, pTarLoc) -> None: ...



# #endif
