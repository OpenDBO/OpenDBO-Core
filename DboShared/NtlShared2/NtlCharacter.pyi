# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlCharacter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlCharacter.h` (1553 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlItem import *  # noqa: F403 (it is fine)
from NtlSharedDef import *  # noqa: F403 (it is fine)
from NtlCharacterState import *  # noqa: F403 (it is fine)
from NtlAvatar import *  # noqa: F403 (it is fine)
from NtlBitFlag import *  # noqa: F403 (it is fine)
from NtlGuild import *  # noqa: F403 (it is fine)
from NtlActionPattern import *  # noqa: F403 (it is fine)
from NtlCharTitle import *  # noqa: F403 (it is fine)

from NtlNetP import *  # noqa: F403 (it is fine)

DBO_RP_CHARGE_INTERVAL_IN_MILLISECS = (Dbo_GetRpChargeIntervalInMilliSecs(CFormulaTable.m_afRate[71][4]))
DBO_RP_DIMIMUTION_INTERVAL_IN_MILLISECS = (Dbo_GetRpDiminutionIntervalInMilliSecs(CFormulaTable.m_afRate[72][4]))
DBO_BATTLE_REGEN_DURATION_IN_MILLISECS = (Dbo_GetRpDiminutionIntervalInMilliSecs(CFormulaTable.m_afRate[603][1]))

class eRETURNMODE(IntEnum):
    eNORMAL_WALK = auto()
    eNORMAL_RUN = auto()
    eCOMEBACK_RUN = auto()
    eINVALID_RETURNMODE = auto()


class eRACE(IntEnum):
    RACE_HUMAN = auto()
    RACE_NAMEK = auto()
    RACE_MAJIN = auto()

    RACE_COUNT = auto()
    RACE_UNKNOWN = 0xFF

    RACE_FIRST = RACE_HUMAN
    RACE_LAST = RACE_MAJIN


class eRACE_FLAG(IntEnum):
    RACE_HUMAN_FLAG = MAKE_BIT_FLAG( RACE_HUMAN )
    RACE_NAMEK_FLAG = MAKE_BIT_FLAG( RACE_NAMEK )
    RACE_MAJIN_FLAG = MAKE_BIT_FLAG( RACE_MAJIN )

class eGENDER(IntEnum):
    GENDER_MALE = auto()
    GENDER_FEMALE = auto()
    GENDER_ONE_SEX = auto()

    GENDER_COUNT = auto()
    GENDER_UNKNOWN = 0xFF

    GENDER_FIRST = GENDER_MALE
    GENDER_LAST = GENDER_ONE_SEX

class eGENDER_FLAG(IntEnum):
    GENDER_MALE_FLAG = MAKE_BIT_FLAG(GENDER_MALE)
    GENDER_FEMALE_FLAG = MAKE_BIT_FLAG(GENDER_FEMALE)
    GENDER_ONE_SEX_FLAG = MAKE_BIT_FLAG(GENDER_ONE_SEX)
    GENDER_ALL_FLAG = GENDER_MALE_FLAG + GENDER_FEMALE_FLAG + GENDER_ONE_SEX_FLAG

class eZENNY_CHANGE_TYPE(IntEnum):
    ZENNY_CHANGE_TYPE_ITEM_BUY = 0
    ZENNY_CHANGE_TYPE_ITEM_SELL = auto()
    ZENNY_CHANGE_TYPE_PICK = auto()
    ZENNY_CHANGE_TYPE_TRADE = auto()
    ZENNY_CHANGE_TYPE_REPAIR = auto()
    ZENNY_CHANGE_TYPE_REWARD = auto()
    ZENNY_CHANGE_TYPE_SKILL = auto()
    ZENNY_CHANGE_TYPE_PARTY_VICTIM_ADD = auto()
    ZENNY_CHANGE_TYPE_PARTY_VICTIM_DEL = auto()
    ZENNY_CHANGE_TYPE_PARTY_VICTIM_RETURN = auto()
    ZENNY_CHANGE_TYPE_CHEAT = auto()
    ZENNY_CHANGE_TYPE_BANK_BUY = auto()
    ZENNY_CHANGE_TYPE_PARTY_PICK = auto()
    ZENNY_CHANGE_TYPE_GUILD_CREATE = auto()
    ZENNY_CHANGE_TYPE_DB_REWARD = auto()
    ZENNY_CHANGE_TYPE_PRIVATESHOP_ITEM_BUY = auto()
    ZENNY_CHANGE_TYPE_MAIL_SEND = auto()
    ZENNY_CHANGE_TYPE_MAIL_RECV = auto()
    ZENNY_CHANGE_TYPE_RANKBATTLE = auto()
    ZENNY_CHANGE_TYPE_PORTAL_ADD = auto()

    ZENNY_CHANGE_TYPE_GUILD_FUNCTION_ADD = auto()
    ZENNY_CHANGE_TYPE_GUILD_GIVE_ZENNY = auto()
    ZENNY_CHANGE_TYPE_GUILD_MARK_CHANGE = auto()
    ZENNY_CHANGE_TYPE_GUILD_NAME_CHANGE = auto()
    ZENNY_CHANGE_TYPE_RIDE_ON_BUS = auto()
    ZENNY_CHANGE_TYPE_ITEM_IDENTIFY = auto()
    ZENNY_CHANGE_TYPE_SCOUTER_ITEM_SELL = auto()
    ZENNY_CHANGE_TYPE_PARTY_ITEM_INVEST = auto()  # 파티인벤 아이템 경매
    ZENNY_CHANGE_TYPE_ITEM_MIX_MAKE = auto()  # 아이템 만드는데 소모
    ZENNY_CHANGE_TYPE_ITEM_MIX_FARE = auto()  # 아이템 만들기로 획득
    ZENNY_CHANGE_TYPE_DOJO_CHANGE = auto()
    ZENNY_CHANGE_TYPE_BANK = auto()  # 창고 입출금
    ZENNY_CHANGE_TYPE_GUILD_BANK = auto()  # 길드 창고 입출금
    ZENNY_CHANGE_TYPE_DOJO_SCRAMBLE_REQ = auto()  # Dojo war contest registration fee
    ZENNY_CHANGE_TYPE_DOJO_ANTI_SCRAMBLE_ADD = auto()  # Receive refusal to contest
    ZENNY_CHANGE_TYPE_DOJO_ANTI_SCRAMBLE_DEL = auto()  # Rejection of the dojo war contest
    ZENNY_CHANGE_TYPE_ITEM_RECIPE_JOB_SET = auto()  # Consumed to learn manufacturing skills

    #new
    ZENNY_CHANGE_TYPE_TMP_SELL_FEE = auto()
    ZENNY_CHANGE_TYPE_TMP_BUY = auto()
    ZENNY_CHANGE_TYPE_ITEM_EXCHANGE = auto()
    ZENNY_CHANGE_TYPE_TRADE_INC = auto()
    ZENNY_CHANGE_TYPE_TRADE_DEC = auto()
    ZENNY_CHANGE_TYPE_CHEAT_INC = auto()
    ZENNY_CHANGE_TYPE_CHEAT_DEC = auto()
    ZENNY_CHANGE_TYPE_PRIVATESHOP_ITEM_SELL = auto()
    ZENNY_CHANGE_TYPE_MAIL_RECV_ATTACH_ZENNY = auto()
    ZENNY_CHANGE_TYPE_PARTY_ITEM_INVEST_INC = auto()
    ZENNY_CHANGE_TYPE_PARTY_ITEM_INVEST_DEC = auto()
    ZENNY_CHANGE_TYPE_BANK_ADD = auto()
    ZENNY_CHANGE_TYPE_BANK_WITHRAW = auto()
    ZENNY_CHANGE_TYPE_GUILD_BANK_ADD = auto()
    ZENNY_CHANGE_TYPE_GUILD_BANK_WITHRAW = auto()
    ZENNY_CHANGE_TYPE_SHOP_DURATION_ITEM_BUY = auto()
    ZENNY_CHANGE_TYPE_SHOP_DURATION_RENEW = auto()
    ZENNY_CHANGE_TYPE_SHOP_ZENNY_GAMBLE_BUY = auto()
    ZENNY_CHANGE_TYPE_REMOTE_SHOP_ITEM_BUY = auto()
    ZENNY_CHANGE_TYPE_REMOTE_SHOP_ITEM_SELL = auto()
    ZENNY_CHANGE_TYPE_REPAIR_ONE = auto()
    ZENNY_CHANGE_TYPE_REMOTE_SHOP_REPAIR = auto()
    ZENNY_CHANGE_TYPE_REMOTE_SHOP_REPAIR_ONE = auto()
    ZENNY_CHANGE_TYPE_HTB_SKILL = auto()
    ZENNY_CHANGE_TYPE_LEARN_SKILL = auto()
    ZENNY_CHANGE_TYPE_INIT_SKILL = auto()
    ZENNY_CHANGE_TYPE_INIT_SKILL_PLUS = auto()
    ZENNY_CHANGE_TYPE_REMOTE_SHOP_ITEM_IDENTIFY = auto()
    ZENNY_CHANGE_TYPE_DOJO_FUNCTION_ADD = auto()
    ZENNY_CHANGE_TYPE_ITEM_ATTRIBUTE_CHANGE = auto()

    ZENNY_CHANGE_TYPE_COUNT = auto()
    ZENNY_CHANGE_TYPE_INVALID = 0xFF

    ZENNY_CHANGE_TYPE_FIRST = ZENNY_CHANGE_TYPE_ITEM_BUY
    ZENNY_CHANGE_TYPE_LAST = ZENNY_CHANGE_TYPE_COUNT - 1

class ePC_CLASS(IntEnum):
    PC_CLASS_HUMAN_FIGHTER = auto()  #(무도가)->(격투가,검술가)
    PC_CLASS_HUMAN_MYSTIC = auto()  #(기공사)->(학선사,귀선사)
    PC_CLASS_HUMAN_ENGINEER = auto()  #(엔지니어)->(건매니아,메카메니아)
    PC_CLASS_NAMEK_FIGHTER = auto()  #(전사)->(마계전사,마도전사)
    PC_CLASS_NAMEK_MYSTIC = auto()  #(용족)->(덴덴도사,포코도사)
    PC_CLASS_MIGHTY_MAJIN = auto()  #(대마인)->(그랜마,얼티마)
    PC_CLASS_WONDER_MAJIN = auto()  #(의마인)->(플라즈마,카르마)
    PC_CLASS_STREET_FIGHTER = auto()  #(격투가)
    PC_CLASS_SWORD_MASTER = auto()  #(검술가)
    PC_CLASS_CRANE_ROSHI = auto()  #(학선사)
    PC_CLASS_TURTLE_ROSHI = auto()  #(귀선사)
    PC_CLASS_GUN_MANIA = auto()  #(건매니아)
    PC_CLASS_MECH_MANIA = auto()  #(메카매니아)
    PC_CLASS_DARK_WARRIOR = auto()  #(마계전사)
    PC_CLASS_SHADOW_KNIGHT = auto()  #(마도전사)
    PC_CLASS_DENDEN_HEALER = auto()  #(덴덴도사)
    PC_CLASS_POCO_SUMMONER = auto()  #(포코도사)
    PC_CLASS_ULTI_MA = auto()  #(얼티마)
    PC_CLASS_GRAND_MA = auto()  #(그랜마)
    PC_CLASS_PLAS_MA = auto()  #(플라즈마)
    PC_CLASS_KAR_MA = auto()  #(카르마)

    PC_CLASS_COUNT = auto()
    PC_CLASS_UNKNOWN = 0xFF

    PC_CLASS_1_FIRST = PC_CLASS_HUMAN_FIGHTER
    PC_CLASS_1_LAST = PC_CLASS_WONDER_MAJIN
    PC_CLASS_2_FIRST = PC_CLASS_STREET_FIGHTER
    PC_CLASS_2_LAST = PC_CLASS_KAR_MA

    PC_CLASS_FIRST = PC_CLASS_HUMAN_FIGHTER
    PC_CLASS_LAST = PC_CLASS_COUNT - 1

# Class 검사용 비트 플래그
class ePC_CLASS_FLAG(IntEnum):
    PC_CLASS_FLAG_HUMAN_FIGHTER = (0x01 << PC_CLASS_HUMAN_FIGHTER)
    PC_CLASS_FLAG_HUMAN_MYSTIC = (0x01 << PC_CLASS_HUMAN_MYSTIC)
    PC_CLASS_FLAG_HUMAN_ENGINEER = (0x01 << PC_CLASS_HUMAN_ENGINEER)  #(엔지니어)->(건매니아,메카메니아)
    PC_CLASS_FLAG_NAMEK_FIGHTER = (0x01 << PC_CLASS_NAMEK_FIGHTER)  #(전사)->(마계전사,마도전사)
    PC_CLASS_FLAG_NAMEK_MYSTIC = (0x01 << PC_CLASS_NAMEK_MYSTIC)  #(용족)->(덴덴도사,포코도사)
    PC_CLASS_FLAG_MIGHTY_MAJIN = (0x01 << PC_CLASS_MIGHTY_MAJIN)  #(대마인)->(그랜마,얼티마)
    PC_CLASS_FLAG_WONDER_MAJIN = (0x01 << PC_CLASS_WONDER_MAJIN)  #(의마인)->(플라즈마,카르마)
    PC_CLASS_FLAG_STREET_FIGHTER = (0x01 << PC_CLASS_STREET_FIGHTER) | PC_CLASS_FLAG_HUMAN_FIGHTER  #(격투가)
    PC_CLASS_FLAG_SWORD_MASTER = (0x01 << PC_CLASS_SWORD_MASTER) | PC_CLASS_FLAG_HUMAN_FIGHTER  #(검술가)
    PC_CLASS_FLAG_CRANE_ROSHI = (0x01 << PC_CLASS_CRANE_ROSHI) | PC_CLASS_FLAG_HUMAN_MYSTIC  #(학선사)
    PC_CLASS_FLAG_TURTLE_ROSHI = (0x01 << PC_CLASS_TURTLE_ROSHI) | PC_CLASS_FLAG_HUMAN_MYSTIC  #(거북선사)
    PC_CLASS_FLAG_GUN_MANIA = (0x01 << PC_CLASS_GUN_MANIA) | PC_CLASS_FLAG_HUMAN_ENGINEER  #(건매니아)
    PC_CLASS_FLAG_MECH_MANIA = (0x01 << PC_CLASS_MECH_MANIA) | PC_CLASS_FLAG_HUMAN_ENGINEER  #(메카매니아)
    PC_CLASS_FLAG_DARK_WARRIOR = (0x01 << PC_CLASS_DARK_WARRIOR) | PC_CLASS_FLAG_NAMEK_FIGHTER  #(마계전사)
    PC_CLASS_FLAG_SHADOW_KNIGHT = (0x01 << PC_CLASS_SHADOW_KNIGHT) | PC_CLASS_FLAG_NAMEK_FIGHTER  #(마도전사)
    PC_CLASS_FLAG_DENDEN_HEALER = (0x01 << PC_CLASS_DENDEN_HEALER) | PC_CLASS_FLAG_NAMEK_MYSTIC  #(덴덴도사)
    PC_CLASS_FLAG_POCO_SUMMONER = (0x01 << PC_CLASS_POCO_SUMMONER) | PC_CLASS_FLAG_NAMEK_MYSTIC  #(포코도사)
    PC_CLASS_FLAG_GRAND_MA = (0x01 << PC_CLASS_GRAND_MA) | PC_CLASS_FLAG_MIGHTY_MAJIN  #(그랜마)
    PC_CLASS_FLAG_ULTI_MA = (0x01 << PC_CLASS_ULTI_MA) | PC_CLASS_FLAG_MIGHTY_MAJIN  #(얼티마)
    PC_CLASS_FLAG_PLAS_MA = (0x01 << PC_CLASS_PLAS_MA) | PC_CLASS_FLAG_WONDER_MAJIN  #(플라즈마)
    PC_CLASS_FLAG_KAR_MA = (0x01 << PC_CLASS_KAR_MA) | PC_CLASS_FLAG_WONDER_MAJIN  #(카르마)


# Spawn character movement type
class eSPAWN_MOVE_TYPE(IntEnum):
    SPAWN_MOVE_FIX = auto()  # fix
    SPAWN_MOVE_WANDER = auto()  # Simple prowl
    SPAWN_MOVE_PATROL = auto()  # Repeat along the path to the top
    SPAWN_MOVE_FOLLOW = auto()  # Target Follow
    SPAWN_MOVE_PATH_ONCE = auto()  # Follow the path once

    SPAWN_MOVE_COUNT = auto()

    SPAWN_MOVE_UNKNOWN = 0xFF
    SPAWN_MOVE_FIRST = SPAWN_MOVE_FIX
    SPAWN_MOVE_LAST = SPAWN_MOVE_PATH_ONCE


# It can spawn flag
class eSPAWN_FUNC_FLAG(IntEnum):
    SPAWN_FUNC_FLAG_RESPAWN = 0x01  #Respawn
    SPAWN_FUNC_FLAG_NO_SPAWN_WAIT = 0x02  # No Spawn Wait Time
    SPAWN_FUNC_FLAG_INCORRECT_HEIGHT = 0x04  # The exact value of the height adjustment needed


# Remove spawn type
class eSPAWN_REMOVE_TYPE(IntEnum):
    SPAWN_REMOVE_TYPE_CLEAR = auto()  # Just delete
    SPAWN_REMOVE_TYPE_DESPAWN = auto()  # despawn and delete
    SPAWN_REMOVE_TYPE_FAINT = auto()  # Deleted after death

    INVALID_SPAWN_REMOVE_TYPE = 0xFF


# 몹 등급
class eMOB_GRADE(IntEnum):
    MOB_GRADE_NORMAL = auto()  # (일반)
    MOB_GRADE_SUPER = auto()  # (슈퍼)
    MOB_GRADE_ULTRA = auto()  # (울트라)
    MOB_GRADE_BOSS = auto()  # (보쓰)
    MOB_GRADE_HERO = auto()  # (히어로)

    MOB_GRADE_UNKNOWN = 0xFF

    MOB_GRADE_FIRST = MOB_GRADE_NORMAL
    MOB_GRADE_LAST = MOB_GRADE_HERO

    MOB_GRADE_MAX_COUNT = auto()


# 몹 타입
class eMOB_TYPE(IntEnum):
    MOB_TYPE_ANIMAL = auto()
    MOB_TYPE_HUMAN_ANIMAL = auto()
    MOB_TYPE_DINOSAUR = auto()
    MOB_TYPE_ALIEN = auto()
    MOB_TYPE_ANDROID = auto()
    MOB_TYPE_ROBOT = auto()
    MOB_TYPE_DRAGON = auto()
    MOB_TYPE_DEVIL = auto()
    MOB_TYPE_UNDEAD = auto()
    MOB_TYPE_PLANT = auto()
    MOB_TYPE_INSECT = auto()
    MOB_TYPE_HUMAN = auto()
    MOB_TYPE_NAMEC = auto()
    MOB_TYPE_MAJIN = auto()
    MOB_TYPE_BUILDING = auto()
    MOB_TYPE_ITEM_BOX = auto()

    MOB_TYPE_COUNT = auto()
    MOB_TYPE_UNKNOWN = 0xFF

    MOB_TYPE_FIRST = MOB_TYPE_ANIMAL
    MOB_TYPE_LAST = MOB_TYPE_COUNT - 1

class eUPDATE_AGGRO_TYPE(IntEnum):
    UPDATE_AGGRO_NORMAL_ATTACK = auto()
    UPDATE_AGGRO_DIRECT_DAMAGE = auto()
    UPDATE_AGGRO_DIRECT_LP_HEAL = auto()
    UPDATE_AGGRO_DIRECT_EP_HEAL = auto()
    UPDATE_AGGRO_DAMAGE_OVER_TIME = auto()
    UPDATE_AGGRO_LP_HEAL_OVER_TIME = auto()
    UPDATE_AGGRO_EP_HEAL_OVER_TIME = auto()
    UPDATE_AGGRO_OTHER = auto()

@dataclass  # was a struct
class sCHAR_AGGRO_INFO:
    self.handle: "HOBJECT" = None
    self.dwAggoPoint: "DWORD" = None

# Avatar Type
#
# Summon Pet과 Item Pet은 클라이언트에서 제어하기 때문에 같은 avatar로 간주한다.
# Summon Pet and Item Pet are regarded as 'avatar' because they are controlled by Client.
# by YOSHIKI(2006-12-26)
class eDBO_AVATAR_TYPE(IntEnum):
    DBO_AVATAR_TYPE_AVATAR = 0
    DBO_AVATAR_TYPE_SUMMON_PET_1 = auto()
    DBO_AVATAR_TYPE_ITEM_PET_1 = auto()

    DBO_AVATAR_TYPE_COUNT = auto()

    DBO_AVATAR_TYPE_INVALID = 0xFF

    DBO_AVATAR_TYPE_PET_FIRST = DBO_AVATAR_TYPE_SUMMON_PET_1
    DBO_AVATAR_TYPE_PET_LAST = DBO_AVATAR_TYPE_ITEM_PET_1

    DBO_AVATAR_TYPE_SUMMON_PET_FIRST = DBO_AVATAR_TYPE_SUMMON_PET_1
    DBO_AVATAR_TYPE_SUMMON_PET_LAST = DBO_AVATAR_TYPE_SUMMON_PET_1

    DBO_AVATAR_TYPE_ITEM_PET_FIRST = DBO_AVATAR_TYPE_ITEM_PET_1
    DBO_AVATAR_TYPE_ITEM_PET_LAST = DBO_AVATAR_TYPE_ITEM_PET_1

    DBO_AVATAR_TYPE_COUNT_SUMMON_PET = DBO_AVATAR_TYPE_SUMMON_PET_LAST - DBO_AVATAR_TYPE_SUMMON_PET_FIRST + 1
    DBO_AVATAR_TYPE_COUNT_ITEM_PET = DBO_AVATAR_TYPE_ITEM_PET_LAST - DBO_AVATAR_TYPE_ITEM_PET_FIRST + 1


class eAI_FUNCTION(IntEnum):
    AI_FUNC_DEFENSIVE = 0  #후공
    AI_FUNC_TIMID = auto()  #coward
    AI_FUNC_OFFENSIVE = auto()  #aggresive
    AI_FUNC_SMART_OFFENSIVE = auto()  #smart aggresive
    AI_FUNC_ONLYSKILL = auto()  #Only use skills

    AI_FUNC_DESPERATION = 5  #Transcription
    AI_FUNC_FLEE = auto()  #Escape
    AI_FUNC_RETREAT = auto()  #Retreat

    AI_FUNC_REVENGE = 9  #Revenge
    AI_FUNC_FOCUS = auto()  #Concentration
    AI_FUNC_MEAN = auto()  #Specific heat
    AI_FUNC_BRAVE = auto()  #Bravery

    AI_FUNC_ALLIANCE_HELP = 15
    AI_FUNC_DEFEND = auto()

    AI_FUNC_NOT_CHASE = 20
    AI_FUNC_NOT_MOVE = auto()

    AI_FUNC_COUNT = auto()

    AI_FUNC_FIRST = AI_FUNC_DEFENSIVE
    AI_FUNC_LAST = AI_FUNC_ALLIANCE_HELP


class eAI_FUNCTION_FLAG(IntEnum):
    AI_FUNC_FLAG_DEFENSIVE = 0x01 << AI_FUNC_DEFENSIVE
    AI_FUNC_FLAG_TIMID = 0x01 << AI_FUNC_TIMID  # [3/12/2008]
    AI_FUNC_FLAG_OFFENSIVE = 0x01 << AI_FUNC_OFFENSIVE
    AI_FUNC_FLAG_SMART_OFFENSIVE = 0x01 << AI_FUNC_SMART_OFFENSIVE  # [3/11/2008]
    AI_FUNC_FLAG_ONLYSKILL = 0x01 << AI_FUNC_ONLYSKILL  # [11/10/2008]

    AI_FUNC_FLAG_DESPERATION = 0x01 << AI_FUNC_DESPERATION
    AI_FUNC_FLAG_FLEE = 0x01 << AI_FUNC_FLEE
    AI_FUNC_FLAG_RETREAT = 0x01 << AI_FUNC_RETREAT  # [3/12/2008]

    AI_FUNC_FLAG_REVENGE = 0x01 << AI_FUNC_REVENGE
    AI_FUNC_FLAG_FOCUS = 0x01 << AI_FUNC_FOCUS
    AI_FUNC_FLAG_MEAN = 0x01 << AI_FUNC_MEAN
    AI_FUNC_FLAG_BRAVE = 0x01 << AI_FUNC_BRAVE

    AI_FUNC_FLAG_ALLIANCE_HELP = 0x01 << AI_FUNC_ALLIANCE_HELP  # [3/11/2008]
    AI_FUNC_FLAG_DEFEND = 0x01 << AI_FUNC_DEFEND  # 경비 [3/12/2008]

    AI_FUNC_FLAG_NOT_CHASE = 0x01 << AI_FUNC_NOT_CHASE  # [11/10/2008]
    AI_FUNC_FLAG_NOT_MOVE = 0x01 << AI_FUNC_NOT_MOVE  # [11/10/2008]


# NPC JOB
class eNPC_JOB(IntEnum):
    NPC_JOB_WEAPON_MERCHANT = auto()  # Sell weapon for zeni
    NPC_JOB_ARMOR_MERCHANT = auto()  # Sell armor for zeni
    NPC_JOB_GOODS_MERCHANT = auto()  # Sell pots etc for zeni
    NPC_JOB_SCOUTER_MERCHANT = auto()  # Sell scouter for zeni
    NPC_JOB_GUARD = auto()  # Does not do shit
    NPC_JOB_SKILL_TRAINER_HFI = auto()  # skill trainer
    NPC_JOB_SKILL_TRAINER_HMY = auto()  # skill trainer
    NPC_JOB_SKILL_TRAINER_HEN = auto()  # skill trainer
    NPC_JOB_SKILL_TRAINER_NFI = auto()  # skill trainer
    NPC_JOB_SKILL_TRAINER_NMY = auto()  # skill trainer
    NPC_JOB_SKILL_TRAINER_MMI = auto()  # skill trainer
    NPC_JOB_SKILL_TRAINER_MWO = auto()  # skill trainer
    NPC_JOB_BANKER = auto()  # banker
    NPC_JOB_TALKER = auto()  # does not do shit like guard
    NPC_JOB_GUILD_MANAGER = auto()  # guild manager
    NPC_JOB_SUMMON_PET = auto()  # summoned pets
    NPC_JOB_DOGI_MERCHANT = auto()  # sell dogi for zeni
    NPC_JOB_SPECIAL_WEAPON_MERCHANT = auto()  # sell high level weapon for zeni
    NPC_JOB_SPECIAL_ARMOR_MERCHANT = auto()  # sell high level armor for zeni
    NPC_JOB_SPECIAL_GOODS_MERCHANT = auto()  # sell necklace, pots, etc for zeni
    NPC_JOB_SPECIAL_FOODS_MERCHANT = auto()  # sell pots for zeni
    NPC_JOB_SPECIAL_SCOUTER_MERCHANT = auto()  # sell scouter for zeni
    NPC_JOB_GRAND_SKILL_TRAINER_HFI = auto()  # skill trainer
    NPC_JOB_GRAND_SKILL_TRAINER_HMY = auto()  # skill trainer
    NPC_JOB_GRAND_SKILL_TRAINER_HEN = auto()  # skill trainer
    NPC_JOB_GRAND_SKILL_TRAINER_NFI = auto()  # skill trainer
    NPC_JOB_GRAND_SKILL_TRAINER_NMY = auto()  # skill trainer
    NPC_JOB_GRAND_SKILL_TRAINER_MMI = auto()  # skill trainer
    NPC_JOB_GRAND_SKILL_TRAINER_MWO = auto()  # skill trainer
    NPC_JOB_SUB_WEAPON_MERCHANT = auto()  # sell sub weapon for zeni
    NPC_JOB_GATE_KEEPER = auto()  # gate keeper / teleporter
    NPC_JOB_VENDING_MACHINE = auto()  # sell items for zeni. Also used for seal bind items.
    NPC_JOB_TIMEMACHINE_MERCHANT = auto()  # TMQ teleporter
    NPC_JOB_PORTAL_MAN = auto()  # 순간 이동 서비스맨
    NPC_JOB_BUS = auto()  # 버스
    NPC_JOB_RECEPTION = auto()
    NPC_JOB_BUDOHSI_MERCHANT = auto()  # npc exchange items for item and/or mudosa points
    NPC_JOB_REFEREE = auto()  # 심판
    NPC_JOB_GAMBLE_MERCHANT = auto()  # mudosa gambler npc
    NPC_JOB_CHAMPION_MERCHANT = auto()  # unknown
    NPC_JOB_DOJO_MANAGER = auto()  # 도장 관리인
    NPC_JOB_DOJO_MERCHANT = auto()  # sell shit for zeni
    NPC_JOB_DOJO_SEAL = auto()  # 도장 인장
    NPC_JOB_DOJO_BANKER = auto()  # 도장 창고
    NPC_JOB_MIX_MASTER = auto()  # sell items for zeni

    #new
    NPC_JOB_COMIC_NPC = auto()
    NPC_JOB_QUEST_MERCHANT = auto()  # sell quest items for zeni
    NPC_JOB_MASCOT_MERCHANT = auto()  # sell mascot items for zeni
    NPC_JOB_EVENT_NPC = auto()  # event manager npc
    NPC_JOB_DWC_TELEPORT = auto()
    NPC_JOB_MASCOT_GAMBLE_MERCHANT = auto()  #mascot gamble npc
    NPC_JOB_BATTLE_DUNGEON_MANAGER = auto()  #ccbd entrance npc
    NPC_JOB_ITEM_UPGRADE = auto()  #upgrade merchant. DOES NOT SELL ITEMS. ONLY POSSIBLE TO UPGRADE
    NPC_JOB_VEHICLE_MERCHANT = auto()
    NPC_JOB_ALIEN_ENGINEER = auto()
    NPC_JOB_MASCOTEX_MERCHANT = auto()
    NPC_JOB_MASCOT_GAMBLE_MERCHANT_2 = auto()  #mascot gamble npc.. get random mascot egg for zeni
    NPC_JOB_MIX_MASTER2 = auto()
    NPC_JOB_SCOUTER_MERCHANT2 = auto()  #sell scouter for zeni
    NPC_JOB_SPECIAL_SCOUTER_MERCHANT2 = auto()
    NPC_JOB_BUDOHSI_MERCHANT2 = auto()
    NPC_JOB_BUDOHSI_MERCHANT3 = auto()  #sell scouter for mudosa points
    NPC_JOB_AIR_GAMBLE_MERCHANT = auto()  #air capsule machine gamble using mudosa points

    NPC_JOB_COUNT = auto()
    NPC_JOB_UNKNOWN = 0xFF

    NPC_JOB_FIRST = NPC_JOB_WEAPON_MERCHANT
    NPC_JOB_LAST = NPC_JOB_COUNT - 1


# NPC Function Flag
class eNPC_FUNCTION(IntEnum):
    NPC_FUNC_MERCHANT = auto()  # 상인기능
    NPC_FUNC_GUARD = auto()  # Ultimate Dungeon (UD) NPC
    NPC_FUNC_SKILL_TRAINER = auto()  # 교관기능
    NPC_FUNC_BANKER = auto()  # 은행원기능
    NPC_FUNC_TALKER = auto()  # 이야기기능
    NPC_FUNC_QUEST_GRANTER = auto()  # 퀘스트 부여
    NPC_FUNC_GUILD_MANAGER = auto()  # 길드매니저
    NPC_FUNC_SUMMON_PET = auto()  # 소환수
    NPC_FUNC_GATE_KEEPER = auto()  # 문지기
    NPC_FUNC_TIME_QUEST = auto()  # 타임머신 퀘스트 기능
    NPC_FUNC_PORTAL = auto()  # Teleport Portal
    NPC_FUNC_SCAN_BY_MOB = auto()  # 몹에게 선공을 당할수 있음
    NPC_FUNC_BUS = auto()  # 버스
    NPC_FUNC_RECEPTION = auto()  # 천하제일 무도회 접수인
    NPC_FUNC_BUDOHSI_MERCHANT = auto()  # 무도사 상인
    NPC_FUNC_REFEREE = auto()  # 심판
    NPC_FUNC_BUILDING = auto()  # 빌딩형
    NPC_FUNC_FACING = auto()  # 대면 : 패트롤 BOT을 클릭하면 멈추게하는 기능
    NPC_FUNC_TURN_OFF = auto()  # 공격을 당해도 그 방향을 안본다
    NPC_FUNC_DISCLOSE_LP = auto()  # LP표시여부
    NPC_FUNC_GAMBLE_MERCHANT = auto()  # 뽑기 상인
    NPC_FUNC_MOVING_NPC = auto()  # 움직이는 NPC (패쓰 데이터)
    NPC_FUNC_SPAWN_NPC = auto()  #중간 스폰 NPC
    NPC_FUNC_DOJO_MANAGER = auto()  # 도장 관리인
    NPC_FUNC_DOJO_MERCHANT = auto()  # 도장 상인
    NPC_FUNC_DOJO_SEAL = auto()  # 도장 인장
    NPC_FUNC_DOJO_BANKER = auto()  # 도장 창고

    #new
    NPC_FUNC_DWC_TELEPORT = auto()
    NPC_FUNC_BATTLE_DUNGEON_MANAGER = auto()
    NPC_FUNC_ITEM_UPGRADE = auto()
    NPC_FUNC_EVENT_NPC = auto()
    NPC_FUNC_ITEM_EXCHANGE = auto()

    NPC_FUNC_COUNT = auto()
    NPC_FUNC_FIRST = NPC_FUNC_MERCHANT
    NPC_FUNC_LAST = NPC_FUNC_COUNT - 1


# NPC Function Flag
class eNPC_FUNCTION_FLAG(IntEnum):
    NPC_FUNC_FLAG_MERCHANT = MAKE_BIT_FLAG( NPC_FUNC_MERCHANT )
    NPC_FUNC_FLAG_GUARD = MAKE_BIT_FLAG( NPC_FUNC_GUARD )
    NPC_FUNC_FLAG_SKILL_TRAINER = MAKE_BIT_FLAG( NPC_FUNC_SKILL_TRAINER )
    NPC_FUNC_FLAG_BANKER = MAKE_BIT_FLAG( NPC_FUNC_BANKER )
    NPC_FUNC_FLAG_TALKER = MAKE_BIT_FLAG( NPC_FUNC_TALKER )
    NPC_FUNC_FLAG_QUEST_GRANTER = MAKE_BIT_FLAG( NPC_FUNC_QUEST_GRANTER )
    NPC_FUNC_FLAG_GUILD_MANAGER = MAKE_BIT_FLAG( NPC_FUNC_GUILD_MANAGER )
    NPC_FUNC_FLAG_SUMMON_PET = MAKE_BIT_FLAG( NPC_FUNC_SUMMON_PET )
    NPC_FUNC_FLAG_GATE_KEEPER = MAKE_BIT_FLAG( NPC_FUNC_GATE_KEEPER )
    NPC_FUNC_FLAG_TIME_QUEST = MAKE_BIT_FLAG( NPC_FUNC_TIME_QUEST )
    NPC_FUNC_FLAG_PORTAL = MAKE_BIT_FLAG( NPC_FUNC_PORTAL )
    NPC_FUNC_FLAG_SCAN_BY_MOB = MAKE_BIT_FLAG( NPC_FUNC_SCAN_BY_MOB )
    NPC_FUNC_FLAG_BUS = MAKE_BIT_FLAG( NPC_FUNC_BUS )
    NPC_FUNC_FLAG_RECEPTION = MAKE_BIT_FLAG( NPC_FUNC_RECEPTION )
    NPC_FUNC_FLAG_BUDOHSI_MERCHANT = MAKE_BIT_FLAG( NPC_FUNC_BUDOHSI_MERCHANT )
    NPC_FUNC_FLAG_REFEREE = MAKE_BIT_FLAG( NPC_FUNC_REFEREE )
    NPC_FUNC_FLAG_BUILDING = MAKE_BIT_FLAG( NPC_FUNC_BUILDING )
    NPC_FUNC_FLAG_FACING = MAKE_BIT_FLAG( NPC_FUNC_FACING )  # 수정 ( NPC_FUNC_FLAG_FACING = NPC_FUNC_FLAG_MERCHANT | NPC_FUNC_FLAG_QUEST_GRANTER, // 이동중에 메뉴를 띄우게 되는 NPC 모음 ) [5/19/2008]
    # 이렇게하면 문제되는 것이 하나 있는데, 같은 NPC를 다른 곳에서 썼을 때 그곳에서는 말을 걸면 멈추지 말아야 될때에는 NPC를 새로 만들어야 한다
    NPC_FUNC_FLAG_TURN_OFF = MAKE_BIT_FLAG( NPC_FUNC_TURN_OFF )  # [6/2/2008]
    NPC_FUNC_FLAG_DISCLOSE_LP = MAKE_BIT_FLAG( NPC_FUNC_DISCLOSE_LP )  # [8/21/2008 Peessi]
    NPC_FUNC_FLAG_GAMBLE_MERCHANT = MAKE_BIT_FLAG( NPC_FUNC_GAMBLE_MERCHANT )  # [7/21/2008]
    NPC_FUNC_FLAG_MOVING_NPC = MAKE_BIT_FLAG( NPC_FUNC_MOVING_NPC )  # [8/27/2008]
    NPC_FUNC_FLAG_SPAWN_NPC = MAKE_BIT_FLAG( NPC_FUNC_SPAWN_NPC )
    NPC_FUNC_FLAG_DOJO_MANAGER = MAKE_BIT_FLAG( NPC_FUNC_DOJO_MANAGER )
    NPC_FUNC_FLAG_DOJO_MERCHANT = MAKE_BIT_FLAG( NPC_FUNC_DOJO_MERCHANT )
    NPC_FUNC_FLAG_DOJO_SEAL = MAKE_BIT_FLAG( NPC_FUNC_DOJO_SEAL )
    NPC_FUNC_FLAG_DOJO_BANKER = MAKE_BIT_FLAG( NPC_FUNC_DOJO_BANKER )

    NPC_FUNC_FLAG_DWC_TELEPORT = MAKE_BIT_FLAG( NPC_FUNC_DWC_TELEPORT )
    NPC_FUNC_FLAG_BATTLE_DUNGEON_MANAGER = MAKE_BIT_FLAG( NPC_FUNC_BATTLE_DUNGEON_MANAGER )
    NPC_FUNC_FLAG_ITEM_UPGRADE = MAKE_BIT_FLAG( NPC_FUNC_ITEM_UPGRADE )
    NPC_FUNC_FLAG_EVENT_NPC = MAKE_BIT_FLAG64( NPC_FUNC_EVENT_NPC )
    NPC_FUNC_FLAG_ITEM_EXCHANGE = MAKE_BIT_FLAG64( NPC_FUNC_ITEM_EXCHANGE )

class eNPC_SHOP_TYPE(IntEnum):
    NPC_SHOP_TYPE_DEFAULT = auto()
    NPC_SHOP_TYPE_EXCHANGE = auto()
    NPC_SHOP_TYPE_TENKAICHI = auto()  # like exchange

    NPC_SHOP_TYPE_COUNT = auto()
    NPC_SHOP_TYPE_INVALID = 0xFF

class eNPC_ATTRIBUTE(IntEnum):
    NPC_ATTRIBUTE_DEFY = 1
    NPC_ATTRIBUTE_NOT_PUSH = auto()

    NPC_ATTRIBUTE_COUNT = auto()

    NPC_ATTRIBUTE_FIRST = NPC_ATTRIBUTE_DEFY
    NPC_ATTRIBUTE_LAST = NPC_ATTRIBUTE_COUNT - 1

class eNPC_ATTRIBUTE_FLAG(IntEnum):
    NPC_ATTRIBUTE_FLAG_DEFY = MAKE_BIT_FLAG(NPC_ATTRIBUTE_DEFY)
    NPC_ATTRIBUTE_FLAG_NOT_PUSH = MAKE_BIT_FLAG(NPC_ATTRIBUTE_NOT_PUSH)


# MERCHANT SELL TYPE
class eMERCHANT_SELL_TYPE(IntEnum):
    MERCHANT_SELL_TYPE_ITEM = auto()
    MERCHANT_SELL_TYPE_SKILL = auto()
    MERCHANT_SELL_TYPE_HTB_SKILL = auto()
    MERCHANT_SELL_TYPE_BANK = auto()
    MERCHANT_SELL_TYPE_TIMEMACHINE = auto()
    MERCHANT_SELL_TYPE_BUDOKAI = auto()
    MERCHANT_SELL_TYPE_GAMBLE = auto()
    MERCHANT_SELL_TYPE_NETPY = auto()
    #new
    MERCHANT_SELL_TYPE_GAMBLE_ZENNY = auto()
    MERCHANT_SELL_TYPE_ITEM_EXCHANGE = auto()
    MERCHANT_SELL_TYPE_WP = auto()  # sold for Gift Shop (Wagu Point) currency

    MERCHANT_SELL_TYPE_COUNT = auto()
    MERCHANT_SELL_TYPE_FIRST = MERCHANT_SELL_TYPE_ITEM
    MERCHANT_SELL_TYPE_LAST = MERCHANT_SELL_TYPE_NETPY

# QuickSlotType Define
class eQUICK_SLOT_TYPE(IntEnum):
    QUICK_SLOT_TYPE_ITEM = auto()
    QUICK_SLOT_TYPE_SKILL = auto()
    QUICK_SLOT_TYPE_HTB_SKILL = auto()
    QUICK_SLOT_TYPE_SOCIALACTION = auto()

    QUICK_SLOT_TYPE_COUNT = auto()
    QUICK_SLOT_TYPE_FIRST = QUICK_SLOT_TYPE_ITEM
    QUICK_SLOT_TYPE_LAST = QUICK_SLOT_TYPE_SOCIALACTION



#-----------------------------------------------------------------------------------
# 캐릭터 관련 상수 정의 : [4/25/2006 zeroera] : 수정필요 : lua로 옮길 것
#-----------------------------------------------------------------------------------
NTL_CHAR_RP_REGEN_WAIT_TIME = 15000  # Start decreasing after 15 seconds

NTL_CHAR_RP_BALL_UPDATE_INTERVAL = 30000  # 경과 후 RP 구슬 감소 시작 (30)

NTL_CHAR_RP_BALL_MAX = 7  # Max 7 rp balls

NTL_CHAR_RP_BALL_INCREASE_LEVEL = 10  # RP ball increases every 10 level
NTL_CHAR_BP_INCREASE_CHAR_LEVEL_UP = 300  #new
NTL_CHAR_BP_INCREASE_ARMOR_LEVEL_UP = 200  #new
NTL_CHAR_BP_RESCUE_RECOVER_RATE_OF_BP = INVALID_DWORD
NTL_CHAR_BP_YOU_KILL_RECOVER_RATE_OF_BP = INVALID_DWORD

DBO_CHAR_DEFAULT_AP = 450000

DBO_CHAR_FACE_SHAPE_COUNT = 10

DBO_CHAR_HAIR_SHAPE_COUNT = 10

DBO_CHAR_HAIR_COLOR_COUNT = 13

DBO_CHAR_SKIN_COLOR_COUNT = 5

NTL_CHAR_CONVERT1_NEED_LEVEL = 30  # 1Required level in order ex

NTL_CHAR_QUICK_SLOT_MAX_COUNT = 48  # 12 * 4 칸

NTL_GM_USE_LEVEL_NONE = 0

NTL_GM_USE_LEVEL1 = 1

NTL_GM_USE_LEVEL2 = 2

DBO_PURE_MAJIN_MODEL_RESOURCE_NAME: "char" = None

DBO_GREAT_NAMEK_ATTACK_RANGE = 4.0

DBO_DEFAULT_SKILL_ANIMATION_SPEED_MODIFIER = 100.0

DBO_DEFAULT_CHARACTER_SIZE_RATE = 10

DBO_NPC_MAX_PARTY_NUMBER = 100000

DBO_MAX_PLAY_TIME_TERM = 300000  # Real-time position and play time up to save cycle time to save time

NTL_CHAR_MAX_SAVE_ZENNY = 4000000000

NTL_CHAR_MAX_BANK_SAVE_ZENNY = 2000000000

NTL_MAX_USE_ZENI = 1000000000  #max amount of zeni player can use to trade/sell etc

NTL_MAX_NEWBIE_QUICKSLOT_COUNT = 5  # 생성시 부여가능 퀵슬롯

NTL_DELETE_CHAR_CHECK_TICK = 1000  #Check Delete waiting time

NTL_MAX_WAGU_WAGU_SHOPPOINTS = 2000  #maximal wagu shop points

NTL_GIFT_SHOP_VERSION = 200  #protocol version stamped on gift shop buy requests

NTL_INVINCIBLE_EVENT_TIME = 5000

#-----------------------------------------------------------------------------------
GMT_MAX_EFFECT_LIST_SIZE = 5  # GMT 적용 효과의 최대 갯수
GMT_MAX_TIME_SLOT_SIZE = 3  # GMT 효과의 시간 설정 갯수

#new
NTL_MAX_CHAR_HISTORY_DATA_REQUEST = 20
NTL_ACHIEVEMENTS_BINARY_BLOCK_MAX_ACHIVEMENS_COUNT = 1600

CHAR_POINT_MAX_NUM = 255

ZENI_GAMBLE_FEE = 10000  #ZENI FEE TO USE GAMBLE NPC

# #pragma pack(1)


# NewbieQuickData
@dataclass  # was a struct
class sNEWBIE_QUICKSLOT_DATA:
    self.tbilidx: "TBLIDX" = None
    self.byType: "BYTE" = None
    self.byQuickSlot: "BYTE" = None

@dataclass  # was a struct
class sDELETE_WAIT_CHARACTER:
    self.charId: "CHARACTERID" = None
    self.dwRemainTick: "DWORD" = None

@dataclass  # was a struct
class sDELETE_WAIT_CHARACTER_INFO:
    self.charId: "CHARACTERID" = None
    self.dwRemainTick: "DWORD" = None  # Elapsed ticks

@dataclass  # was a struct
class sMARKING:
    self.byCode: "DWORD" = None  # eMARKING_TYPE (BYTE). DWORD = unsigned long on Windows (unchanged), 32-bit on Linux

#end of sMARKING

# 캐릭터 생김새
@dataclass  # was a struct
class sPC_SHAPE:
    self.byFace: "BYTE" = None
    self.byHair: "BYTE" = None
    self.byHairColor: "BYTE" = None
    self.bySkinColor: "BYTE" = None

@dataclass  # was a struct
class sASPECTSTATE_BASE:
    self.byAspectStateId: "BYTE" = None

class sASPECTSTATE_DETAIL:
    self.sSuperSaiyan: "sASPECTSTATE_SUPER_SAIYAN" = None
    self.sPureMajin: "sASPECTSTATE_PURE_MAJIN" = None
    self.sGreatNamek: "sASPECTSTATE_GREAT_NAMEK" = None
    self.sKaioken: "sASPECTSTATE_KAIOKEN" = None
    self.sSpinningAttack: "sASPECTSTATE_SPINNING_ATTACK" = None
    self.sVehicle: "sASPECTSTATE_VEHICLE" = None
    self.sRollingAttack: "sASPECTSTATE_ROLLING_ATTACK" = None


@dataclass  # was a struct
class sASPECTSTATE:
    self.sAspectStateBase: "sASPECTSTATE_BASE" = None
    self.sAspectStateDetail: "sASPECTSTATE_DETAIL" = None

# Character state
@dataclass  # was a struct
class sCHARSTATE_BASE:
    self.byStateID: "BYTE" = None
    self.dwStateTime: "DWORD" = None
    self.dwConditionFlag: "QWORD" = None
    self.aspectState: "sASPECTSTATE" = None
    BOOL bFightMode : 1
    self.vCurLoc: "sVECTOR3" = None
    self.vCurDir: "sVECTOR3" = None
    self.eAirState: "BYTE" = None  #eAIR_STATE


# Structure according to state
class sCHARSTATE_DETAIL:
    self.sCharStateSpawning: "sCHARSTATE_SPAWNING" = None
    self.sCharStateDespawning: "sCHARSTATE_DESPAWNING" = None
    self.sCharStateStanding: "sCHARSTATE_STANDING" = None
    self.sCharStateSitting: "sCHARSTATE_SITTING" = None
    self.sCharStateFainting: "sCHARSTATE_FAINTING" = None
    self.sCharStateCamping: "sCHARSTATE_CAMPING" = None
    self.sCharStateLeaving: "sCHARSTATE_LEAVING" = None

    self.sCharStateMoving: "sCHARSTATE_MOVING" = None
    self.sCharStateDestMove: "sCHARSTATE_DESTMOVE" = None
    self.sCharStateFollwing: "sCHARSTATE_FOLLOWING" = None
    self.sCharStateFalling: "sCHARSTATE_FALLING" = None
    self.sCharStateDashPassive: "sCHARSTATE_DASH_PASSIVE" = None
    self.sCharStateTeleporting: "sCHARSTATE_TELEPORTING" = None
    self.sCharStateSliding: "sCHARSTATE_SLIDING" = None
    self.sCharStateKnockdown: "sCHARSTATE_KNOCKDOWN" = None

    self.sCharStateFocusing: "sCHARSTATE_FOCUSING" = None
    self.sCharStateCasting: "sCHARSTATE_CASTING" = None
    self.sCharStateSkillAffecting: "sCHARSTATE_SKILL_AFFECTING" = None
    self.sCharStateKeepingEffect: "sCHARSTATE_KEEPING_EFFECT" = None
    self.sCharStateCastingItem: "sCHARSTATE_CASTING_ITEM" = None

    self.sCharStateStunned: "sCHARSTATE_STUNNED" = None
    self.sCharStateSleeping: "sCHARSTATE_SLEEPING" = None
    self.sCharStateParalyzed: "sCHARSTATE_PARALYZED" = None

    self.sCharStateHTB: "sCHARSTATE_HTB" = None
    self.sCharStateSandBag: "sCHARSTATE_SANDBAG" = None
    self.sCharStateCharging: "sCHARSTATE_CHARGING" = None

    self.sCharStateGuard: "sCHARSTATE_GUARD" = None

    self.sCharStatePrivateShop: "sCHARSTATE_PRIVATESHOP" = None  #  [7/16/2007]
    self.sCharStateDirectPlay: "sCHARSTATE_DIRECT_PLAY" = None
    self.sCharStateOperating: "sCHARSTATE_OPERATING" = None
    self.sCharStateRideOn: "sCHARSTATE_RIDEON" = None
    self.sCharStateTurning: "sCHARSTATE_TURNING" = None

    self.sCharStateAirJumping: "sCHARSTATE_AIRJUMPING" = None
    self.sCharStateAirAccel: "sCHARSTATE_AIRACCEL" = None


@dataclass  # was a struct
class sCHARSTATE:
    self.sCharStateBase: "sCHARSTATE_BASE" = None
    self.sCharStateDetail: "sCHARSTATE_DETAIL" = None


#	STRUCT FOR QUERY SERVER <-> GAME SERVER DATA
@dataclass  # was a struct
class sPC_DATA:
    self.charId: "CHARACTERID" = None
    self.awchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]

    self.byRace: "BYTE" = None
    self.byClass: "BYTE" = None
    self.bIsAdult: "bool" = None
    self.bChangeClass: "bool" = None
    self.byGender: "BYTE" = None

    self.fPositionX: "float" = None
    self.fPositionY: "float" = None
    self.fPositionZ: "float" = None
    self.fDirX: "float" = None
    self.fDirY: "float" = None
    self.fDirZ: "float" = None

    self.byBindType: "BYTE" = None
    self.bindWorldId: "WORLDID" = None
    self.bindObjectTblidx: "TBLIDX" = None
    self.vBindLoc: "sVECTOR3" = None
    self.vBindDir: "sVECTOR3" = None

    self.worldTblidx: "TBLIDX" = None
    self.worldId: "WORLDID" = None
    self.dwEXP: "DWORD" = None
    self.byLevel: "BYTE" = None
    self.charLp: "int" = None
    self.wEP: "WORD" = None
    self.wRP: "WORD" = None
    self.byCurRPBall: "BYTE" = None
    self.charAP: "int" = None
    self.byFace: "BYTE" = None
    self.byHair: "BYTE" = None
    self.byHairColor: "BYTE" = None
    self.bySkinColor: "BYTE" = None

    self.dwMoney: "DWORD" = None

    self.guildId: "GUILDID" = None
    self.awchGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]

    self.dwTutorialHint: "DWORD" = None
    self.dwMapInfoIndex: "DWORD" = None  # 캐릭터 선택시 출력해 줄 현재 장소의 Text Tblidx

    self.dwReputation: "DWORD" = None
    self.dwMudosaPoint: "DWORD" = None
    self.dwNetPy: "DWORD" = None
    self.dwSpPoint: "DWORD" = None
    self.charTitle: "TBLIDX" = None  #new

    self.sMixData: "sHOIPOIMIX_DATA" = None
    self.dwWaguWaguPoints: "DWORD" = None

    self.byRankBattleRemainCount: "BYTE" = None
    self.byTmqLimitCount: "BYTE" = None
    self.byTmqLimitPlusCount: "BYTE" = None
    self.byDWCLimitCount: "BYTE" = None
    self.byDWCLimitPlusCount: "BYTE" = None
    self.dwDWCEnterDay: "DWORD" = None  # YYYYMMDD of the daily period byDWCLimitCount belongs to
    self.bIsScrambleJoinFlag: "bool" = None
    self.bIsScrambleRewardedFlag: "bool" = None
    self.bySkyDungeonEnterCount: "BYTE" = None
    self.dwSkyDungeonEnterDay: "DWORD" = None  # YYYYMMDD of the daily period the count belongs to
    self.mascotTblidx: "TBLIDX" = None
    self.revivalAftereffectToGet: "TBLIDX" = None
    self.eAirState: "BYTE" = None
    self.bInvisibleCostume: "bool" = None
    self.bInvisibleTitle: "bool" = None
    self.bIsGameMaster: "bool" = None
    self.byAdminLevel: "BYTE" = None
    self.bIsMailAway: "bool" = None
    self.wJoinID: "JOINID" = None  # budokai join id

# Character Updated 30.11.2014
@dataclass  # was a struct
class sPC_SUMMARY:
    self.charId: "CHARACTERID" = None
    self.awchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.byRace: "BYTE" = None
    self.byClass: "BYTE" = None
    self.bIsAdult: "bool" = None
    self.byGender: "BYTE" = None
    self.byFace: "BYTE" = None
    self.byHair: "BYTE" = None
    self.byHairColor: "BYTE" = None
    self.bySkinColor: "BYTE" = None
    self.byLevel: "BYTE" = None
    self.worldTblidx: "TBLIDX" = None
    self.worldId: "WORLDID" = None
    self.fPositionX: "float" = None
    self.fPositionY: "float" = None
    self.fPositionZ: "float" = None
    self.dwMoney: "DWORD" = None
    self.dwMoneyBank: "DWORD" = None
    self.sItem = [None] * EQUIP_SLOT_TYPE_COUNT  # was sITEM_SUMMARY[EQUIP_SLOT_TYPE_COUNT]
    self.dwMapInfoIndex: "DWORD" = None
    self.bTutorialFlag: "bool" = None
    self.charTitle: "TBLIDX" = None  #new
    self.bNeedNameChange: "bool" = None
    self.sDogi: "sDBO_DOGI_DATA" = None
    self.bySuperiorEffectType: "BYTE" = None  #new
    self.sMark: "sDBO_GUILD_MARK" = None
    self.bInvisibleCostume: "bool" = None  #new


@dataclass  # was a struct
class sPC_BRIEF:
    self.charId: "CHARACTERID" = None
    self.tblidx: "TBLIDX" = None  # pc 테이블 인덱스
    self.bIsAdult: "bool" = None
    self.awchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.wszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]

    self.sPcShape: "sPC_SHAPE" = None  # pc 외양 ( 얼굴/머리/머리색 )

    self.curLp: "int" = None
    self.maxLp: "int" = None
    self.wCurEP: "WORD" = None
    self.wMaxEP: "WORD" = None

    self.byLevel: "BYTE" = None
    self.fLastRunSpeed: "float" = None
    self.fLastFlySpeed: "float" = None
    self.fLastFlyDashSpeed: "float" = None
    self.fLastFlyAccelSpeed: "float" = None

    self.sItemBrief = [None] * EQUIP_SLOT_TYPE_COUNT  # was sITEM_BRIEF[EQUIP_SLOT_TYPE_COUNT]  # 장착 아이템 정보

    self.wAttackSpeedRate: "WORD" = None
    self.fSkillAnimationSpeedModifier: "float" = None

    self.sMark: "sDBO_GUILD_MARK" = None

    self.charTitle: "TBLIDX" = None
    self.sDogi: "sDBO_DOGI_DATA" = None

    self.bEmergency: "bool" = None
    self.bIsInFreePvpZone: "bool" = None
    self.bIsScrambleJoinFlag: "bool" = None
    self.byHasBattleDragonBallBitFlag: "BYTE" = None
    self.mascotTblidx: "TBLIDX" = None
    self.bySizeRate: "BYTE" = None
    self.partyId: "PARTYID" = None
    self.bInvisibleCostume: "bool" = None
    self.bInvisibleTitle: "bool" = None

# PC Characters Full information (used for loading avatar or character lookup)
@dataclass  # was a struct
class sPC_PROFILE:
    self.tblidx: "TBLIDX" = None  # pc 테이블 인덱스
    self.bIsAdult: "bool" = None
    self.bChangeClass: "bool" = None  # Whether or not have rights to change class
    self.charId: "CHARACTERID" = None  # PC 캐릭터의 고유 ID(DB index)
    self.awchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.sPcShape: "sPC_SHAPE" = None  # pc 외양 ( 얼굴/머리/머리색 )
    self.avatarAttribute: "sAVATAR_ATTRIBUTE" = None
    self.curLp: "int" = None
    self.wCurEP: "WORD" = None
    self.wCurRP: "WORD" = None
    self.byCurRPBall: "BYTE" = None
    self.curAP: "int" = None
    self.byLevel: "BYTE" = None
    self.dwCurExp: "DWORD" = None
    self.dwMaxExpInThisLevel: "DWORD" = None
    self.dwZenny: "DWORD" = None
    self.dwTutorialHint: "DWORD" = None
    self.byBindType: "BYTE" = None
    self.bindWorldId: "WORLDID" = None
    self.bindObjectTblidx: "TBLIDX" = None
    self.dwReputation: "DWORD" = None
    self.dwMudosaPoint: "DWORD" = None
    self.dwSpPoint: "DWORD" = None
    self.dwNetPy: "DWORD" = None
    self.charTitle: "TBLIDX" = None
    self.bInvisibleTitle: "bool" = None

    self.sMixData: "sHOIPOIMIX_DATA" = None

    self.bIsGameMaster: "bool" = None  # true : 운영자 character

    self.guildId: "GUILDID" = None

    self.byRankBattleRemainCount: "BYTE" = None
    self.bIsInFreePvpZone: "bool" = None
    self.bIsScrambleJoinFlag: "bool" = None
    self.bIsScrambleRewardedFlag: "bool" = None
    self.byHasBattleDragonBallBitFlag: "BYTE" = None

    self.mascotTblidx: "TBLIDX" = None

    self.dwWaguWaguPoints: "DWORD" = None
    self.bInvisibleCostume: "bool" = None

#-----------------------------------------------------------------------------------
# BOT ( NPC/MOB/PET 등의 서버가 컨트롤 하는 캐릭터들의 총칭 )
#-----------------------------------------------------------------------------------

@dataclass  # was a struct
class sBOT_SERVER_SCRIPT_DATA:
    def Init(self) -> None:
        byCreatorType = INVALID_BYTE
        tblidxCreator = INVALID_TBLIDX
        playScript = INVALID_TBLIDX
        playScriptScene = INVALID_TBLIDX
        tblidxAiScript = INVALID_TBLIDX
        tblidxAiScriptScene = INVALID_TBLIDX
        tblidxBattleScript = INVALID_TBLIDX
        dwBattleScriptScene = INVALID_DWORD
        sBotAiIndex.Init()
        byEffectiveLevel = 0
        byActualLevel = 0
        wMobClass = INVALID_BYTE
        byMobGrade = INVALID_BYTE

    self.byCreatorType: "BYTE" = None
    self.tblidxCreator: "TBLIDX" = None
    self.playScript: "TBLIDX" = None
    self.playScriptScene: "TBLIDX" = None
    self.tblidxAiScript: "TBLIDX" = None
    self.tblidxAiScriptScene: "TBLIDX" = None
    self.tblidxBattleScript: "TBLIDX" = None
    self.dwBattleScriptScene: "TBLIDX" = None

    @dataclass  # was a struct
    class sBOTAI_DATA_INDEX:
        def Init(self) -> None:
            tblidx = INVALID_TBLIDX
            bySubIndex = INVALID_BYTE

        self.tblidx: "TBLIDX" = None
        self.bySubIndex: "BYTE" = None

    self.byEffectiveLevel: "BYTE" = None
    self.byActualLevel: "BYTE" = None
    self.wMobClass: "WORD" = None
    self.byMobGrade: "BYTE" = None

@dataclass  # was a struct
class sBOT_SUB_DATA:
    def Init(self) -> None:
        tblidxOnlyOneSkillUse = INVALID_TBLIDX
        byNestRange = 80
        byNestType = 0
    self.tblidxOnlyOneSkillUse: "TBLIDX" = None
    self.byNestType: "BYTE" = None
    self.byNestRange: "BYTE" = None

# bot data
@dataclass  # was a struct
class sBOT_DATA:
    self.tblidx: "TBLIDX" = None

    self.worldID: "WORLDID" = None  # world id
    self.worldtblidx: "TBLIDX" = None
    self.vCurLoc: "sVECTOR3" = None  # 현재위치
    self.vCurDir: "sVECTOR3" = None  # 현재방향

    self.vSpawnLoc: "sVECTOR3" = None  # 스폰위치
    self.vSpawnDir: "sVECTOR3" = None  # 스폰 방향
    self.bySpawnRange: "BYTE" = None  # 랜덤 스폰 거리
    self.wSpawnTime: "WORD" = None  # 스폰 시간 (초)
    self.bySpawnFuncFlag: "BYTE" = None  # 스폰 기능 플래그

    self.byMoveType: "BYTE" = None  # eSPAWN_MOVE_TYPE
    self.byWanderRange: "BYTE" = None  # 배회 거리 (m)
    self.byMoveRange: "BYTE" = None  # 한번에 움직이는 거리 (m)

    self.actionpatternTblIdx: "ACTIONPATTERNTBLIDX" = None  #비전투 행동 패턴 셋에 테이블 ID

    self.pathTblidx: "TBLIDX" = None  # 경로 테이블 번호

    self.sScriptData: "sBOT_SERVER_SCRIPT_DATA" = None

    self.partyID: "PARTYID" = None  # 파티 아이디
    self.bPartyLeader: "bool" = None  # 파티 리더
    self.vPartyLeaderDistance: "sVECTOR3" = None  # 파티 리더와의 공간 간격
    self.qwCharConditionFlag: "QWORD" = None
    self.hTargetFixedExecuter: "HOBJECT" = None
    self.byImmortalMode: "BYTE" = None
    self.sBotSubData: "sBOT_SUB_DATA" = None


# bot brief
@dataclass  # was a struct
class sBOT_BRIEF:
    self.tblidx: "TBLIDX" = None

    self.curLp: "int" = None
    self.wCurEP: "WORD" = None
    self.maxLp: "int" = None
    self.wMaxEP: "WORD" = None

    self.fLastWalkingSpeed: "float" = None
    self.fLastRunningSpeed: "float" = None
    self.fLastFlyingSpeed: "float" = None
    self.fLastFlyingDashSpeed: "float" = None
    self.fLastFlyingAccelSpeed: "float" = None
    self.wAttackSpeedRate: "WORD" = None

    self.fSkillAnimationSpeedModifier: "float" = None

    self.actionpatternTblIdx: "ACTIONPATTERNTBLIDX" = None  #Combat table in behavior pattern set ID

    self.nicknameTblidx: "TBLIDX" = None
    self.bySizeRate: "BYTE" = None


# bot profile
@dataclass  # was a struct
class sBOT_PROFILE:
    self.vSpawnLoc: "CNtlVector" = None  # 스폰위치
    self.vSpawnDir: "CNtlVector" = None  # 스폰 방향
    self.bySpawnRange: "BYTE" = None  # 랜덤 스폰 거리
    self.wSpawnTime: "WORD" = None  # 스폰 시간 (초)
    self.bySpawnFuncFlag: "BYTE" = None  # 리스폰 여부

    self.byMoveType: "BYTE" = None  # eSPAWN_MOVE_TYPE
    self.byWanderRange: "BYTE" = None  # 배회 거리
    self.byMoveRange: "BYTE" = None  # 한번에 움직이는 거리

    #	BYTE			byMoveDelayTime; // 움직이는 시간 간격
    self.pathTblidx: "TBLIDX" = None  # 경로 테이블 번호

    self.sScriptData: "sBOT_SERVER_SCRIPT_DATA" = None

    self.bPartyLeader: "bool" = None  # 파티 리더
    self.vPartyLeaderDistance: "sVECTOR3" = None  # 리더와의 공간 간격
    self.dwParty_Index: "DWORD" = None

    self.sBotSubData: "sBOT_SUB_DATA" = None

    self.nicknameTblidx: "TBLIDX" = None



#-----------------------------------------------------------------------------------
# Non Player Character ( NPC )
#-----------------------------------------------------------------------------------

# npc data
@dataclass  # was a struct
class sNPC_DATA(sBOT_DATA):
    pass  # TODO(snake): port the rest of this


# npc brief
@dataclass  # was a struct
class sNPC_BRIEF(sBOT_BRIEF):
    self.bIsEnemyPc: "bool" = None


# npc profile
@dataclass  # was a struct
class sNPC_PROFILE(sBOT_PROFILE):
    pass  # TODO(snake): port the rest of this


#-----------------------------------------------------------------------------------
# Monster Character ( MOB )
#-----------------------------------------------------------------------------------

# mob data
@dataclass  # was a struct
class sMOB_DATA(sBOT_DATA):
    self.spawnGroupId: "SPAWNGROUPID" = None


# mob brief
@dataclass  # was a struct
class sMOB_BRIEF(sBOT_BRIEF):
    self.byActualLevel: "BYTE" = None
    self.byBallType: "BYTE" = None  # Whether the mob is not created at the pleasure gulsu Dragon Ball if NtlItem.h cf) eDRAGON_BALL_TYPE

# mob profile
@dataclass  # was a struct
class sMOB_PROFILE(sBOT_PROFILE):
    self.spawnGroupId: "SPAWNGROUPID" = None



#-----------------------------------------------------------------------------------
# Pet Character ( PET )
#-----------------------------------------------------------------------------------

# pet data
@dataclass  # was a struct
class sPET_DATA:
    self.byPetIndex: "BYTE" = None

    self.bySourceType: "BYTE" = None  # eDBO_OBJECT_SOURCE
    self.sourceTblidx: "TBLIDX" = None


# pet brief
@dataclass  # was a struct
class sPET_BRIEF:
    self.bySourceType: "BYTE" = None  # eDBO_OBJECT_SOURCE
    self.sourceTblidx: "TBLIDX" = None
    self.npcTblidx: "TBLIDX" = None

    self.bySizeRate: "BYTE" = None  #new
    self.hOwner: "HOBJECT" = None
    self.fLastRunningSpeed: "float" = None
    self.fLastAttackRange: "float" = None
    self.fSkillAnimationSpeedModifier: "float" = None


# pet profile
@dataclass  # was a struct
class sPET_PROFILE:
    self.bySourceType: "BYTE" = None  # eDBO_OBJECT_SOURCE
    self.sourceTblidx: "TBLIDX" = None
    self.npcTblidx: "TBLIDX" = None

    self.hOwner: "HOBJECT" = None
    self.byAvatarType: "BYTE" = None  # eDBO_AVATAR_TYPE

    self.attribute: "sAVATAR_ATTRIBUTE" = None


#-----------------------------------------------------------------------------------
# Summon Pet Character ( SUMMON PET )
#-----------------------------------------------------------------------------------

# summon pet data
@dataclass  # was a struct
class sSUMMON_PET_DATA(sPET_DATA):
    self.curLP: "int" = None
    self.wCurEP: "WORD" = None

# summon pet brief
@dataclass  # was a struct
class sSUMMON_PET_BRIEF(sPET_BRIEF):
    self.curLp: "int" = None
    self.wCurEP: "WORD" = None
    self.maxLp: "int" = None
    self.wMaxEP: "WORD" = None

    self.wAttackSpeedRate: "WORD" = None
    self.bIsInFreePvpZone: "bool" = None

# summon pet profile
@dataclass  # was a struct
class sSUMMON_PET_PROFILE(sPET_PROFILE):
    self.curLp: "int" = None
    self.wCurEP: "WORD" = None


#-----------------------------------------------------------------------------------
# Summon Pet Character ( ITEM PET )
#-----------------------------------------------------------------------------------

# item pet data
@dataclass  # was a struct
class sITEM_PET_DATA(sPET_DATA):
    self.itemId: "ITEMID" = None

# item pet brief
@dataclass  # was a struct
class sITEM_PET_BRIEF(sPET_BRIEF):
    pass  # TODO(snake): port the rest of this

# item pet profile
@dataclass  # was a struct
class sITEM_PET_PROFILE(sPET_PROFILE):
    pass  # TODO(snake): port the rest of this


#-----------------------------------------------------------------------------------
# CHARACTER DATA ( PC ONLY )
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sPLAYER_DATA:
    self.charId: "CHARACTERID" = None
    self.awchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.sPcShape: "sPC_SHAPE" = None
    self.bIsAdult: "bool" = None
    self.bChangeClass: "bool" = None

    self.sMark: "sDBO_GUILD_MARK" = None
    self.charTitle: "TBLIDX" = None
    self.sDogi: "sDBO_DOGI_DATA" = None
    self.bEmergency: "bool" = None

    self.bIsInFreePvpZone: "bool" = None
    self.bIsScrambleJoinFlag: "bool" = None
    self.bIsScrambleRewardedFlag: "bool" = None
    self.byHasBattleDragonBallBitFlag: "BYTE" = None
    self.mascotTblidx: "TBLIDX" = None
    self.bInvisibleTitle: "bool" = None
    self.bInvisibleCostume: "bool" = None
    self.sMixData: "sHOIPOIMIX_DATA" = None
    self.dwMaxExpInThisLevel: "DWORD" = None

    self.dwTutorialHint: "DWORD" = None

    self.byBindType: "BYTE" = None
    self.bindWorldId: "WORLDID" = None
    self.bindObjectTblidx: "TBLIDX" = None
    self.vBindLoc: "sVECTOR3" = None
    self.vBindDir: "sVECTOR3" = None

    self.dwMapInfoIndex: "DWORD" = None

    self.dwReputation: "DWORD" = None
    self.dwMudosaPoint: "DWORD" = None
    self.dwSpPoint: "DWORD" = None
    self.dwWaguWaguPoints: "DWORD" = None  #points used for the wagu wagu shop. Max 2000
    self.dwNetPy: "DWORD" = None
    self.dwZeniBank: "DWORD" = None
    self.bIsMailAway: "bool" = None

    self.bCombatMode: "bool" = None

#-----------------------------------------------------------------------------------
# QUICKSLOT
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sQUICK_SLOT_DATA:
    self.tblidx: "TBLIDX" = None
    self.bySlot: "BYTE" = None
    self.byType: "BYTE" = None
    self.itemID: "ITEMID" = None
    self.hItem: "HOBJECT" = None

@dataclass  # was a struct
class sQUICK_SLOT_PROFILE:
    self.tblidx: "TBLIDX" = None
    self.bySlot: "BYTE" = None
    self.byType: "BYTE" = None
    self.hItem: "HOBJECT" = None

class eACCEPT_RES_TYPE(IntEnum):
    ACCEPT_RES_TYPE_DENY = 0
    ACCEPT_RES_TYPE_OK = auto()
    ACCEPT_RES_TYPE_CANCEL = auto()


#-----------------------------------------------------------------------------------
# 단축키
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sSHORTCUT_UPDATE_DATA:
    self.byType: "BYTE" = None  # eSHORTCUT_CHANGE_TYPE
    self.wActionID: "WORD" = None
    self.wKey: "WORD" = None

@dataclass  # was a struct
class sSHORTCUT_DATA:
    self.wActionID: "WORD" = None
    self.wKey: "WORD" = None

class eSHORTCUT_CHANGE_TYPE(IntEnum):
    eSHORTCUT_CHANGE_TYPE_ADD = 0
    eSHORTCUT_CHANGE_TYPE_DEL = auto()
    eSHORTCUT_CHANGE_TYPE_UPDATE = auto()

NTL_SHORTCUT_MAX_COUNT = 100
#-----------------------------------------------------------------------------------
# WARFOG
#-----------------------------------------------------------------------------------
# WARFOG FLAG
@dataclass  # was a struct
class sCHAR_WAR_FOG_FLAG:
    self.achWarFogFlag = [None] * NTL_MAX_SIZE_WAR_FOG  # was BYTE[NTL_MAX_SIZE_WAR_FOG]


#-----------------------------------------------------------------------------------
# SERVER CHANGE
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sDBO_SERVER_CHANGE_INFO:
    def __init__(self):
        Init()

    def Init(self) -> None:
        prevServerChannelId = INVALID_SERVERCHANNELID
        destWorldId = INVALID_WORLDID
        destWorldTblidx = INVALID_TBLIDX

    self.prevServerChannelId: "SERVERCHANNELID" = None
    self.destWorldId: "WORLDID" = None
    self.destWorldTblidx: "TBLIDX" = None


#-----------------------------------------------------------------------------------
# Game Mania Time .by Ju-hyeung Lee
#-----------------------------------------------------------------------------------

# from QueryServer
@dataclass  # was a struct
class sGAME_MANIA_TIME_DATA:
    self.dwSetTime: "DWORD" = None
    BYTE abyTimeSlot[GMT_MAX_EFFECT_LIST_SIZE][GMT_MAX_TIME_SLOT_SIZE]

# to client
@dataclass  # was a struct
class sGAME_MANIA_TIME:
    BYTE abyTimeSlot[GMT_MAX_EFFECT_LIST_SIZE][GMT_MAX_TIME_SLOT_SIZE]



#//NEW

#-----------------------------------------------------------------------------------
# TARGET
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sTARGET_INFO:
    self.byDBTblIdx: "BYTE" = None
    self.byArrayIdx: "BYTE" = None
    self.bAtOnceUpdate: "bool" = None

@dataclass  # was a struct
class sTARGET_INFO_ANSWER:
    self.dwIdx: "DWORD" = None
    self.byArrayIdx: "BYTE" = None
    self.nData: "__int64" = None

@dataclass  # was a struct
class sTARGET_INFO_REQUEST:
    self.byDBTblIdx: "BYTE" = None
    self.byArrayIdx: "BYTE" = None
    self.dwAchieTblIdx: "DWORD" = None


# #pragma pack()

class eTIMID_TYPE(IntEnum):
    TIMID_NORMAL = auto()
    TIMID_SPAWN_AREA = auto()
    TIMID_FIGHT_AREA = auto()
    INVALID_TIMID_TYPE = 0xFF

#-----------------------------------------------------------------------------------
# Initialize function for union data
#-----------------------------------------------------------------------------------
def InitBotData(rsBotData) -> None: ...

def InitNpcData(rsNpcData) -> None: ...

def InitMobData(rsMobData) -> None: ...

#-----------------------------------------------------------------------------------
# Copy character state data
#-----------------------------------------------------------------------------------

def CopyCharState(pDest, pSrc) -> None: ...

#-----------------------------------------------------------------------------------
# Scouter
#-----------------------------------------------------------------------------------
def Dbo_CalculatePowerLevel(wLastPhysicalOffence, wLastPhysicalDefence, wLastEnergyOffence, wLastEnergyDefence, wLastAttackRate, wLastDodgeRate, wLastCurseSuccessRate, wLastCurseTolerance, wLastPhysicalCriticalRate, wLastEnergyCriticalRate, wAttackSpeedRate, wLastMaxLp, wLastMaxEp, byLevel, byMobGrade) -> "DWORD": ...

def Dbo_ConvertToAgentRadius(fObjectRadius) -> "float": ...

def Dbo_GetTransformScale(eAspect, byGrade) -> "float": ...  #/< 변신시에 변경 비율을 반환한다.

def CalculateRPBallMaxByLevel(byLevel) -> "BYTE": ...

def GetSafeRetAdd(dwMax, dwCur, dwAdd) -> "DWORD": ...

def Dbo_IncreaseDboLp(oldLp, diff, maxLP) -> "int": ...
def Dbo_DecreaseDboLp(oldLp, diff, maxLP) -> "int": ...
def Dbo_IncreaseDboEp(oldEp, diff, maxEP) -> "WORD": ...
def Dbo_DecreaseDboEp(oldEp, diff, maxEP) -> "WORD": ...
def Dbo_IncreaseDboAp(oldAp, diff, maxAP) -> "int": ...
def Dbo_DecreaseDboAp(oldAp, diff, maxAP) -> "int": ...

def Dbo_GetWeightRateInPercent(dwTotalWeight, dwWeightLimit) -> "float": ...
