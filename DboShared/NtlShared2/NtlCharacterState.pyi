# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlCharacterState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlCharacterState.h` (462 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlCharacterState.h
#
#	Begin		:	2006-03-31
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlBitFlag import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)
from NtlSkill import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)
from NtlMovement import *  # noqa: F403 (it is fine)



#-----------------------------------------------------------------------------------
# Character State
#-----------------------------------------------------------------------------------
class eCHARSTATE(IntEnum):
    CHARSTATE_SPAWNING = auto()  # Spawn (character when created)
    CHARSTATE_DESPAWNING = auto()  # Despawn (character when deleted)
    CHARSTATE_STANDING = auto()  # STANDING
    CHARSTATE_SITTING = auto()  # SITTING
    CHARSTATE_FAINTING = auto()  # DIE/DEAD
    CHARSTATE_CAMPING = auto()  # IDLE/AFK
    CHARSTATE_LEAVING = auto()  # LEAVING

    CHARSTATE_MOVING = auto()  # Typical fields move (RUNNING, WALKING, JUMPING, including DASHING & FLYING)
    CHARSTATE_DESTMOVE = auto()  # MOVE TO DESTINATION
    CHARSTATE_FOLLOWING = auto()  # FOLLOWING
    CHARSTATE_FALLING = auto()  # FALLING
    CHARSTATE_DASH_PASSIVE = auto()  # Passive dash
    CHARSTATE_TELEPORTING = auto()  # Of teleportation (a character such as moving to Antwerp)
    CHARSTATE_SLIDING = auto()  # SLIDING
    CHARSTATE_KNOCKDOWN = auto()  # KNOCK DOWN

    CHARSTATE_FOCUSING = auto()  # Concentrated state (RP bonus use during the early stages)
    CHARSTATE_CASTING = auto()  # Of casting
    CHARSTATE_SKILL_AFFECTING = auto()  # Application of the skills
    CHARSTATE_KEEPING_EFFECT = auto()  # Skill / item effect keeping state
    CHARSTATE_CASTING_ITEM = auto()  # Cast of items

    CHARSTATE_STUNNED = auto()  # Stun
    CHARSTATE_SLEEPING = auto()  # Sleeping
    CHARSTATE_PARALYZED = auto()  # Paralyzed

    CHARSTATE_HTB = auto()  # HTB를 실행하고 있음
    CHARSTATE_SANDBAG = auto()  # HTB를 당하고 있음
    CHARSTATE_CHARGING = auto()  # CHARGING RP
    CHARSTATE_GUARD = auto()  # Guard mode

    CHARSTATE_PRIVATESHOP = auto()  # PRIVATE SHOP
    CHARSTATE_DIRECT_PLAY = auto()  # Directed character state
    CHARSTATE_OPERATING = auto()  # Object action state
    CHARSTATE_RIDEON = auto()  # USED FOR THE BUS SYSTEM
    CHARSTATE_TURNING = auto()  # TURNING CHARACTER (VEHICLE)

    CHARSTATE_AIR_JUMP = auto()  #START FLYING INTO AIR
    CHARSTATE_AIR_DASH_ACCEL = auto()  #FLYING ACCEL

    CHARSTATE_COUNT = auto()
    INVALID_CHARSTATE = 0xFF




#-----------------------------------------------------------------------------------
# Aspect ( 캐릭터 특이 상태 : 변신등 )중복불가 개념
#-----------------------------------------------------------------------------------
class eASPECTSTATE(IntEnum):
    ASPECTSTATE_SUPER_SAIYAN = auto()  # 수퍼 사이어인
    ASPECTSTATE_PURE_MAJIN = auto()  # 순수 마인
    ASPECTSTATE_GREAT_NAMEK = auto()  # 그레이트 나메크인
    ASPECTSTATE_KAIOKEN = auto()  # 계왕권
    ASPECTSTATE_SPINNING_ATTACK = auto()  # 회전 공격
    ASPECTSTATE_VEHICLE = auto()  # 탈 것
    ASPECTSTATE_ROLLING_ATTACK = auto()

    ASPECTSTATE_COUNT = auto()
    ASPECTSTATE_INVALID = 0xFF


#-----------------------------------------------------------------------------------
# Condition, 중복가능 개념
#-----------------------------------------------------------------------------------
class eCHARCONDITION(IntEnum):
    CHARCOND_INVISIBLE = auto()  # Invisible 1
    CHARCOND_HIDING_KI = auto()  # Hide url 2
    CHARCOND_INVINCIBLE = auto()  # invincibility 4
    CHARCOND_TAUNT = auto()  # Fixed target 8
    CHARCOND_ATTACK_DISALLOW = auto()  # No attack 16
    CHARCOND_TRANSPARENT = auto()  # Transparent (for GM) 32
    CHARCOND_CANT_BE_TARGETTED = auto()  # No target 64
    CHARCOND_DIRECT_PLAY = auto()  # Director of the (PC: when directing the client, NPC or MOB: necessary when the production server) 128

    CHARCOND_BLEEDING = auto()  # Bleeding 256
    CHARCOND_POISON = auto()  # Poisoned 512
    CHARCOND_STOMACHACHE = auto()  # Stomache 1024
    CHARCOND_BURN = auto()  # Burning 2048
    CHARCOND_CONFUSED = auto()  # Confused 4096
    CHARCOND_TERROR = auto()  # Terror 8192
    CHARCOND_BARRIER = auto()  # Neutralize damage 16.384
    CHARCOND_DAMAGE_REFLECTION = auto()  # Damage reflected 32.768

    CHARCOND_AFTEREFFECT = auto()  # Transforming aftermath 65.536
    CHARCOND_CHARGING_BLOCKED = auto()  # No group gathering 131.072
    CHARCOND_FAKE_DEATH = auto()  # Feign Death 262.144
    CHARCOND_NULLIFIED_DAMAGE = auto()  # Damage to invalidate the 524.288

    CHARCOND_CLICK_DISABLE = auto()  # Click prohibited characters 1.048.576
    CHARCOND_CLIENT_UI_DISABLE = auto()  # Characters associated ui output prohibition on the client side (menus, etc.) 2.097.152

    CHARCOND_TAIYOU_KEN = auto()  # 4.194.304	//white screen on target
    CHARCOND_BATTLE_INABILITY = auto()  # 8.388.608
    CHARCOND_SKILL_INABILITY = auto()  # 16.777.216
    CHARCOND_REVIVAL_AFTEREFFECT = auto()  # revival sequelae 33.554.432
    CHARCOND_LP_AUTO_RECOVER = auto()  # 67.108.864
    CHARCOND_EP_AUTO_RECOVER = auto()  # 134.217.728
    CHARCOND_RABIES = auto()  # 268.435.456
    CHARCOND_DRUNK = auto()  # 536.870.912
    CHARCOND_EXCITATION_MALE = auto()  # 1.073.741.824
    CHARCOND_EXCITATION_FEMALE = auto()  # 2.147.483.648

    CHARCONDITION_COUNT = auto()
    INVALID_CHARCONDITION = 0xFF

    CHARCOND_FIRST = CHARCOND_INVISIBLE
    CHARCOND_LAST = CHARCONDITION_COUNT - 1

class eCHARCONDITION_FLAG(IntEnum):
    CHARCOND_FLAG_INVISIBLE = (0x01 << CHARCOND_INVISIBLE)
    CHARCOND_FLAG_HIDING_KI = (0x01 << CHARCOND_HIDING_KI)
    CHARCOND_FLAG_INVINCIBLE = (0x01 << CHARCOND_INVINCIBLE)
    CHARCOND_FLAG_TAUNT = (0x01 << CHARCOND_TAUNT)
    CHARCOND_FLAG_ATTACK_DISALLOW = (0x01 << CHARCOND_ATTACK_DISALLOW)
    CHARCOND_FLAG_TRANSPARENT = (0x01 << CHARCOND_TRANSPARENT)
    CHARCOND_FLAG_CANT_BE_TARGETTED = (0x01 << CHARCOND_CANT_BE_TARGETTED)
    CHARCOND_FLAG_DIRECT_PLAY = (0x01 << CHARCOND_DIRECT_PLAY)

    CHARCOND_FLAG_BLEEDING = (0x01 << CHARCOND_BLEEDING)
    CHARCOND_FLAG_POISON = (0x01 << CHARCOND_POISON)
    CHARCOND_FLAG_STOMACHACHE = (0x01 << CHARCOND_STOMACHACHE)
    CHARCOND_FLAG_BURN = (0x01 << CHARCOND_BURN)
    CHARCOND_FLAG_CONFUSED = (0x01 << CHARCOND_CONFUSED)
    CHARCOND_FLAG_TERROR = (0x01 << CHARCOND_TERROR)
    CHARCOND_FLAG_BARRIER = (0x01 << CHARCOND_BARRIER)
    CHARCOND_FLAG_DAMAGE_REFLECTION = (0x01 << CHARCOND_DAMAGE_REFLECTION)

    CHARCOND_FLAG_AFTEREFFECT = (0x01 << CHARCOND_AFTEREFFECT)
    CHARCOND_FLAG_CHARGING_BLOCKED = (0x01 << CHARCOND_CHARGING_BLOCKED)
    CHARCOND_FLAG_FAKE_DEATH = (0x01 << CHARCOND_FAKE_DEATH)
    CHARCOND_FLAG_NULLIFIED_DAMAGE = (0x01 << CHARCOND_NULLIFIED_DAMAGE)

    CHARCOND_FLAG_CLICK_DISABLE = (0x01 << CHARCOND_CLICK_DISABLE)
    CHARCOND_FLAG_CLIENT_UI_DISABLE = (0x01 << CHARCOND_CLIENT_UI_DISABLE)

    CHARCOND_FLAG_TAIYOU_KEN = (0x01 << CHARCOND_TAIYOU_KEN)
    CHARCOND_FLAG_BATTLE_INABILITY = (0x01 << CHARCOND_BATTLE_INABILITY)
    CHARCOND_FLAG_SKILL_INABILITY = (0x01 << CHARCOND_SKILL_INABILITY)
    CHARCOND_FLAG_REVIVAL_AFTEREFFECT = (0x01 << CHARCOND_REVIVAL_AFTEREFFECT)
    CHARCOND_FLAG_LP_AUTO_RECOVER = (0x01 << CHARCOND_LP_AUTO_RECOVER)
    CHARCOND_FLAG_EP_AUTO_RECOVER = (0x01 << CHARCOND_EP_AUTO_RECOVER)
    CHARCOND_FLAG_RABIES = (0x01 << CHARCOND_RABIES)
    CHARCOND_FLAG_DRUNK = (0x01 << CHARCOND_DRUNK)
    CHARCOND_FLAG_EXCITATION_MALE = (0x01 << CHARCOND_EXCITATION_MALE)
    CHARCOND_FLAG_EXCITATION_FEMALE = (0x01 << CHARCOND_EXCITATION_FEMALE)



#-----------------------------------------------------------------------------------
# Condition Flag, Redundancy concept is possible
#-----------------------------------------------------------------------------------
class eCHARLEAVING_TYPE(IntEnum):
    CHARLEAVING_DISCONNECT = auto()  # 접속이 끈어짐
    CHARLEAVING_SERVER_CHANGE = auto()  # 다른 게임 서버로의 이동
    CHARLEAVING_CHANNEL_CHANGE = auto()  # 다른 게임 채널로의 이동
    CHARLEAVING_CHARACTER_EXIT = auto()  # 캐릭터 종료 : Lobby로 이동
    CHARLEAVING_GAME_EXIT = auto()  # ACCOUNT 종료 : 게임 종료
    CHARLEAVING_GAME_KICK = auto()  # 시스템에 의한 종료(KICK 등)

    INVALID_CHARLEAVING = INVALID_BYTE


#-----------------------------------------------------------------------------------
# AIR(FLY) STATE
#-----------------------------------------------------------------------------------
class eAIR_STATE(IntEnum):  # int is the MSVC default; spelled out so NtlSkill.h can forward-declare it
    AIR_STATE_OFF = auto()
    AIR_STATE_ON = auto()

#-----------------------------------------------------------------------------------
# status related functions
#-----------------------------------------------------------------------------------
def NtlGetCharStateString(byStateID) -> "char": ...

def NtlGetAspectStateString(byStateID) -> "char": ...

def NtlGetConditionStateString(byStateID) -> "char": ...

#-----------------------------------------------------------------------------------
# 상태 관련 구조체
#-----------------------------------------------------------------------------------
# #pragma pack(1)

#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_SPAWNING:
    self.byTeleportType: "BYTE" = None  # eTELEPORT_TYPE

    bool bSpawnDirection : 1  #if this is true, then it shows spawn effect
    bool bIsFaint : 1
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_DESPAWNING:
    self.byTeleportType: "BYTE" = None  # eTELEPORT_TYPE
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_STANDING:
    pass  # TODO(snake): port the rest of this
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_SITTING:
    pass  # TODO(snake): port the rest of this
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_FAINTING:
    self.byReason: "BYTE" = None  # eFAINT_REASON
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_CAMPING:
    pass  # TODO(snake): port the rest of this
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_LEAVING:
    self.byLeavingType: "BYTE" = None  #eCHARLEAVING_TYPE
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_MOVING:
    self.byMoveFlag: "BYTE" = None
    self.byMoveDirection: "BYTE" = None
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_DESTMOVE:
    self.byMoveFlag: "BYTE" = None
    self.bHaveSecondDestLoc: "bool" = None
    self.vSecondDestLoc: "sVECTOR3" = None  # Move destination when the destination following coordinates
    self.actionPatternIndex: "BYTE" = None  #new
    self.byDestLocCount: "BYTE" = None
    self.avDestLoc = [None] * DBO_MAX_NEXT_DEST_LOC_COUNT  # was sVECTOR3[DBO_MAX_NEXT_DEST_LOC_COUNT]
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_FOLLOWING:
    self.hTarget: "HOBJECT" = None  # 타겟 따라가기일때 따라갈 타겟 핸들
    self.fDistance: "float" = None  # 타겟 앞에서 멈출 거리
    self.byMovementReason: "BYTE" = None  # 공격 or 스킬사용 등의 FOLLOW의 이유를 설정
    self.byMoveFlag: "BYTE" = None  #new
    self.vDestLoc: "sVECTOR3" = None  #new
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_FALLING:
    self.byMoveDirection: "BYTE" = None
    self.byMoveFlag: "BYTE" = None
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_DASH_PASSIVE:
    self.byMoveDirection: "BYTE" = None  # NTL_MOVE_DASH_F, NTL_MOVE_DASH_B and so on
    self.vDestLoc: "sVECTOR3" = None
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_TELEPORTING:
    self.byTeleportType: "BYTE" = None
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_SLIDING:
    self.vShift: "sVECTOR3" = None
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_KNOCKDOWN:
    self.vShift: "sVECTOR3" = None
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_FOCUSING:
    pass  # TODO(snake): port the rest of this
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_CASTING:
    self.skillId: "TBLIDX" = None
    self.hTarget: "HOBJECT" = None
    self.dwCastingTime: "DWORD" = None
    self.dwCastingTimeRemaining: "DWORD" = None
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_SKILL_AFFECTING:
    self.skillId: "TBLIDX" = None
    self.hTarget: "HOBJECT" = None
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_KEEPING_EFFECT:
    self.skillId: "TBLIDX" = None
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_CASTING_ITEM:
    self.itemTblidx: "TBLIDX" = None
    self.hTarget: "HOBJECT" = None
    self.dwCastingTime: "DWORD" = None
    self.dwCastingTimeRemaining: "DWORD" = None
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_STUNNED:
    self.byStunType: "BYTE" = None  # eDBO_STUN_TYPE
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_SLEEPING:
    pass  # TODO(snake): port the rest of this
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_PARALYZED:
    pass  # TODO(snake): port the rest of this
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_HTB:
    self.HTBId: "TBLIDX" = None  # HTB skill ID
    self.hTarget: "HOBJECT" = None  # HTB target handle
    self.byStepCount: "BYTE" = None  # HTB number of steps
    self.byCurStep: "BYTE" = None  # The current step
    self.byResultCount: "BYTE" = None  # HTB Skill number of results
    self.bIsSuccess: "bool" = None  #new
    self.aHTBSkillResult = [None] * NTL_HTB_MAX_SKILL_COUNT_IN_SET  # was sHTBSKILL_RESULT[NTL_HTB_MAX_SKILL_COUNT_IN_SET]  # HTB Skill results
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_SANDBAG:
    pass  # TODO(snake): port the rest of this

#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_CHARGING:
    pass  # TODO(snake): port the rest of this
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_GUARD:
    pass  # TODO(snake): port the rest of this

#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_PRIVATESHOP:
    self.sSummaryPrivateShopData: "sSUMMARY_PRIVATESHOP_SHOP_DATA" = None
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_DIRECT_PLAY:
    self.byDirectPlayType: "BYTE" = None  # 연출 타입 ( eDIRECT_PLAY_TYPE )
    self.directTblidx: "TBLIDX" = None  # production TBLIDX
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_OPERATING:
    self.hTargetObject: "HOBJECT" = None  # Handle of the target object
    self.dwOperateTime: "DWORD" = None  # Operating time
    self.directTblidx: "TBLIDX" = None  # production TBLIDX
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_RIDEON:
    self.hTarget: "HOBJECT" = None  # 타겟 핸들
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_TURNING:
    self.directTblidx: "TBLIDX" = None  # Production TBLIDX
    self.vDestDir: "sVECTOR3" = None
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_AIRJUMPING:
    self.byMoveDirection: "BYTE" = None
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sCHARSTATE_AIRACCEL:
    self.byMoveFlag: "BYTE" = None
    self.byMoveDirection: "BYTE" = None
#-----------------------------------------------------------------------------------

#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sASPECTSTATE_SUPER_SAIYAN:
    self.bySourceGrade: "BYTE" = None
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sASPECTSTATE_PURE_MAJIN:
    self.bySourceGrade: "BYTE" = None
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sASPECTSTATE_GREAT_NAMEK:
    self.bySourceGrade: "BYTE" = None
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sASPECTSTATE_KAIOKEN:
    self.bySourceGrade: "BYTE" = None
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sASPECTSTATE_SPINNING_ATTACK:
    pass  # TODO(snake): port the rest of this
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sASPECTSTATE_VEHICLE:
    self.idVehicleTblidx: "TBLIDX" = None
    self.idVehicleItemHandle: "HOBJECT" = None
    self.bIsEngineOn: "bool" = None
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sASPECTSTATE_ROLLING_ATTACK:
    pass  # TODO(snake): port the rest of this

#-----------------------------------------------------------------------------------
# #pragma pack()
