# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlObject.h` (321 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlObject.h
#
#	Begin		:	2006-04-07
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlCharacter import *  # noqa: F403 (it is fine)
from NtlQuest import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
class EEntityTypes(IntEnum):
    ENTITY_CHARACTER = auto()  #PC, MOB, NPC, PET
    ENTITY_ITEM = auto()
    ENTITY_OBJECT = auto()

    INVALID_ENTITYTYPE = 0xFF

class eOBJTYPE(IntEnum):
    OBJTYPE_PC = auto()  # PC
    OBJTYPE_NPC = auto()  # NPC
    OBJTYPE_MOB = auto()  # MOB
    OBJTYPE_SUMMON_PET = auto()  # Summoned pet <skill>
    OBJTYPE_ITEM_PET = auto()  # Summoned pet <item>
    OBJTYPE_DROPMONEY = auto()  # Money fell to the ground
    OBJTYPE_DROPITEM = auto()  # Items dropped on the ground
    OBJTYPE_TOBJECT = auto()  # trigger object
    OBJTYPE_DYNAMIC = auto()  # dynamic created object
    OBJTYPE_ITEM = auto()  # ITEM TYPE is not generated in the field. (Has character only)

    MAX_OBJTYPE = auto()
    MAX_SPAWNOBJTYPE = OBJTYPE_DYNAMIC  # 필드에 생성되는 오브젝트 타입의 MAX
    INVALID_OBJTYPE = 0xFF

    OBJTYPE_FIRST = OBJTYPE_PC
    OBJTYPE_LAST = MAX_OBJTYPE - 1


# Object를 생성한 source
class eDBO_OBJECT_SOURCE(IntEnum):
    DBO_OBJECT_SOURCE_SKILL = 0  # 스킬에 의해 생긴 object
    DBO_OBJECT_SOURCE_ITEM = auto()  # 아이템에 의해 생긴 object

    DBO_OBJECT_SOURCE_UNKNOWN = 0xFF

    DBO_OBJECT_SOURCE_FIRST = DBO_OBJECT_SOURCE_SKILL
    DBO_OBJECT_SOURCE_LAST = DBO_OBJECT_SOURCE_ITEM


# Trigger object의 기능
class eDBO_TRIGGER_OBJECT_FUNC(IntEnum):
    eDBO_TRIGGER_OBJECT_FUNC_SELECTION = 0x1
    eDBO_TRIGGER_OBJECT_FUNC_PORTAL = 0x2
    eDBO_TRIGGER_OBJECT_FUNC_BIND = 0x4
    eDBO_TRIGGER_OBJECT_FUNC_SCOUTER = 0x8
    eDBO_TRIGGER_OBJECT_FUNC_RANK_BATTLE = 0x10
    eDBO_TRIGGER_OBJECT_FUNC_NORMAL_DRAGONBALL = 0x20
    eDBO_TRIGGER_OBJECT_FUNC_RAID_DRAGONBALL = 0x40
    eDBO_TRIGGER_OBJECT_FUNC_MAIL_BOX = 0x80
    eDBO_TRIGGER_OBJECT_FUNC_TIME_MACHINE = 0x100
    eDBO_TRIGGER_OBJECT_FUNC_NAMEKAN_SIGN = 0x200
    eDBO_TRIGGER_OBJECT_FUNC_PARTY_INSTANCE_DUNGEON = 0x400
    eDBO_TRIGGER_OBJECT_FUNC_TIME_LEAP_QUEST = 0x800
    eDBO_TRIGGER_OBJECT_FUNC_HOIPOIMIX = 0x1000
    eDBO_TRIGGER_OBJECT_FUNC_DOJO_WAREHOUSE = 0x2000
    eDBO_TRIGGER_OBJECT_FUNC_DOJO_SEAL = 0x4000
    eDBO_TRIGGER_OBJECT_FUNC_AUCTION_HOUSE = 0x8000

# Dynamic Object의 state
class eDYNAMIC_OBJECT_STATE(IntEnum):
    eDYNAMIC_OBJECT_STATE_SPAWN = auto()
    eDYNAMIC_OBJECT_STATE_IDLE = auto()
    eDYNAMIC_OBJECT_STATE_DESPAWN = auto()

    eDYNAMIC_OBJECT_STATE_NUMS = auto()
    eDYNAMIC_OBJECT_STATE_INVALID = 0xFF

# Dynamic object function
class eDYNAMIC_OBJECT_FUNCTION(IntEnum):
    eDYNAMIC_OBJECT_FUNCTION_HOIPOIMIX = 0x1

    eDYNAMIC_OBJECT_FUNCTION_NUMS = auto()
    eDYNAMIC_OBJECT_FUNCTION_INVALID = 0xFF

# Dynamic Object의 기능
class eDBO_DYNAMIC_OBJECT_TYPE(IntEnum):
    eDBO_DYNAMIC_OBJECT_TYPE_HOIPOI_MIX_MACHINE = 1  # 호이포이 믹스 렌탈 머신
    eDBO_DYNAMIC_OBJECT_TYPE_CAPSULE_HOUSE = auto()  # 호이포이 믹스 캐쉬 머신

    eDBO_DYNAMIC_OBJECT_TYPE_NONE = 0xFF

# Dynamic object substate
class eDYNAMIC_OBJECT_SUBSTATE(IntEnum):
    eDYNAMIC_OBJECT_SUBSTATE_ALL_SHOW = auto()
    eDYNAMIC_OBJECT_SUBSTATE_ONLY_SPAWN_AVATAR_SHOW = auto()
    eDYNAMIC_OBJECT_SUBSTATE_ENEMY_HIDE = auto()

    eDYNAMIC_OBJECT_SUBSTATE_NUMS = auto()
    eDYNAMIC_OBJECT_SUBSTATE_INVALID = 0xFF

# Dynamic object substate
class eDYNAMIC_OBJECT_HOIPOI_MACHINE_TYPE(IntEnum):
    eDYNAMIC_OBJECT_HOIPOI_MACHINE_TYPE_NORMAL = 1
    eDYNAMIC_OBJECT_HOIPOI_MACHINE_TYPE_RENTAL = auto()
    eDYNAMIC_OBJECT_HOIPOI_MACHINE_TYPE_NETP = auto()
    eDYNAMIC_OBJECT_HOIPOI_MACHINE_TYPE_CASH = auto()

    eDYNAMIC_OBJECT_HOIPOI_MACHINE_TYPE_NONE = 0xFF


class eIMMORTAL_MODE(IntEnum):
    eIMMORTAL_MODE_OFF = 0x0
    eIMMORTAL_MODE_NORMAL = 0x1
    eIMMORTAL_MODE_AUTO_REGEN = 0x2
    eIMMORTAL_MODE_INVALID = 0xFF

class eRELATION_TYPE(IntEnum):
    RELATION_TYPE_ALLIENCE = 0x0
    RELATION_TYPE_ENEMY = 0x1
    RELATION_TYPE_OTHER = 0x2
    MAX_RELATION_TYPE_COUNT = 0x3
    INVALID_RELATION_TYPE = 0xFF

#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
MAX_PC = 3000  # 전체 PC 수

MAX_NPC = 4000  # 전체 NPC 수

MAX_MOB = 100000  # 전체 MOB 수

MAX_SUMMON_PET = MAX_PC  # 전체 Summon Pet 수

MAX_ITEM_PET = MAX_PC  # 전체 Item Pet 수

MAX_DROP_ITEM = 10000  # 전체 DROP 되는 ITEM 수

MAX_DROP_MONEY = 10000  # 전체 DROP 되는 MONEY 수

MAX_PC_HAVE_ITEM = 600  # PC가 가지는 최대 ITEM 수

MAX_TRIGGER_OBJECT = 60000  # The total number of static objects trigger

MAX_DYNAMIC_OBJECT = MAX_PC  # 전체 동적 오브젝트 수 PC 당 한개만 허용

MAX_BOT = MAX_NPC + MAX_MOB + MAX_SUMMON_PET + MAX_ITEM_PET  # BOT 수 ( 서버 내부 처리용 )

MAX_ITEM = MAX_PC * MAX_PC_HAVE_ITEM  # 전체 아이템 수

MAX_GAME_OBJECT = MAX_PC + MAX_BOT + MAX_ITEM + MAX_DROP_ITEM + MAX_DROP_MONEY + MAX_TRIGGER_OBJECT + MAX_DYNAMIC_OBJECT  # The total number of objects

DBO_MAX_DISTANCE_OF_DYNAMIC_OBJECT = 20.0  # DYNAMIC OBJECT 설치 허용 최대 거리

DYNAMIC_OBJECT_CHECK_TERM = 1000  # 다이나믹오브젝트의 주인과 거리 이격 체크 텀  seconds

DYNAMIC_OBJECT_DESPAWN_TERM = 1000

DYNAMIC_OBJECT_SPAWN_TERM = 1000

#-----------------------------------------------------------------------------------


#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
def NtlGetObjectTypeString(eObjType) -> "char": ...

# #pragma pack(1)
#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
DYNAMIC_OBJECT_STATE = BYTE

@dataclass  # was a struct
class sDYNAMIC_OBJECT_BRIEF:
    self.byObjectType: "BYTE" = None  # eDBO_DYNAMIC_OBJECT_TYPE
    self.idObjectTblidx: "TBLIDX" = None  # 해당하는 tblidx(dynamic object가 아닌 hoipoi, capsule house등의 tblidx)
    self.hOwner: "HOBJECT" = None

@dataclass  # was a struct
class sDYNAMIC_FIELD_BOSS_INFO:
    self.handle: "HOBJECT" = None
    self.vBossPos: "sVECTOR2" = None

@dataclass  # was a struct
class sDYNAMIC_FIELD_REWARD_INFO:
    self.eventTblidx: "TBLIDX" = None
    self.charId: "CHARACTERID" = None


@dataclass  # was a struct
class sDYNAMIC_OBJECT_STATE:
    self.byState: "BYTE" = None  # Main State
    self.vCurLoc: "sVECTOR3" = None
#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
# #pragma pack(push, 1)
@dataclass  # was a struct
class sOBJECT_INFO:
    self.objType: "BYTE" = None

    union
        struct  # pc
            pcBrief: "sPC_BRIEF" = None
            pcState: "sCHARSTATE" = None
        struct  # npc
            npcBrief: "sNPC_BRIEF" = None
            npcState: "sCHARSTATE" = None
        struct  # mob
            mobBrief: "sMOB_BRIEF" = None
            mobState: "sCHARSTATE" = None
        struct  # summon pet
            summonPetBrief: "sSUMMON_PET_BRIEF" = None
            summonPetState: "sCHARSTATE" = None
        struct  # item pet
            itemPetBrief: "sITEM_PET_BRIEF" = None
            itemPetState: "sCHARSTATE" = None
        struct  # item
            itemBrief: "sITEM_BRIEF" = None
            itemState: "sITEM_STATE" = None
            itemOptionSet: "sITEM_OPTION_SET" = None
        struct  # money
            moneyBrief: "sMONEY_BRIEF" = None
            moneyState: "sMONEY_STATE" = None
        struct  # trigger object
            tobjectBrief: "sTOBJECT_BRIEF" = None
            tobjectState: "sTOBJECT_STATE" = None
        struct  # dynamic object
            dynamicObjBrief: "sDYNAMIC_OBJECT_BRIEF" = None
            dynamicObjState: "sDYNAMIC_OBJECT_STATE" = None



@dataclass  # was a struct
class UINT_PAIR:
    def __init__(self, k1, k2):
        key1(k1),
    def key2(self, k2):
        pass  # TODO(snake): port the rest of this

    def __operator__3c__(self, pair) -> "bool":
        return ((pair.key1 < key1) or (pair.key2 < key2))

    self.operator = = (const UINT_PAIR& pair) const
        return pair.key1 == key1 and pair.key2 == key2

    self.key1: "int" = None
    self.key2: "int" = None


# #pragma pack()
