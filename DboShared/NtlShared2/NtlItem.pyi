# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlItem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlItem.h` (1755 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿#pragma once
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlSharedDef import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)
from NtlQuest import *  # noqa: F403 (it is fine)
from NtlStringHandler import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------------
# ¾ÆÀÌÅÛ Å¸ÀÔ
#-----------------------------------------------------------------------------------
class eITEM_TYPE(IntEnum):
    ITEM_TYPE_GLOVE = auto()
    ITEM_TYPE_STAFF = auto()
    ITEM_TYPE_GUN = auto()
    ITEM_TYPE_DUAL_GUN = auto()
    ITEM_TYPE_CLAW = auto()
    ITEM_TYPE_AXE = auto()
    ITEM_TYPE_SCROLL = auto()
    ITEM_TYPE_GEM = auto()
    ITEM_TYPE_STICK = auto()
    ITEM_TYPE_SWORD = auto()
    ITEM_TYPE_FAN = auto()
    ITEM_TYPE_WAND = auto()
    ITEM_TYPE_BAZOOKA = auto()
    ITEM_TYPE_BACK_PACK = auto()
    ITEM_TYPE_INSTRUMENT = auto()
    ITEM_TYPE_CLUB = auto()
    ITEM_TYPE_DRUM = auto()
    ITEM_TYPE_MASK = auto()

    ITEM_TYPE_JACKET = auto()
    ITEM_TYPE_PANTS = auto()
    ITEM_TYPE_BOOTS = auto()

    ITEM_TYPE_NECKLACE = auto()
    ITEM_TYPE_EARRING = auto()
    ITEM_TYPE_RING = auto()

    ITEM_TYPE_SCOUTER = auto()
    ITEM_TYPE_SCOUTER_PART = auto()

    ITEM_TYPE_COSTUME = auto()
    ITEM_TYPE_BAG = auto()
    ITEM_TYPE_QUEST = auto()
    ITEM_TYPE_STONE = auto()

    ITEM_TYPE_RECOVER = auto()
    ITEM_TYPE_FOOD = auto()
    ITEM_TYPE_UTILITY = auto()
    ITEM_TYPE_CHARM = auto()
    ITEM_TYPE_CAPSULE = auto()  # vehicle
    ITEM_TYPE_FUEL = auto()
    ITEM_TYPE_JUNK = auto()
    ITEM_TYPE_COLLECTION = auto()
    ITEM_TYPE_WAREHOUSE = auto()  # Ã¢°í Ãß°¡¿ë °¡¹æ¾ÆÀÌÅÛ¿¡ »ç¿ëÇÒ°ÍÀÓ
    ITEM_TYPE_DRAGONBALL = auto()
    ITEM_TYPE_GAMBLE = auto()
    ITEM_TYPE_MATERIAL = auto()  # Á¶ÇÕÀç·á
    ITEM_TYPE_RECIPE = auto()
    ITEM_TYPE_HOIPOIROCK = auto()
    ITEM_TYPE_DOGI = auto()
    ITEM_TYPE_PURE_STONE = auto()
    ITEM_TYPE_BLACK_STONE = auto()
    ITEM_TYPE_NETPYSTORE = auto()
    #new
    ITEM_TYPE_QUICK_TELEPORT = auto()
    ITEM_TYPE_CORE_STONE_NONE = auto()
    ITEM_TYPE_CRESCENT_POPO = auto()
    ITEM_TYPE_PARTY_POPO = auto()
    ITEM_TYPE_SKILL_POINT_RESET = auto()
    ITEM_TYPE_ADD_CHARACTER_PLUS = auto()
    ITEM_TYPE_CHARACTER_NAME_CHANGE = auto()
    ITEM_TYPE_GUILD_NAME_CHANGE = auto()
    ITEM_TYPE_DOGI_DYE = auto()
    ITEM_TYPE_MASCOT_BODY = auto()
    ITEM_TYPE_MASCOT_FOOD = auto()
    ITEM_TYPE_MASCOT_RING = auto()
    ITEM_TYPE_STONE_CORE = auto()
    ITEM_TYPE_STONE_CORE_OLD = auto()
    ITEM_TYPE_SKILL_POINT_RESET_PLUS = auto()
    ITEM_TYPE_COMMERCIAL_BUFF = auto()
    ITEM_TYPE_STONE_CORE_PLUS = auto()
    ITEM_TYPE_COSTUME_SET = auto()
    ITEM_TYPE_COSTUME_HAIR_STYLE = auto()
    ITEM_TYPE_COSTUME_MASK = auto()
    ITEM_TYPE_COSTUME_HAIR_ACCESSORY = auto()
    ITEM_TYPE_COSTUME_BACK_ACCESSORY = auto()
    ITEM_TYPE_SKILL_ONE_POINT_RESET = auto()
    ITEM_TYPE_TMQ_LIMIT_COUNT_PLUS = auto()
    ITEM_TYPE_BATTLE_DUNGEON_TICKET = auto()
    ITEM_TYPE_UPGRADE_STONE_WEAPON = auto()
    ITEM_TYPE_UPGRADE_STONE_ARMOR = auto()
    ITEM_TYPE_GREATER_UPGRADE_STONE_WEAPON = auto()
    ITEM_TYPE_GREATER_UPGRADE_STONE_ARMOR = auto()
    ITEM_TYPE_DOWNGRADE_STONE_WEAPON = auto()
    ITEM_TYPE_DOWNGRADE_STONE_ARMOR = auto()
    ITEM_TYPE_NEW_FOOD = auto()
    ITEM_TYPE_CLOSED_BOX = auto()
    ITEM_TYPE_KEY = auto()
    ITEM_TYPE_EVENT_COIN = auto()
    ITEM_TYPE_UPGRADE_COUPON_WEAPON = auto()
    ITEM_TYPE_UPGRADE_COUPON_ARMOR = auto()
    ITEM_TYPE_UPGRADE_COUPON_FULL = auto()
    ITEM_TYPE_UPGRADED_EXCHANGE_POWDER = auto()
    ITEM_TYPE_SEAL = auto()
    ITEM_TYPE_CHANGE_OPTION_KIT = 89
    ITEM_TYPE_BEAD = auto()  #(item: Dogi Property Ball)
    ITEM_TYPE_DESTROY_BEAD = auto()
    ITEM_TYPE_NEW_MASCOT = auto()
    ITEM_TYPE_EVENT_MASCOT_EXP_FOOD = auto()
    ITEM_TYPE_EVENT_MASCOT_FOOD = auto()
    ITEM_TYPE_EVENT_MASCOT_AUTO_FOOD = auto()
    ITEM_TYPE_MASCOT_SEAL = auto()  # sealed mascot, the mascot is kept in the random options (eMASCOT_SEAL_OPTION)

    ITEM_TYPE_EVENT_MASCOT_CHANGE_SKILL = 97
    ITEM_TYPE_EVENT_MASCOT_LEVELUP = auto()

    ITEM_TYPE_EVENT_SEAL = 100

    ITEM_TYPE_COUNT = auto()
    ITEM_TYPE_UNKNOWN = 0xFF

    ITEM_TYPE_WEAPON_FIRST = ITEM_TYPE_GLOVE
    ITEM_TYPE_WEAPON_LAST = ITEM_TYPE_MASK

    ITEM_TYPE_ARMOR_FIRST = ITEM_TYPE_JACKET
    ITEM_TYPE_ARMOR_LAST = ITEM_TYPE_BOOTS

    ITEM_TYPE_GROUP_WEAPON = 0
    ITEM_TYPE_GROUP_ARMOR = 1
    ITEM_TYPE_GROUP_ETC = 2

    ITEM_TYPE_FIRST = ITEM_TYPE_GLOVE
    ITEM_TYPE_LAST = ITEM_TYPE_COUNT - 1

#-----------------------------------------------------------------------------------
# ÀåÂø ¾ÆÀÌÅÛ Å¸ÀÔ
#-----------------------------------------------------------------------------------
class eEQUIP_TYPE(IntEnum):
    EQUIP_TYPE_MAIN_WEAPON = auto()
    EQUIP_TYPE_SUB_WEAPON = auto()
    EQUIP_TYPE_ARMOR = auto()
    EQUIP_TYPE_SCOUTER = auto()  # Scoute Body ( ½ºÄ«¿ìÅÍ °¡¹æ µé¾î°¡´Â°÷ )
    EQUIP_TYPE_QUEST = auto()
    EQUIP_TYPE_ACCESSORY = auto()
    EQUIP_TYPE_COSTUME = auto()

    EQUIP_TYPE_COUNT = auto()
    EQUIP_TYPE_UNKNOWN = 0xFF

    EQUIP_TYPE_FIRST = EQUIP_TYPE_MAIN_WEAPON
    EQUIP_TYPE_LAST = EQUIP_TYPE_COUNT - 1


#-----------------------------------------------------------------------------------
# ¾ÆÀÌÅÛ µî±Þ
#-----------------------------------------------------------------------------------
class eITEM_RANK(IntEnum):
    ITEM_RANK_NOTHING = auto()
    ITEM_RANK_NORMAL = auto()
    ITEM_RANK_SUPERIOR = auto()
    ITEM_RANK_EXCELLENT = auto()
    ITEM_RANK_RARE = auto()
    ITEM_RANK_LEGENDARY = auto()

    ITEM_RANK_COUNT = auto()

    ITEM_RANK_FIRST = ITEM_RANK_NOTHING
    ITEM_RANK_LAST = ITEM_RANK_COUNT - 1

#-----------------------------------------------------------------------------------
# ¾ÆÀÌÅÛ ¸ðµ¨ Å¸ÀÔ
#-----------------------------------------------------------------------------------
class eITEM_MODEL_TYPE(IntEnum):
    ITEM_MODEL_TYPE_NONE = auto()
    ITEM_MODEL_TYPE_RACE_GENDER = auto()
    ITEM_MODEL_TYPE_RACE_GENDER_SKIN = auto()

    ITEM_MODEL_TYPE_COUNT = auto()
    ITEM_MODEL_TYPE_UNKNOWN = 0xFF

    ITEM_MODEL_TYPE_FIRST = ITEM_MODEL_TYPE_NONE
    ITEM_MODEL_TYPE_LAST = ITEM_MODEL_TYPE_COUNT - 1

#-----------------------------------------------------------------------------------
# ¾ÆÀÌÅÛ ¹é »çÀÌÁî Á¤ÀÇ
#-----------------------------------------------------------------------------------
class eITEM_BAG_SIZE(IntEnum):
    ITEM_BAG_SIZE_4_BY_1 = 4
    ITEM_BAG_SIZE_4_BY_2 = 8
    ITEM_BAG_SIZE_4_BY_3 = 12
    ITEM_BAG_SIZE_4_BY_4 = 16
    ITEM_BAG_SIZE_4_BY_5 = 20
    ITEM_BAG_SIZE_4_BY_6 = 24
    ITEM_BAG_SIZE_4_BY_7 = 28
    ITEM_BAG_SIZE_4_BY_8 = 32
    ITEM_BAG_SIZE_MAX = 32

#-----------------------------------------------------------------------------------
# ¾ÆÀÌÅÛ UPGRADE GRADEÁ¤ÀÇ
#-----------------------------------------------------------------------------------
class eITEM_GRADE_LEVEL(IntEnum):
    ITEM_GRADE_LEVEL_0 = 0
    ITEM_GRADE_LEVEL_1 = auto()
    ITEM_GRADE_LEVEL_2 = auto()
    ITEM_GRADE_LEVEL_3 = auto()
    ITEM_GRADE_LEVEL_4 = auto()

    ITEM_GRADE_LEVEL_INVALID = 0xFF
#-----------------------------------------------------------------------------------
# ÄÁÅ×ÀÌ³Ê Å¸ÀÔ
#-----------------------------------------------------------------------------------
class eCONTAINER_TYPE(IntEnum):
    #DB Table( Item )
    CONTAINER_TYPE_BAGSLOT = auto()  # °¡¹æÀÌ µé¾î°¥°÷ (0~5) °¢°¢ÀÇ °¡¹æÀÌ È°¼ºÈ­
    CONTAINER_TYPE_BAG1 = auto()  # À§ÀÇ BagÀÌ È°¼ºÈ­ µÈ°æ¿ì °¢ °¡¹æ¿¡ µé¾î°¡´Â ÀÎº¥µé...
    CONTAINER_TYPE_BAG2 = auto()
    CONTAINER_TYPE_BAG3 = auto()
    CONTAINER_TYPE_BAG4 = auto()
    CONTAINER_TYPE_BAG5 = auto()

    CONTAINER_TYPE_EQUIP = auto()

    #DB Table(Bank)
    CONTAINER_TYPE_BANKSLOT = auto()
    CONTAINER_TYPE_BANK1 = auto()
    CONTAINER_TYPE_BANK2 = auto()
    CONTAINER_TYPE_BANK3 = auto()
    CONTAINER_TYPE_BANK4 = auto()  #bank slot shared with account

    #DB Table(Guild Bank)
    CONTAINER_TYPE_GUILD1 = auto()
    CONTAINER_TYPE_GUILD2 = auto()
    CONTAINER_TYPE_GUILD3 = auto()


    CONTAINER_TYPE_COUNT = auto()
    CONTAINER_TYPE_NONE = 0xFF

    CONTAINER_TYPE_BAG_FIRST = CONTAINER_TYPE_BAG1
    CONTAINER_TYPE_BAG_LAST = CONTAINER_TYPE_BAG5

    CONTAINER_TYPE_INVEN_FIRST = CONTAINER_TYPE_BAGSLOT
    CONTAINER_TYPE_INVEN_LAST = CONTAINER_TYPE_EQUIP

    CONTAINER_TYPE_BANK_FIRST = CONTAINER_TYPE_BANKSLOT
    CONTAINER_TYPE_BANK_LAST = CONTAINER_TYPE_BANK4

    CONTAINER_TYPE_GUILD_FIRST = CONTAINER_TYPE_GUILD1
    CONTAINER_TYPE_GUILD_LAST = CONTAINER_TYPE_GUILD3

    CONTAINER_TYPE_FIRST = CONTAINER_TYPE_BAGSLOT
    CONTAINER_TYPE_LAST = CONTAINER_TYPE_BANK4


#-----------------------------------------------------------------------------------
# Bag Slot Position
#-----------------------------------------------------------------------------------
class eBAGSLOT_POSITION(IntEnum):
    BAGSLOT_POSITION_BAGSLOT_POSITION_0 = 0
    BAGSLOT_POSITION_BAGSLOT_POSITION_1 = auto()
    BAGSLOT_POSITION_BAGSLOT_POSITION_2 = auto()
    BAGSLOT_POSITION_BAGSLOT_POSITION_3 = auto()
    BAGSLOT_POSITION_BAGSLOT_POSITION_4 = auto()

    BAGSLOT_POSITION_NONE = 0xFF


#-----------------------------------------------------------------------------------
# ÀåÂø ¾ÆÀÌÅÛ ½½·Ô
#-----------------------------------------------------------------------------------
class eEQUIP_SLOT_TYPE(IntEnum):
    EQUIP_SLOT_TYPE_HAND = auto()
    EQUIP_SLOT_TYPE_SUB_WEAPON = auto()
    EQUIP_SLOT_TYPE_JACKET = auto()
    EQUIP_SLOT_TYPE_PANTS = auto()
    EQUIP_SLOT_TYPE_BOOTS = auto()
    EQUIP_SLOT_TYPE_SCOUTER = auto()
    EQUIP_SLOT_TYPE_QUEST = auto()
    EQUIP_SLOT_TYPE_NECKLACE = auto()
    EQUIP_SLOT_TYPE_EARRING_1 = auto()
    EQUIP_SLOT_TYPE_EARRING_2 = auto()
    EQUIP_SLOT_TYPE_RING_1 = auto()
    EQUIP_SLOT_TYPE_RING_2 = auto()
    EQUIP_SLOT_TYPE_COSTUME_SET = auto()
    EQUIP_SLOT_TYPE_COSTUME_HAIR_STYLE = auto()
    EQUIP_SLOT_TYPE_COSTUME_MASK = auto()
    EQUIP_SLOT_TYPE_COSTUME_HAIR_ACCESSORY = auto()
    EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY = auto()

    EQUIP_SLOT_TYPE_COUNT = auto()
    EQUIP_SLOT_TYPE_UNKNOWN = 0xFF

    EQUIP_SLOT_TYPE_FIRST = EQUIP_SLOT_TYPE_HAND
    EQUIP_SLOT_TYPE_LAST = EQUIP_SLOT_TYPE_COUNT - 1

class eEQUIP_SLOT_FLAG(IntEnum):
    EQUIP_SLOT_FLAG_HAND = (0x01 << EQUIP_SLOT_TYPE_HAND)
    EQUIP_SLOT_FLAG_SUB_WEAPON = (0x01 << EQUIP_SLOT_TYPE_SUB_WEAPON)
    EQUIP_SLOT_FLAG_JACKET = (0x01 << EQUIP_SLOT_TYPE_JACKET)
    EQUIP_SLOT_FLAG_PANTS = (0x01 << EQUIP_SLOT_TYPE_PANTS)
    EQUIP_SLOT_FLAG_BOOTS = (0x01 << EQUIP_SLOT_TYPE_BOOTS)
    EQUIP_SLOT_FLAG_SCOUTER = (0x01 << EQUIP_SLOT_TYPE_SCOUTER)
    EQUIP_SLOT_FLAG_QUEST = (0x01 << EQUIP_SLOT_TYPE_QUEST)
    EQUIP_SLOT_FLAG_NECKLACE = (0x01 << EQUIP_SLOT_TYPE_NECKLACE)
    EQUIP_SLOT_FLAG_EARRING_1 = (0x01 << EQUIP_SLOT_TYPE_EARRING_1)
    EQUIP_SLOT_FLAG_EARRING_2 = (0x01 << EQUIP_SLOT_TYPE_EARRING_2)
    EQUIP_SLOT_FLAG_RING_1 = (0x01 << EQUIP_SLOT_TYPE_RING_1)
    EQUIP_SLOT_FLAG_RING_2 = (0x01 << EQUIP_SLOT_TYPE_RING_2)
    EQUIP_SLOT_FLAG_COSTUME_SET = (0x01 << EQUIP_SLOT_TYPE_COSTUME_SET)
    EQUIP_SLOT_FLAG_COSTUME_HAIR_STYLE = (0x01 << EQUIP_SLOT_TYPE_COSTUME_HAIR_STYLE)
    EQUIP_SLOT_FLAG_COSTUME_MASK = (0x01 << EQUIP_SLOT_TYPE_COSTUME_MASK)
    EQUIP_SLOT_FLAG_COSTUME_HAIR_ACCESSORY = (0x01 << EQUIP_SLOT_TYPE_COSTUME_HAIR_ACCESSORY)
    EQUIP_SLOT_FLAG_COSTUME_BACK_ACCESSORY = (0x01 << EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY)

#-----------------------------------------------------------------------------------
# CostumeÀ» Âø¿ëÇÏ°Å³ª ¹þÀ»¶§ Ä³¸¯ÅÍ¿¡¼­ °¢°¢ detach, attachÀÌ µÇ¾î¾ß ÇÒ Itemµé¿¡
# ´ëÇØ BitFlagSetÀ» È°¿ëÇÏµµ·Ï ÇÏ¸ç ´ÙÀ½Àº ±âÈ¹ÆÄÆ®¿¡ BitFlagToolÀ» ÀÌ¿ëÇÏ¿© SetÀ»
# ¸¸µé¶§ ÇÊ¿äÇÑ »ó¼ö°ªÀ» Á¤ÀÇÇÏ¸ç ÇÁ·Î±×·¥¿¡¼­ È®ÀÎÇÒ¼ö ÀÖ´Â ½Ç FLAG¿¡ ´ëÇØ¼­´Â
# 0x01À» SHIFTÇÏ¿© »ç¿ëÇÑ´Ù. °í·Î 32°³±îÁö¸¸ Ãß°¡¼öÁ¤µÉ¼ö ÀÖÀ¸¸ç Ãß°¡¼öÁ¤»çÇ×¿¡
# ´ëÇØ¼­´Â ¸Å¿ì ÁÖÀÇ¸¦ ¿äÇÑ´Ù.
#
# 2008.03.24 ¿ìµð
#-----------------------------------------------------------------------------------
class eCOSTUME_BITFLAG_SLOT_TYPE(IntEnum):
    eCBST_JACKET = auto()
    eCBST_PANTS = auto()
    eCBST_BOOTS = auto()
    eCBST_TWO_HAND = auto()
    eCBST_SUB_WEAPON_BACK = auto()
    eCBST_HEAD = auto()
    eCBST_FACE = auto()
    eCBST_SCOUTER_AT_EYE = auto()

class eCOSTUME_BITFLAG_SLOT_TYPE_SHIFT(IntEnum):
    eCBSTS_JACKET = 0x01 << eCBST_JACKET
    eCBSTS_PANTS = 0x01 << eCBST_PANTS
    eCBSTS_BOOTS = 0x01 << eCBST_BOOTS
    eCBSTS_TWO_HAND = 0x01 << eCBST_TWO_HAND
    eCBSTS_SUB_WEAPON_BACK = 0x01 << eCBST_SUB_WEAPON_BACK
    eCBSTS_HEAD = 0x01 << eCBST_HEAD
    eCBSTS_FACE = 0x01 << eCBST_FACE
    eCBSTS_SCOUTER_AT_EYE = 0x01 << eCBST_SCOUTER_AT_EYE

#-----------------------------------------------------------------------------------
# Items Table Type
#-----------------------------------------------------------------------------------
class eITEM_TABLE_TYPE(IntEnum):
    ITEM_TABLE_TYPE_ITEM = auto()
    ITEM_TABLE_TYPE_BANK = auto()
    ITEM_TABLE_TYPE_BANK_PUBLIC = auto()
    ITEM_TABLE_TYPE_GUILD_BANK = auto()

    ITEM_TABLE_TYPE_NONE = 0xFF

    ITEM_TABLE_TYPE_FIRST = ITEM_TABLE_TYPE_ITEM
    ITEM_TABLE_TYPE_LAST = ITEM_TABLE_TYPE_NONE - 1

#-----------------------------------------------------------------------------------
# Bank Item Table Type
#-----------------------------------------------------------------------------------
class eBANK_TABLE_TYPE(IntEnum):
    BANK_TABLE_TYPE_BASIC = auto()
    BANK_TABLE_TYPE_ADD1 = auto()
    BANK_TABLE_TYPE_ADD2 = auto()
    BANK_TABLE_TYPE_PUBLIC = auto()

    BANK_TABLE_TYPE_NONE = 0xFF

    BANK_TABLE_TYPE_FIRST = BANK_TABLE_TYPE_BASIC
    BANK_TABLE_TYPE_LAST = BANK_TABLE_TYPE_PUBLIC

#-----------------------------------------------------------------------------------
# Item Quality Options
#-----------------------------------------------------------------------------------
class eOPTION_QUALITY(IntEnum):
    OPTION_QUALITY_SUPERIOR = auto()
    OPTION_QUALITY_EXCELLENT = auto()
    OPTION_QUALITY_RARE = auto()
    OPTION_QUALITY_LEGENDARY = auto()
    OPTION_QUALITY_SET = auto()

    OPTION_QUALITY_COUNT = auto()
    OPTION_QUALITY_UNKNOWN = 0xFF

    OPTION_QUALITY_FIRST = OPTION_QUALITY_SUPERIOR
    OPTION_QUALITY_LAST = OPTION_QUALITY_COUNT - 1
#-----------------------------------------------------------------------------------
# Function item type
#-----------------------------------------------------------------------------------
class eITEM_FUNC_TYPE(IntEnum):
    ITEM_FUNC_TYPE_MAIN_WEAPON_OFF = auto()
    ITEM_FUNC_TYPE_TRADE_FORBIDDEN = auto()
    ITEM_FUNC_TYPE_STORE_FORBIDDEN = auto()
    ITEM_FUNC_TYPE_SELL_FORBIDDEN = auto()
    ITEM_FUNC_TYPE_DELETE_FORBIDDEN = auto()
    ITEM_FUNC_TYPE_SOCKET_ON = auto()
    ITEM_FUNC_TYPE_SELECT_OPTION_ON = auto()
    ITEM_FUNC_TYPE_NEED_LEVEL_CHECK_OFF = auto()

class eITEM_FUNC_BIT_FLAG(IntEnum):  # wFuncionBitFlag in sITEM_TBLDAT
    ITEM_FUNC_BIT_FLAG_MAIN_WEAPON_OFF = 0x01 << ITEM_FUNC_TYPE_MAIN_WEAPON_OFF
    ITEM_FUNC_BIT_FLAG_TRADE_FORBIDDEN = 0x01 << ITEM_FUNC_TYPE_TRADE_FORBIDDEN  # trade forbidden
    ITEM_FUNC_BIT_FLAG_STORE_FORBIDDEN = 0x01 << ITEM_FUNC_TYPE_STORE_FORBIDDEN  # warehouse forbidden
    ITEM_FUNC_BIT_FLAG_SELL_FORBIDDEN = 0x01 << ITEM_FUNC_TYPE_SELL_FORBIDDEN  # sell forbidden
    ITEM_FUNC_BIT_FLAG_DELETE_FORBIDDEN = 0x01 << ITEM_FUNC_TYPE_DELETE_FORBIDDEN  # delete forbidden
    ITEM_FUNC_BIT_FLAG_SOCKET_ON = 0x01 << ITEM_FUNC_TYPE_SOCKET_ON
    ITEM_FUNC_BIT_FLAG_OPTION_ON = 0x01 << ITEM_FUNC_TYPE_SELECT_OPTION_ON
    ITEM_FUNC_BIT_FLAG_NEED_LEVEL_CHECK_OFF = 0x01 << ITEM_FUNC_TYPE_NEED_LEVEL_CHECK_OFF

#-----------------------------------------------------------------------------------
# °´Ã¼ ¾÷µ¥ÀÌÆ® Å¸ÀÔ (ÇöÀç ¼­¹ö ³»ºÎ¿ë)
#-----------------------------------------------------------------------------------
class eSTUFF_UPDATE_TYPE(IntEnum):
    STUFF_UPDATE_INCREASE = auto()
    STUFF_UPDATE_DECREASE = auto()
    STUFF_UPDATE_REPLACE = auto()
    STUFF_UPDATE_INVALID = 0xFF

#-----------------------------------------------------------------------------------
# When use item. CoolTime Group
#-----------------------------------------------------------------------------------
class eITEM_COOL_TIME_GROUP(IntEnum):
    ITEM_COOL_TIME_GROUP_DH_LP = 0
    ITEM_COOL_TIME_GROUP_DH_EP = auto()
    ITEM_COOL_TIME_GROUP_HOT_LP = auto()
    ITEM_COOL_TIME_GROUP_HOT_EP = auto()
    ITEM_COOL_TIME_GROUP_DH_RESCUE = auto()
    ITEM_COOL_TIME_GROUP_DH_POISON = auto()
    ITEM_COOL_TIME_GROUP_DH_STOMACHACHE = auto()
    ITEM_COOL_TIME_GROUP_TELEPORT = auto()
    ITEM_COOL_TIME_GROUP_CB_OFFENCE = auto()
    ITEM_COOL_TIME_GROUP_CB_DEFENCE = auto()
    ITEM_COOL_TIME_GROUP_HOT_FOOD = auto()
    ITEM_COOL_TIME_GROUP_HOT_DRINK = auto()

    ITEM_COOL_TIME_GROUR_MASCOT_FOOT = auto()
    ITEM_COOL_TIME_GROUP_GIFT_BOX = auto()
    ITEM_COOL_TIME_GROUP_TMQ_TIME_PLUS = auto()
    ITEM_COOL_TIME_GROUP_HLS_SKILL = auto()
    ITEM_COOL_TIME_GROUP_EVENT_COIN_PLUS = auto()
    ITEM_COOL_TIME_GROUP_LINGER_LP = auto()
    ITEM_COOL_TIME_GROUP_LINGER_EP = auto()
    ITEM_COOL_TIME_GROUP_UNKNOWN = auto()
    ITEM_COOL_TIME_GROUP_UNKNOWN2 = auto()
    ITEM_COOL_TIME_GROUP_UNKNOWN3 = auto()  #bitter tea

    ITEM_COOL_TIME_GROUP_COUNT = auto()

    ITEM_COOL_TIME_GROUP_FIRST = ITEM_COOL_TIME_GROUP_DH_LP
    ITEM_COOL_TIME_GROUP_LAST = ITEM_COOL_TIME_GROUP_COUNT - 1

class eITEM_PROCESS_TYPE(IntEnum):
    ITEM_PROCESS_USEITEM = 0  # Item Use¿¡ ÀÇÇØ »ç¿ë ReplaceµÊ [7/23/2008 SGpro]
    ITEM_PROCESS_DISASSEMBLE = auto()

    ITEM_PROCESS_TYPE_COUNT = auto()

    ITEM_PROCESS_TYPE_FIRST = ITEM_PROCESS_USEITEM
    ITEM_PROCESS_TYPE_LAST = ITEM_PROCESS_TYPE_COUNT - 1

#-----------------------------------------------------------------------------------
# recipe types
#-----------------------------------------------------------------------------------
class eRECIPE_TYPE(IntEnum):
    eRECIPE_TYPE_NORMAL = auto()
    eRECIPE_TYPE_MAINWEAPON = auto()
    eRECIPE_TYPE_CLOTH_ARMOR = auto()
    eRECIPE_TYPE_ACCESSORY = auto()
    eRECIPE_TYPE_TECH_ARMOR = auto()
    eRECIPE_TYPE_SUBWEAPON = auto()

    eRECIPE_TYPE_COUNT = auto()

    eRECIPE_INVALID = 0xFF

#-----------------------------------------------------------------------------------
# hoi poi crafting result
#-----------------------------------------------------------------------------------
class eHOIPOI_MIX_RESULT(IntEnum):
    HOIPOI_MIX_RESULT_FAIL = auto()
    HOIPOI_MIX_RESULT_SUCCESS = auto()
    HOIPOI_MIX_RESULT_GREAT_SUCCESS = auto()

    HOIPOI_MIX_RESULT_COUNT = auto()

    HOIPOI_MIX_RESULT_INVALID = 0xFF

#-----------------------------------------------------------------------------------
# ¾ÆÀÌÅÛ ±¸¸Å½Ã ÇÊ¿äÇÑ ±ÇÇÑ
#-----------------------------------------------------------------------------------
class eITEM_NEED_FUNCTION(IntEnum):
    ITEM_NEED_FUNCTION_FOUNDATION = auto()  # µµÀå¼³¸³
    ITEM_NEED_FUNCTION_MAKING_DOGI = auto()  # µµº¹Á¦ÀÛ
    ITEM_NEED_FUNCTION_BUYING_VEHICLE = auto()  # Å»°Í±¸¸Å
    ITEM_NEED_FUNCTION_BUYING_MANUAL = auto()  # ±³º»±¸¸Å

    ITEM_NEED_FUNCTION_FIRST = ITEM_NEED_FUNCTION_FOUNDATION
    ITEM_NEED_FUNCTION_LAST = ITEM_NEED_FUNCTION_BUYING_MANUAL

class eCOMMON_POINT_TYPE(IntEnum):
    eCOMMON_POINT_TYPE_ZENI = auto()
    eCOMMON_POINT_TYPE_NETPY = auto()
    eCOMMON_POINT_TYPE_CASHSHOP = auto()


#-----------------------------------------------------------------------------------
# ¾ÆÀÌÅÛ °ü·Ã Á¤ÀÇ
#-----------------------------------------------------------------------------------
NTL_DEF_ITEM_ATTACK_SPEEED = 1000  # ITEM ATTACK SPEED

NTL_MAX_SYSTEM_EFFECT_COUNT = 4

NTL_MAX_OPTION_COUNT = 21  # 옵션아이템의 선별 옵션 최대 갯수 / Maximum number of optional items for option items

NTL_DEF_LUCKY_CHANCE_RATE = 10  # 럭키 드랍시에 올라가는 드랍 배율 / Drop rate on Lucky Drop City

NTL_MAX_MERCHANT_COUNT = 36  # 상점탭에 전시하는 최대갯수 / The maximum number to display in the Store tab

NTL_MAX_SUPERIOR_DROP = 18  # Superior 아이템 드랍 최대수 / Superior Item Drop Maximum

NTL_MAX_LEGENDARY_DROP = 18  # 유니크 아이템 드랍 최대수 / Unique Item Drop Maximum

NTL_MAX_NORMAL_DROP = 18  # 노말 아이템 드랍 최대수 / Normal Item Drop Maximum Number

NTL_MAX_EXCELLENT_DROP = 18  # 엑설런트 아이템 드랍 최대수 / Excellent Item Drop Maximum

NTL_MAX_EACH_DROP = 12  # 이치 아이템 드랍 최대수 / Ichiba Item Drop Maximum

NTL_MAX_TYPE_DROP = 12  # 타입 아이템 드랍 최대수 / Maximum number of item drop items

NTL_MAX_DROP_TABLE_SELECT = 8  # 아이템 드랍 택일 최대수 / Maximum number of item drops

NTL_MAX_DROP_TABLE_RATE_COUNT = 8

NTL_MAX_IDENTIFY_DROP_RATE = 10  # Unidentifyed drop probability (%)

NTL_TICK_OF_DROP_OWNNER = 40000

NTL_TICK_OF_DROP_DISAPPEAR = 60000

NTL_TICK_OF_BATTLE_DRAGONBALL_DISAPPEAR = 54

NTL_MAX_MERCHANT_TAB_COUNT = 6

NTL_DEF_OPTION_LEVEL_COUNT = 20  # 100Level 일 경우 5렙으로 20구간 / 20 levels for 5 levels

NTL_MAX_EFFECT_IN_ITEM = 2  # 아이템이 가질 수 있는 system effect의 최대 갯수 / The maximum number of system effects an item can have

NTL_MAX_OPTION_IN_ITEM = 2  # Maximum number of items that can have Option

NTL_MAX_RANDOM_OPTION_IN_ITEM = 8

NTL_MAX_MERCHANT_DISTANCE = 3.0  # 아이템 상인간의 허용 최대 거리

NTL_MAX_MERCHANT_DISTANCE_EXTRA = 1.0  # 아이템 상인간의 허용 최대 거리의 오차 범위(for sync.) / Tolerance range of maximum allowable distance between item traders (for sync.)

NTL_MAX_NAMEKAN_DISTANCE = 15.0  # 아이템 나메칸사인의 허용 최대 거리 / Maximum allowable distance of items or mechansign

NTL_MAX_BUS_DISTANCE = 20.0  # PC BUS의 허용 최대 거리

NTL_MAX_LOOTING_DISTANCE = 15.0  # pick up distance

NTL_MAX_LOOTING_DISTANCE_EXTRA = 1.0  #pick up distance bonus

NTL_MAX_OBJECT_DISTANCE = 5.0  # 아이템이나 제니를 주울 때의 허용 최대 거리 / Maximum allowable distance when picking items or jenni

NTL_MAX_OBJECT_DISTANCE_EXTRA = 1.0  # 아이템이나 제니를 주울 때의 허용 최대 거리의 오차 범위(for sync.) / The tolerance range of the maximum distance allowed when picking up an item or jenny (for sync.)

NTL_DUR_UNKNOWN = 0xFF

NTL_UNIDENTIFY_LEGNEDARY_RATE = 50

NTL_UNIDENTIFY_RARE_RATE = 30

NTL_UNIDENTIFY_EXCELLENT_RATE = 20

NTL_UNIDENTIFY_SUPERIOR_RATE = 10

NTL_UNIDENTIFY_NORMAL_RATE = 5

NTL_ITEM_MAX_GRADE = 15

NTL_ITEM_COUNT_GRADE = 5

NTL_ITEM_UPGRADE_EQUIP_COUNT = 5  # Cheat 로 올릴 장비의 총 갯수 / Total number of equipments to raise with Cheat

NTL_ITEM_OPTION_BIND_LEVEL = 5  #  옵션을 붙일때 쓰일 나눌 구간 / Split section to use when attaching option

NTL_ITEM_ALL_USE_FLAG = 0xFFFFFFFF

NTL_UNSTACKABLE_ITEM_COUNT = 1

NTL_ITEM_MAX_DRAGONBALL = 7

NTL_ITEM_MAX_BALL = 9  # 드롭,정크 볼 포함 / Drop, junk ball included

DBO_ITEM_CLASS_DEFENCE_BONUS_IN_PERCENT = 20.0  # 직업별 방어구의 특화 보너스 / Special bonuses for occupation armor

NTL_ITEM_MAX_UPGRADE_POSITION = 14

NTL_SHOP_ITEM_IDENTIFY_ZENNY = 100

NTL_ITEM_RECIPE_MAX_COUNT = 200

NTL_ITEM_RECIPE_NEED_ITEM_COUNT = 20

DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM = 5
DBO_MAX_COUNT_RECIPE_CREATE_ITEM = 3

DBO_HOIPOIMIX_CASH_RATE_MIN = 50

DBO_HOIPOIMIX_CASH_RATE_MAX = 200

DBO_HOIPOIMIX_MIX_LEVEL_MAX = 35

ITEM_DISASSEMBLE_MAX_RESULT = 3

ITEM_BULK_CREATE_COUNT = 5
ITEM_BULK_DELETE_COUNT = 5
ITEM_BULK_UPDATE_COUNT = 10

#table
DBO_MAX_LENGTH_ITEM_NAME_TEXT = 64
DBO_MAX_LENGTH_ITEM_ICON_NAME = 32
DBO_MAX_LENGTH_ITEM_MODEL_NAME = 32
DBO_MAX_LENGTH_ITEM_SUBWEAPON_ACT_MODEL_NAME = 32

DBO_MAX_BACK_PACK_COUNT = 4

DBO_BLANK_DRAGON_BALL_IDX = 19988


#-----------------------------------------------------------------------------------
# NEW NEW NEW 4.12.2014
#-----------------------------------------------------------------------------------
# #pragma pack(1)

@dataclass  # was a struct
class sITEM_RANDOM_OPTION:
    self.wOptionIndex: "WORD" = None
    self.optionValue: "int" = None

@dataclass  # was a struct
class sITEM_RANDOM_OPTION_SET:
    def __init__(self):
        Init()

    def Init(self) -> None:
        for i in range(0, NTL_MAX_RANDOM_OPTION_IN_ITEM):
            aRandomOptions[i].optionValue = -1
            aRandomOptions[i].wOptionIndex = INVALID_WORD

    def SetRandomOption(self, byPos, nValue) -> None:
        aRandomOptions[byPos].optionValue = nValue

    def SetRandomOption(self, byPos, wOptionIndex, nValue) -> None:
        aRandomOptions[byPos].wOptionIndex = wOptionIndex
        aRandomOptions[byPos].optionValue = nValue

    def GetRandomOption(self, byPos) -> "sITEM_RANDOM_OPTION":
        return aRandomOptions[byPos]

    self.aRandomOptions = [None] * NTL_MAX_RANDOM_OPTION_IN_ITEM  # was sITEM_RANDOM_OPTION[NTL_MAX_RANDOM_OPTION_IN_ITEM]

@dataclass  # was a struct
class sITEM_OPTION_SET:
    def Init(self) -> None:
        memset(aOptionTblidx, INVALID_TBLIDX, len(aOptionTblidx))
        for i in range(0, NTL_MAX_RANDOM_OPTION_IN_ITEM):
            aRandomOption[i].optionValue = -1
            aRandomOption[i].wOptionIndex = INVALID_WORD
    def SetOption(self, byPos, option) -> None:
        aOptionTblidx[byPos] = option
    def SetItemOption(self, byPos, wOptionIndex, nValue) -> None:
        aRandomOption[byPos].wOptionIndex = wOptionIndex
        aRandomOption[byPos].optionValue = nValue
    def GetRandomOption(self, byPos) -> "sITEM_RANDOM_OPTION":
        return aRandomOption[byPos]
    def GetRandomOptionIndex(self, byPos) -> "WORD":
        return aRandomOption[byPos].wOptionIndex
    def GetRandomOptionValue(self, byPos) -> "int":
        return aRandomOption[byPos].optionValue

    self.aOptionTblidx = [None] * NTL_MAX_OPTION_IN_ITEM  # was TBLIDX[NTL_MAX_OPTION_IN_ITEM]
    self.aRandomOption = [None] * NTL_MAX_RANDOM_OPTION_IN_ITEM  # was sITEM_RANDOM_OPTION[NTL_MAX_RANDOM_OPTION_IN_ITEM]
@dataclass  # was a struct
class sITEM_RANDOM_OPTION_CHECK_DATA:
    self.byItemSearchTableType: "BYTE" = None
    self.byRank: "BYTE" = None
    self.itemId: "TBLIDX" = None
    self.charId: "CHARACTERID" = None
    self.mailId: "MAILID" = None
    self.tblidx: "TBLIDX" = None
    self.sItemRandomOptionSet: "sITEM_RANDOM_OPTION_SET" = None
@dataclass  # was a struct
class sITEM_DB_RANDOM_OPTION:
    self.nOptionIndex: "int" = None
    self.optionValue: "int" = None
@dataclass  # was a struct
class sITEM_OPTION_DB_SET:
    self.aOptionTblidx = [None] * NTL_MAX_OPTION_IN_ITEM  # was TBLIDX[NTL_MAX_OPTION_IN_ITEM]
    self.aRandomOption = [None] * NTL_MAX_RANDOM_OPTION_IN_ITEM  # was sITEM_DB_RANDOM_OPTION[NTL_MAX_RANDOM_OPTION_IN_ITEM]


# marketplace
@dataclass  # was a struct
class sTENKAICHIDAISIJYOU_DATA:
    self.charId: "CHARACTERID" = None
    self.nItem: "QWORD" = None
    self.byTabType: "BYTE" = None
    self.byItemType: "BYTE" = None
    self.byItemLevel: "BYTE" = None
    self.awchItemName = [None] * DBO_MAX_LENGTH_ITEM_NAME_TEXT + 1  # was WCHAR[DBO_MAX_LENGTH_ITEM_NAME_TEXT + 1]
    self.awchSeller = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.dwPrice: "DWORD" = None
    self.nStartSellTime: "DBOTIME" = None
    self.nEndSellTime: "DBOTIME" = None
    self.itemId: "ITEMID" = None
    self.itemNo: "TBLIDX" = None
    self.byCount: "BYTE" = None
    self.dwNeed_Class_Bit_Flag: "DWORD" = None
    self.byRank: "BYTE" = None
    self.byGrade: "BYTE" = None
    self.byCurrentDurability: "BYTE" = None
    self.byBattleAttribute: "BYTE" = None
    self.awchMaker = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.sOptionSet: "sITEM_OPTION_SET" = None
    self.nUseEndTime: "DBOTIME" = None
    self.byRestrictState: "BYTE" = None

# marketplace
@dataclass  # was a struct
class sTENKAICHIDAISIJYOU_DATA_CLIENT:  # data for packet
    self.nItem: "QWORD" = None
    self.byTabType: "BYTE" = None
    self.byItemType: "BYTE" = None
    self.byItemLevel: "BYTE" = None
    self.awchSeller = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.dwPrice: "DWORD" = None
    self.nStartSellTime: "DBOTIME" = None
    self.nEndSellTime: "DBOTIME" = None
    self.itemNo: "TBLIDX" = None
    self.byCount: "BYTE" = None
    self.dwNeed_Class_Bit_Flag: "DWORD" = None
    self.byRank: "BYTE" = None
    self.byGrade: "BYTE" = None
    self.byCurrentDurability: "BYTE" = None
    self.byBattleAttribute: "BYTE" = None
    self.awchMaker = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.sOptionSet: "sITEM_OPTION_SET" = None
    self.nUseEndTime: "DBOTIME" = None
    self.byRestrictState: "BYTE" = None

# #pragma pack()


@dataclass  # was a struct
class sDROP_ITEM_ETC_INFO:
    self.hInitialOwner: "HOBJECT" = None
    self.vMobSpawnLoc: "sVECTOR3" = None
    self.partyId: "PARTYID" = None
    self.worldId: "TBLIDX" = None

@dataclass  # was a struct
class sSELL_ITEM_INFO:
    self.idxItemTbl: "TBLIDX" = None
    self.dwPrice: "DWORD" = None

@dataclass  # was a struct
class sSHOP_BUY_CART:
    self.byMerchantTab: "BYTE" = None
    self.byItemPos: "BYTE" = None
    self.byStack: "BYTE" = None
@dataclass  # was a struct
class sSHOP_SELL_CART:
    self.byPlace: "BYTE" = None
    self.byPos: "BYTE" = None
    self.byStack: "BYTE" = None

@dataclass  # was a struct
class sEMPTY_INVEN:
    self.byPlace: "BYTE" = None
    self.byPos: "BYTE" = None


#-----------------------------------------------------------------------------------
# ¼îÇÎÄ«Æ® ±¸Á¶Ã¼
#-----------------------------------------------------------------------------------

# #pragma pack(1)

@dataclass  # was a struct
class sSHOP_BUY_INVEN:
    self.byPlace: "BYTE" = None
    self.byPos: "BYTE" = None
    self.byStack: "BYTE" = None
    self.tblItem: "TBLIDX" = None
    self.byRank: "BYTE" = None
    self.byCurrentDurability: "BYTE" = None
    self.byGrade: "BYTE" = None
    self.byRestrictState: "BYTE" = None  # eITEM_RESTRICT_STATE_TYPE
    self.awchMaker = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # Á¦ÀÛÀÚ

    self.sOptionSet: "sITEM_OPTION_SET" = None

    self.byDurationType: "BYTE" = None  #eDURATIONTYPE
    self.nUseStartTime: "DBOTIME" = None  # ÀÎº¥Åä¸®¿¡ µé¾î¿Â ³¯Â¥
    self.nUseEndTime: "DBOTIME" = None  # »ç¿ë¸¸·á ±â°£
# #pragma pack()
@dataclass  # was a struct
class sSHOP_SELL_INVEN:
    self.itemID: "ITEMID" = None
    self.byStack: "BYTE" = None
    self.byPlace: "BYTE" = None
    self.byPos: "BYTE" = None


#-----------------------------------

@dataclass  # was a struct
class sINVEN_SLOT:
    self.byPlace: "BYTE" = None
    self.byPos: "BYTE" = None

@dataclass  # was a struct
class sITEMID_SLOT(sINVEN_SLOT):
    self.hItem: "HOBJECT" = None
    self.itemId: "ITEMID" = None

@dataclass  # was a struct
class sHITEM_SLOT(sINVEN_SLOT):
    self.hItem: "HOBJECT" = None

# query¿ÍÀÇ Åë½Å¿¡¼­ »ç¿ë
@dataclass  # was a struct
class sITEM_MOVE_DATA:
    self.sSrc: "sITEMID_SLOT" = None
    self.sDest: "sITEMID_SLOT" = None

# client¿ÍÀÇ Åë½Å¿¡¼­ »ç¿ë
@dataclass  # was a struct
class sITEM_MOVE_INFO:
    self.sSrc: "sHITEM_SLOT" = None  # ÀÌµ¿ÇÒ ¾ÆÀÌÅÛ°ú ÀÌµ¿ÇÒ ¾ÆÀÌÅÛÀÌ ÀÖ´Â À§Ä¡.
    self.sDest: "sHITEM_SLOT" = None  # ¸ñÀûÁö¿¡ ÀÌ¹Ì ÀÖ´Â ¾ÆÀÌÅÛ°ú ¸ñÀûÁöÀÇ À§Ä¡


#-----------------------------------------------------------------------------------
# ÀÎº¥Åä¸® °Ë»ç Å¸ÀÔ (¼­¹ö ³»ºÎ¿ë)
#-----------------------------------------------------------------------------------

#-----------------------------------------------------------------------------------
# ÀÎº¥Åä¸® °ü·Ã Á¤ÀÇ
#-----------------------------------------------------------------------------------
NTL_MAX_BAGSLOT_COUNT = 5  # °¡¹æ ½½·ÔÀÇ °³¼ö

NTL_MAX_BANKSLOT_COUNT = 4  # Ã¢°í ½½·ÔÀÇ °³¼ö

NTL_MAX_GUILD_BANK_COUNT = 3  # ±æµå Ã¢°í °³¼ö

NTL_MAX_EQUIP_ITEM_SLOT = EQUIP_SLOT_TYPE_COUNT

NTL_MAX_ITEM_SLOT = 16  # ½½·ÔÀÇ ÃÖ´ë Å©±â

NTL_MAX_BAG_ITEM_SLOT = 32  # °¡¹æÀÇ ÃÖ´ë Å©±â old 16 / new 32

DBO_ITEM_IN_BAG_COUNT_PER_PACKET = 25  #new

NTL_MAX_SCOUTER_ITEM_SLOT = 16  # ½ºÄ«¿ìÅÍ °¡¹æÀÇ ÃÖ´ë Å©±â

NTL_MAX_BANK_ITEM_SLOT = 16  # ÀºÇàÀÇ ÃÖ´ë Å©±â

NTL_MAX_GUILD_ITEM_SLOT = 32  # ±æµå Ã¢°íÀÇ ÀÎº¥ ÃÖ´ë Å©±â old 16 / new 32

NTL_MAX_NETPYSTORE_ITEM_SLOT = 16  #Netpy StoreÀÇ ÀÎº¥ ÃÖ´ë Å©±â

NTL_MAX_COUNT_GUILD_HAVE_TOTAL_ITEM = NTL_MAX_GUILD_BANK_COUNT * NTL_MAX_GUILD_ITEM_SLOT  # ±æµå Ã¢°íÀÇ ÃÖ´ë Å©±â

NTL_MAX_BUY_SHOPPING_CART = 12  # ¼îÇÎÄ«Æ®ÀÇ »ì¼öÀÖ´Â ÃÖ´ë Å©±â

NTL_MAX_SELL_SHOPPING_CART = 12  # ¼îÇÎÄ«Æ®ÀÇ ÆÈ¼öÀÖ´Â ÃÖ´ë Å©±â old 12 new 24

NTL_MAX_SHOPPING_CART = ( (NTL_MAX_BUY_SHOPPING_CART * len(sSHOP_BUY_CART) ) + (NTL_MAX_SELL_SHOPPING_CART * len(sSHOP_SELL_CART) ) )  # ¼îÇÎÄ«Æ®ÀÇ ÃÖ´ë Å©±â

NTL_MAX_NEWBIE_ITEM = 10  # »ý¼º½Ã ºÎ¿©°¡´É ÃÖ´ë ¾ÆÀÌÅÛ old = 8 / new = 10

NTL_MAX_NEWBIE_SKILL = 7  # »ý¼º½Ã ºÎ¿©°¡´É ÃÖ´ë ½ºÅ³ old = 3 / new = 7

NTL_MAX_SCOUTER_WATT = 1000

NTL_MAX_SET_ITEM_COUNT = 3  # jacket pants boots

NTL_SET_ITEM_SOLO_COUNT = 1  # solo count

NTL_SET_ITEM_SEMI_COUNT = 2  # semi count

NTL_SET_ITEM_FULL_COUNT = 3  # full count

NTL_MAX_BUY_HLSSHOP_CART = 10  # full count

NTL_MAX_ITEM_COOL_DOWN = 22

NTL_AUCTIONHOUSE_REQUIRED_LV = 29



# Hoi Poi mix level data
@dataclass  # was a struct
class sHOIPOIMIX_DATA:
    self.byLevel: "BYTE" = None  # level
    self.dwExp: "DWORD" = None  # current exp

# È£ÀÌÆ÷ÀÌ ·¹½ÃÇÇ µ¥ÀÌÅÍ
@dataclass  # was a struct
class sRECIPE_DATA:
    self.recipeTblidx: "TBLIDX" = None
    self.byRecipeType: "BYTE" = None  #eRECIPE_TYPE

@dataclass  # was a struct
class sITEM_BASIC_DATA:
    self.nItemID: "ITEMID" = None  # DB¿¡¼­µµ ¾²±â¿¡ intÇüÀ¸·Î
    self.byPlace: "BYTE" = None
    self.byPos: "BYTE" = None
    self.byStack: "BYTE" = None


#-----------------------------------------------------------------------------------
# ¾ÆÀÌÅÛ ¼ö¸® °ü·Ã Á¤ÀÇ
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sITEM_REPAIR:
    self.itemID: "ITEMID" = None
    self.byPlace: "BYTE" = None
    self.byPosition: "BYTE" = None
    self.byDur: "BYTE" = None  # ¿Ã¸± ¸Æ½º ³»±¸·Â

#-----------------------------------------------------------------------------------
# ÀÎº¥Åä¸® °Ë»ç Å¸ÀÔ (¼­¹ö ³»ºÎ¿ë)
#-----------------------------------------------------------------------------------
class eSTUFF_ENABLE_TYPE(IntEnum):
    eSTUFF_ENABLE_NONE = auto()  # Pass without inspection
    eSTUFF_ENABLE_BASIC = auto()  # Only basic tests
    eSTUFF_ENABLE_ALL = auto()  # All inspection


#-----------------------------------------------------------------------------------
# ¾ÆÀÌÅÛ »ç¿ë ±â°£
#-----------------------------------------------------------------------------------
class eDURATIONTYPE(IntEnum):
    eDURATIONTYPE_NORMAL = 0
    eDURATIONTYPE_FLATSUM = auto()  #Subscription
    eDURATIONTYPE_METERRATE = auto()  #Decrease duration while moving

    eDURATIONTYPE_COUNT = auto()
    eDURATIONTYPE_INVALID = 0xFF

#-----------------------------------------------------------------------------------
# ±Í¼Ó ¾ÆÀÌÅÛ »óÅÂ
#-----------------------------------------------------------------------------------
class eITEM_RESTRICT_TYPE(IntEnum):
    ITEM_RESTRICT_TYPE_NONE = 0
    ITEM_RESTRICT_TYPE_CHARACTER_GET = auto()
    ITEM_RESTRICT_TYPE_ACCOUNT_GET = auto()
    ITEM_RESTRICT_TYPE_EQUIP = auto()
    ITEM_RESTRICT_TYPE_USE = auto()
    ITEM_RESTRICT_TYPE_DRAGONBALL = auto()
    ITEM_RESTRICT_TYPE_BATTLE_DRAGONBALL = auto()
    ITEM_RESTRICT_TYPE_QUEST = auto()
    ITEM_RESTRICT_TYPE_FOREVER_EQUIP = auto()
    ITEM_RESTRICT_TYPE_FOREVER_CHARACTER_GET = auto()
    ITEM_RESTRICT_TYPE_MAX = auto()

class eITEM_RESTRICT_FUNCTION_FLAG(IntEnum):
    ITEM_RESTRICT_FUNCTION_FLAG_NONE = 0x0
    ITEM_RESTRICT_FUNCTION_FLAG_USER_TRADE = 0x1
    ITEM_RESTRICT_FUNCTION_FLAG_PRIVATE_SHOP = 0x2
    ITEM_RESTRICT_FUNCTION_FLAG_CHARACTER_STORE = 0x4
    ITEM_RESTRICT_FUNCTION_FLAG_ACCOUNT_STORE = 0x8
    ITEM_RESTRICT_FUNCTION_FLAG_DOJO_STORE = 0x10
    ITEM_RESTRICT_FUNCTION_FLAG_MAIL_ADD = 0x20
    ITEM_RESTRICT_FUNCTION_FLAG_AUCTION = 0x40
    ITEM_RESTRICT_FUNCTION_FLAG_BATTLE_DRAGONBALL = 0x80
    ITEM_RESTRICT_FUNCTION_FLAG_PARTY_TRADE = 0x100
    ITEM_RESTRICT_FUNCTION_FLAG_MAX = 0x100

#-----------------------------------------------------------------------------------
# restrictions which item can have
#-----------------------------------------------------------------------------------
class eITEM_RESTRICT_STATE_TYPE(IntEnum):
    ITEM_RESTRICT_STATE_TYPE_NONE = 0
    ITEM_RESTRICT_STATE_TYPE_LIMIT = auto()
    ITEM_RESTRICT_STATE_TYPE_CHARACTER_GET = auto()
    ITEM_RESTRICT_STATE_TYPE_ACCOUNT_GET = auto()
    ITEM_RESTRICT_STATE_TYPE_EQUIP = auto()
    ITEM_RESTRICT_STATE_TYPE_USE = auto()
    ITEM_RESTRICT_STATE_TYPE_DRAGONBALL = auto()
    ITEM_RESTRICT_STATE_TYPE_BATTLE_DRAGONBALL = auto()
    ITEM_RESTRICT_STATE_TYPE_QUEST = auto()

    ITEM_RESTRICT_STATE_TYPE_SEAL = 100
    ITEM_RESTRICT_STATE_TYPE_INSERT_BEAD = 120
    ITEM_RESTRICT_STATE_TYPE_MAX = 2

class eDBO_ITEM_CATEGORY(IntEnum):
    DBO_ITEM_CATEGORY_MAIN_WEAPON = 0x0
    DBO_ITEM_CATEGORY_SUB_WEAPON = 0x1
    DBO_ITEM_CATEGORY_JACKET = 0x2
    DBO_ITEM_CATEGORY_PANTS = 0x3
    DBO_ITEM_CATEGORY_BOOTS = 0x4
    DBO_ITEM_CATEGORY_EARRING = 0x5
    DBO_ITEM_CATEGORY_NECKLACE = 0x6
    DBO_ITEM_CATEGORY_RING = 0x7
    DBO_ITEM_CATEGORY_DOGI = 0x8
    DBO_ITEM_CATEGORY_HAIR = 0x9
    DBO_ITEM_CATEGORY_MASK = 0xA
    DBO_ITEM_CATEGORY_RICHNESS = 0xB
    DBO_ITEM_CATEGORY_BACKPACK = 0xC
    DBO_ITEM_CATEGORY_BEAD = 0xD
    DBO_ITEM_CATEGORY_ETC = 0xE
    DBO_ITEM_CATEGORY_COUNT = 0xF
    DBO_ITEM_CATEGORY_INVALID = 0xFF
    DBO_ITEM_CATEGORY_FIRST = 0x0
    DBO_ITEM_CATEGORY_LAST = 0xE

# #pragma pack(1)

# ¾ÆÀÌÅÛ DB Á¤º¸
@dataclass  # was a struct
class sITEM_DATA:
    def Init(self) -> None:
        itemId = INVALID_ITEMID
        itemNo = INVALID_TBLIDX
        charId = INVALID_CHARACTERID
        byPlace = INVALID_BYTE
        byPosition = INVALID_BYTE
        byStackcount = 0
        byRank = 0
        byCurrentDurability = 0
        bNeedToIdentify = False
        byGrade = 0
        byBattleAttribute = 0
        byRestrictState = 0
        ZeroMemory(awchMaker, len(awchMaker))
        sOptionSet.Init()
        byDurationType = 0
        nUseStartTime = 0
        nUseEndTime = 0

    self.itemId: "ITEMID" = None  # Serial Number
    self.itemNo: "TBLIDX" = None  # Template Number
    self.charId: "CHARACTERID" = None  # Owner Serial
    self.byPlace: "BYTE" = None  # eCONTAINER_TYPE
    self.byPosition: "BYTE" = None
    self.byStackcount: "BYTE" = None
    self.byRank: "BYTE" = None
    self.byCurrentDurability: "BYTE" = None  # ÇöÀç ³»±¸µµ
    self.bNeedToIdentify: "bool" = None
    self.byGrade: "BYTE" = None  # ¾ÆÀÌÅÛ ¾÷±×·¹ÀÌµå µî±Þ
    self.byBattleAttribute: "BYTE" = None  # Áø±â¸Í¿©¶ô cf) NtlBattle.h eBATTLE_ATTRIBUTE

    self.byRestrictState: "BYTE" = None  # eITEM_RESTRICT_STATE_TYPE //current active restriction
    self.awchMaker = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # Á¦ÀÛÀÚ

    self.sOptionSet: "sITEM_OPTION_SET" = None

    self.byDurationType: "BYTE" = None  #eDURATIONTYPE
    self.nUseStartTime: "DBOTIME" = None  # ÀÎº¥Åä¸®¿¡ µé¾î¿Â ³¯Â¥
    self.nUseEndTime: "DBOTIME" = None  # »ç¿ë¸¸·á ±â°£

#-----------------------------------------------------------------------------------
# ¾ÆÀÌÅÛ ±â°£ °ü·Ã Á¤ÀÇ
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sITEM_DURATION:
    self.itemID: "ITEMID" = None
    self.byPlace: "BYTE" = None
    self.byPosition: "BYTE" = None
    self.nUseEndTime: "DBOTIME" = None  # »ç¿ë¸¸·á ±â°£


# ¾ÆÀÌÅÛ °£·« Á¤º¸
@dataclass  # was a struct
class sITEM_BRIEF:
    self.tblidx: "TBLIDX" = None  # item table index
    self.byGrade: "BYTE" = None  # item effect
    self.byRank: "BYTE" = None
    self.byBattleAttribute: "BYTE" = None

@dataclass  # was a struct
class sITEM_SUMMARY:
    def __init__(self):
        def tblidx(self, arg1):
            pass  # TODO(snake): port the rest of this

    self.tblidx: "TBLIDX" = None  # item table index
    self.byRank: "BYTE" = None
    self.byGrade: "BYTE" = None
    self.byBattleAttribute: "BYTE" = None

# ¾ÆÀÌÅÛ »óÅÂ
@dataclass  # was a struct
class sITEM_STATE:
    self.vCurLoc: "sVECTOR3" = None  # ÇöÀç À§Ä¡
    self.bNeedToIdentify: "bool" = None
    self.bIsNew: "bool" = None
    self.hOwner: "HOBJECT" = None
    self.partyID: "PARTYID" = None
    self.dwDropTime: "DWORD" = None


# ¾ÆÀÌÅÛ ÀüÃ¼ Á¤º¸
@dataclass  # was a struct
class sITEM_PROFILE:
    def __init__(self):
        handle = INVALID_HOBJECT
        tblidx = INVALID_TBLIDX

    self.handle: "HOBJECT" = None  # ¾ÆÀÌÅÛ handle
    self.tblidx: "TBLIDX" = None  # item table index
    self.byPlace: "BYTE" = None  # eCONTAINER_TYPE
    self.byPos: "BYTE" = None
    self.byStackcount: "BYTE" = None
    self.byRank: "BYTE" = None
    self.byCurDur: "BYTE" = None  # ³»±¸µµ
    self.bNeedToIdentify: "bool" = None
    self.byGrade: "BYTE" = None  # ¾ÆÀÌÅÛ ¾÷±×·¹ÀÌµå µî±Þ
    self.byBattleAttribute: "BYTE" = None  # Áø±â¸Í¿©¶ô cf) NtlBattle.h eBATTLE_ATTRIBUTE

    self.byRestrictState: "BYTE" = None  # eITEM_RESTRICT_STATE_TYPE current active restriction
    self.awchMaker = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # Á¦ÀÛÀÚ

    self.sOptionSet: "sITEM_OPTION_SET" = None

    self.byDurationType: "BYTE" = None  #eDURATIONTYPE
    self.nUseStartTime: "DBOTIME" = None  # ÀÎº¥Åä¸®¿¡ µé¾î¿Â ³¯Â¥
    self.nUseEndTime: "DBOTIME" = None  # »ç¿ë¸¸·á ±â°£



# Zenny °£·« Á¤º¸
@dataclass  # was a struct
class sMONEY_BRIEF:
    self.dwZenny: "DWORD" = None


# Zenny »óÅÂ
@dataclass  # was a struct
class sMONEY_STATE:
    self.vCurLoc: "sVECTOR3" = None  # ÇöÀç À§Ä¡
    self.bIsNew: "bool" = None


# GameServer¿¡¼­ Query Server·Î ¾ÆÀÌÅÛ »èÁ¦¸¦ ¿äÃ»ÇÒ¶§ »ç¿ë
@dataclass  # was a struct
class sITEM_DELETE_DATA:
    self.byPlace: "BYTE" = None  # Àå¼Ò
    self.byPos: "BYTE" = None  # À§Ä¡
    self.hItem: "HOBJECT" = None  # ¾ÆÀÌÅÛ ÇÚµé
    self.itemId: "ITEMID" = None  # ¾ÆÀÌÅÛ Serial
    self.tblidx: "TBLIDX" = None  # ¾ÆÀÌÅÛ tblidx

    # public:  (we are all consenting adults here)
    def __init__(self):
        super().__init__()  # was a C++ initializer list: byPlace( INVALID_BYTE )
        def byPos(self, arg1) -> ",":
            def hItem(self, arg1) -> ",":
                def itemId(self, arg1) -> ",":
                    def tblidx(self, arg1) -> ",":
                        pass  # TODO(snake): port the rest of this


#-----------------------------------------------------------------------
# TRADE
#-----------------------------------------------------------------------
@dataclass  # was a struct
class sTRADE_INVEN:
    self.hItem: "HOBJECT" = None
    self.itemSerial: "ITEMID" = None
    self.byDstPlace: "BYTE" = None
    self.byDstPos: "BYTE" = None
    self.byDstCount: "BYTE" = None
    self.itemNewSerial: "ITEMID" = None
    self.itemTblidx: "TBLIDX" = None  # for logging
TRADE_INVEN_MAX_COUNT = 12
NTL_TRADE_UPDATE_INTERVAL = 5000  #5 Second
NTL_TRADE_REPLY_WAIT_TIME = 30000  # If no response after 30 seconds of time waiting transaction automatically canceled upon request
DBO_TRADE_REQUEST_RANGE = 10.0  # Trade range

#-----------------------------------------------------------------------
#-----------------------------------------------------------------------
#  [11/20/2006 niam]
# ¾ÆÀÌÅÛÀ» ¿©·¯°³ »ý¼º È¤Àº »èÁ¦ ÇÒ ¶§ »ç¿ë
#-----------------------------------------------------------------------


# ¼­ºê µ¥ÀÌÅÍ
#	- ¾ÆÀÌÅÛ »ý¼º Á¤º¸ ÀÌ¿Ü¿¡ °ÔÀÓÀ» ÁøÇàÇÏ´Âµ¥¿¡ ÇÊ¿äÇÑ Ãß°¡ÀûÀÎ Á¤º¸µéÀ» ÀúÀå
#	- ÀÏ¹ÝÀûÀ¸·Î Äõ¸®¼­¹ö¿¡¼­ µ¥ÀÌÅÍ Á¶ÀÛµîÀº ÇÏÁö¾Ê°í ¹ÞÀº ±×´ë·Î ´Ù½Ã °ÔÀÓ ¼­¹ö·Î µÇµ¹·Á ÁØ´Ù.



# ITEM_CREATE_EX ¸Þ½ÃÁö°¡ ÇÑ¹ø¿¡ »ý¼ºÇÒ ¼ö ÀÖ´Â ÃÖ´ë ¾ÆÀÌÅÛÀÇ °¹¼ö
ITEM_CREATE_EX_MAX_COUNT = 10

# ITEM_CREATE_EX ¸Þ½ÃÁö°¡ ÇÑ¹ø¿¡ »èÁ¦ÇÒ ¼ö ÀÖ´Â ÃÖ´ë ¾ÆÀÌÅÛÀÇ °¹¼ö
ITEM_DELETE_EX_MAX_COUNT = 10



#-----------------------------------------------------------------------
#	Desc : GQ_CREATE_ITEM_EX_REQ ¿¡¼­ »ç¿ëÇÏ´Â °ø¿ëÃ¼ Á¤ÀÇ
#

@dataclass  # was a struct
class sITEM_TS_SUB_DATA:
    self.byTSType: "BYTE" = None  # eTSM_MANAGER_TYPE     TS_TYPE_QUEST_CS, TS_TYPE_PC_TRIGGER_CS, TS_TYPE_OBJECT_TRIGGER_S
    self.hObject: "HOBJECT" = None  # Trigger Object ÀÇ ÇÚµé ObjectTrigger¿¡¼­ »ç¿ëÇÑ´Ù
    self.sSerial: "sTSM_SERIAL" = None



# ¾ÆÀÌÅÛ »ý¼º½Ã ÇÁ·ÎÅäÄÝ¿¡ µé¾î°¡´Â ¼­ºê µ¥ÀÌÅÍ¸¦ °¡Áö´Â °ø¿ëÃ¼
class uITEM_CREATE_SUB_DATA:
    self.sTSSubData: "sITEM_TS_SUB_DATA" = None  # Trigger System ¿¡¼­ »ç¿ë


#-----------------------------------------------------------------------
#	Desc : GQ_DELETE_ITEM_EX_REQ ¿¡¼­ »ç¿ëÇÏ´Â °ø¿ëÃ¼ Á¤ÀÇ
#



# ¾ÆÀÌÅÛ »èÁ¦½Ã ÇÁ·ÎÅäÄÝ¿¡ µé¾î°¡´Â ¼­ºê µ¥ÀÌÅÍ¸¦ °¡Áö´Â °ø¿ëÃ¼
class uITEM_DELETE_SUB_DATA:
    self.sTSSubData: "sITEM_TS_SUB_DATA" = None  # Trigger System ¿¡¼­ »ç¿ë

@dataclass  # was a struct
class sITEM_POSITION_DATA:
    self.hItem: "HOBJECT" = None  # ¾ÆÀÌÅÛ ÇÚµé
    self.byPlace: "BYTE" = None  # Àå¼Ò
    self.byPos: "BYTE" = None  # À§Ä¡

# tw: GU_INVENTORY_SORT_RES, every container is sorted on its own (moves and deletes stay in its place)
@dataclass  # was a struct
class sITEM_SORT_DATA_MOVE:
    self.hItem: "HOBJECT" = None
    self.byStack: "BYTE" = None  # stack count after merging stacks
    self.byPos: "BYTE" = None  # new position in the container

@dataclass  # was a struct
class sITEM_SORT_DATA_DEL:
    self.hItem: "HOBJECT" = None  # stack merged into another one
    self.byPos: "BYTE" = None  # its position in the container

@dataclass  # was a struct
class sITEM_SORT_CONTAINER:
    self.byPlace: "BYTE" = None
    self.byMoveCount: "BYTE" = None
    self.byDelCount: "BYTE" = None
    self.moveItem = [None] * NTL_MAX_BAG_ITEM_SLOT  # was sITEM_SORT_DATA_MOVE[NTL_MAX_BAG_ITEM_SLOT]
    self.delItem = [None] * NTL_MAX_BAG_ITEM_SLOT  # was sITEM_SORT_DATA_DEL[NTL_MAX_BAG_ITEM_SLOT]

# GQ_INVENTORY_SORT_REQ: the new place, position and stack of every sorted item, or its deletion
@dataclass  # was a struct
class sITEM_SORT_DATA:
    self.itemId: "ITEMID" = None
    self.hItem: "HOBJECT" = None
    self.byPlace: "BYTE" = None
    self.byOldPos: "BYTE" = None
    self.byPos: "BYTE" = None
    self.byStack: "BYTE" = None
    self.bDelete: "bool" = None

NTL_MAX_SORT_CONTAINER = NTL_MAX_BAGSLOT_COUNT  # 5 bags, 4 bank pages
NTL_MAX_SORT_ITEM = NTL_MAX_SORT_CONTAINER * NTL_MAX_BAG_ITEM_SLOT

#-----------------------------------------------------------------------------
# ¾ÆÀÌÅÛ ÀÚµ¿ ÀåÂø

@dataclass  # was a struct
class sITEM_AUTO_EQUIP_DATA:
    # ÀÌµ¿ ¾ÆÀÌÅÛ
    self.srcItemId: "ITEMID" = None
    self.hSrcItem: "HOBJECT" = None
    self.bySrcEquipPlace: "BYTE" = None
    self.bySrcEquipPos: "BYTE" = None

    self.byDestPlace: "BYTE" = None  # ÀÌµ¿ÇØ °¥ °÷(ºñ¾îÀÖ´Â À§Ä¡ÀÌ¾î¾ß ÇÑ´Ù.)
    self.byDestPos: "BYTE" = None

    # »ý¼º & ÀåÂø ÇÏ´Â ¾ÆÀÌÅÛ
    self.sEquipItem: "sITEM_DATA" = None


@dataclass  # was a struct
class sITEM_AUTO_EQUIP_ROLLBACK_DATA:
    # »èÁ¦ ¾ÆÀÌÅÛ
    self.delItemId: "ITEMID" = None
    self.hDelEquipItem: "HOBJECT" = None


#-----------------------------------------------------------------------------

def Dbo_GetFinalOffence(wBase, byGrade) -> "WORD": ...
def Dbo_GetFinalDefence(wBase, byGrade) -> "WORD": ...

NTL_MAX_PRIVATESHOP_INVENTORY = 36  # °³ÀÎ »óÁ¡¿¡ ÃÖ´ë Å©±â (ÁÖÀÇ : sizeof(BYTE)º¸´Ù Å©¸é ¾ÈµÈ´Ù) (°³ÀÎ»óÁ¡ GUIÀÇ ½½·Ô °³¼öÀÇ ¹è¼ö·Î ¿Ã¶ó°¡´øÁö ³»·Á°¡¾ß ÇÑ´Ù)
NTL_MAX_PRIVATESHOP_BUY_SHOPPING_CART = 12  # ¼îÇÎÄ«Æ®ÀÇ »ì¼öÀÖ´Â ÃÖ´ë Å©±â
PRIVATESHOP_ITEMPOS_INVALID = 0xFF
NTL_PRIVATESHOP_ITEM_BUY_ZENNY_DEFAULT = 1  #°³ÀÎ»óÁ¡ ÆÈ¶§ ±âº» Á¦´Ï°ª

#-- SGpro --------------------------------------------------------------------------
#  Purpose : Game Srv¿Í Query Srv »çÀÌ¿¡¼­ »ç¿ë[7/2/2007 SGpro]
#  Return  :
#-----------------------------------------------------------------------------------
@dataclass  # was a struct
class sPRIVATESHOP_ITEM_POS_DATA:
    self.bIsSaveItem: "bool" = None  #trueÀÌ¸é Shop¿¡ ¾ÆÀÌÅÛÀÌ ÀúÀåµÈ °Í (Buy ¶§ Query Srv°¡ ÇÊ¿äÇÔ)
    self.byPlace: "BYTE" = None
    self.byPos: "BYTE" = None  #°³ÀÎ»óÁ¡ ÀÎº¥Åä¸® Slot Pos
    self.byInventoryPlace: "BYTE" = None  #ÀÎº¥Åä¸®ÀÇ Place (Buy ¶§ Query Srv°¡ ÇÊ¿äÇÔ)
    self.byInventoryPos: "BYTE" = None  #ÀÎº¥Åä¸®ÀÇ Pos (Buy ¶§ Query Srv°¡ ÇÊ¿äÇÔ)
    self.itemID: "ITEMID" = None

@dataclass  # was a struct
class sINVEN_ITEM_POS_DATA:
    self.byPlace: "BYTE" = None
    self.byPos: "BYTE" = None
    self.itemID: "ITEMID" = None

#-- SGpro --------------------------------------------------------------------------
#  Purpose : [7/2/2007 SGpro]
#  Return  :
#-----------------------------------------------------------------------------------
class ePRIVATESHOP_STATE(IntEnum):
    PRIVATESHOP_STATE_CLOSE = 0  #¿ÀÇÂÀü
    PRIVATESHOP_STATE_OPEN = auto()  #¿ÀÇÂÈÄ
    PRIVATESHOP_STATE_NONE = auto()  #°³ÀÎ»óÁ¡ »óÅÂ°¡ ¾Æ´Ï´Ù
    PRIVATESHOP_STATE_NULL = auto()  #°³ÀÎ»óÁ¡ÀÌ ÇÑ¹øµµ »ý¼ºµÇÁö ¾ÊÀº »óÅÂ
    PRIVATESHOP_STATE_DATALOADING = auto()  #Query Srv¿¡¼­ µ¥ÀÌÅ¸°¡ ¿À±â¸¦ ±â´Ù¸®´Â »óÅÂ

# »ý¼ºÀÚ¸¦ ¸¸µéÁö ¸¶¼¼¿ä.
# ³»ºÎ¿¡¼­ »ç¿ëµË´Ï´Ù. [10/2/2007 SGpro]
@dataclass  # was a struct
class sSUMMARY_PRIVATESHOP_SHOP_DATA:
    self.bIsOwnerEmpty: "bool" = None  #true if the owner is away
    self.byShopState: "BYTE" = None  #Shop State ÀúÀå(ePRIVATESHOP_STATE)
    self.wcPrivateShopName = [None] * NTL_MAX_PRIVATESHOP_NAME_IN_UNICODE + 1  # was WCHAR[NTL_MAX_PRIVATESHOP_NAME_IN_UNICODE + 1]


#-- server & client ³»ºÎ PrivateShop Data --------------------------------------
@dataclass  # was a struct
class sPRIVATESHOP_SHOP_DATA:
    self.hOwner: "HOBJECT" = None  # »óÁ¡ ÁÖÀÎ CharacterID
    self.waittimeCashShopStart: "PSHOP_WAITTIME" = None  # À¯·á ¼¥ÀÌ µÈ ³¯Â¥
    self.waittimeCashShopEnd: "PSHOP_WAITTIME" = None  # À¯·á ¼¥ ¸¸·áÀÏ
    self.sSummaryPrivateShopData: "sSUMMARY_PRIVATESHOP_SHOP_DATA" = None
    self.wcNotice = [None] * NTL_MAX_PRIVATESHOP_NOTICE_IN_UNICODE + 1  # was WCHAR[NTL_MAX_PRIVATESHOP_NOTICE_IN_UNICODE + 1]

    # public:  (we are all consenting adults here)
    def __init__(self):
        super().__init__()  # was a C++ initializer list: hOwner ( INVALID_HOBJECT )
        def waittimeCashShopStart(self) -> ",":
            def waittimeCashShopEnd(self) -> ",":
                sSummaryPrivateShopData.bIsOwnerEmpty = False
                sSummaryPrivateShopData.byShopState = PRIVATESHOP_STATE_NULL
                ZeroMemory( sSummaryPrivateShopData.wcPrivateShopName, len(WCHAR) * ( NTL_MAX_PRIVATESHOP_NAME_IN_UNICODE + 1 ) )
                ZeroMemory( wcNotice, len(WCHAR) * ( NTL_MAX_PRIVATESHOP_NOTICE_IN_UNICODE + 1 ) )
#end of struct sPRIVATESHOP_SHOP_DATA


# -- ÆÐÅ¶¿ë PrivateShop DataÀÓ ------------------------------------------------------
# wcNotice°¡ °¡º¯À¸·Î º¯ÇØ¾ß ÇÏ±â ¶§¹®¿¡ struct sPRIVATESHOP_SHOP_DATA¿Í ºÐ¸®¸¦ Çß´Ù
# Notice´Â °¡º¯ SizeÀÌ±â ¶§¹®¿¡ ¹Ýµå½Ã
# struct sPACKET_PRIVATESHOP_SHOP_DATA¿¡ °¡Àå ¹Ø¿¡ ÀÖ¾î¾ß µÈ´Ù [10/2/2007 SGpro]
@dataclass  # was a struct
class sPACKET_PRIVATESHOP_SHOP_DATA:
    self.hOwner: "HOBJECT" = None  # »óÁ¡ ÁÖÀÎ CharacterID
    self.waittimeCashShopStart: "PSHOP_WAITTIME" = None  # À¯·á ¼¥ÀÌ µÈ ³¯Â¥
    self.waittimeCashShopEnd: "PSHOP_WAITTIME" = None  # À¯·á ¼¥ ¸¸·áÀÏ
    self.sSummaryPrivateShopData: "sSUMMARY_PRIVATESHOP_SHOP_DATA" = None
    self.byNoticeSize: "BYTE" = None
    self.wcNotice = [None] * NTL_MAX_PRIVATESHOP_NOTICE_IN_UNICODE + 1  # was WCHAR[NTL_MAX_PRIVATESHOP_NOTICE_IN_UNICODE + 1]

    # public:  (we are all consenting adults here)
    def __init__(self):
        super().__init__()  # was a C++ initializer list: hOwner ( INVALID_HOBJECT )
        def waittimeCashShopStart(self) -> ",":
            def waittimeCashShopEnd(self) -> ",":
                def byNoticeSize(self) -> ",":
                    sSummaryPrivateShopData.bIsOwnerEmpty = False
                    sSummaryPrivateShopData.byShopState = PRIVATESHOP_STATE_NONE
                    ZeroMemory( sSummaryPrivateShopData.wcPrivateShopName, len(WCHAR) * ( NTL_MAX_PRIVATESHOP_NAME_IN_UNICODE + 1 ) )
                    ZeroMemory( wcNotice, len(WCHAR) * ( NTL_MAX_PRIVATESHOP_NOTICE_IN_UNICODE + 1 ) )
# end of struct sPRIVATESHOP_SHOP_DATA

# -- SGpro --------------------------------------------------------------------------
#  Purpose : [7/2/2007 SGpro]
#  Return  :
# -----------------------------------------------------------------------------------
@dataclass  # was a struct
class sPRIVATESHOP_ITEM_DATA:
    class eITEMSTATE(IntEnum):
        PRIVATESHOP_GENERAL = 0  # General
        PRIVATESHOP_VISITOR_SELECT_ITEM = auto()  # Steamed item
        PRIVATESHOP_VISITOR_UNSELECT_ITEM = auto()  # Unpacking steamed items
        PRIVATESHOP_INVALID = 0xFF

    self.hItem: "HOBJECT" = None
    self.byPrivateShopInventorySlotPos: "BYTE" = None
    self.bIsSaveItem: "bool" = None  # If true, the item will be saved in the Shop
    self.sItem: "sITEM_DATA" = None  # bIsSaveItemÀÇ °ªÀÌ trueÀÏ °æ¿ì Ã¤¿ö¼­ UserPC¿¡ º¸³½´Ù
    self.dwZenny: "DWORD" = None
    self.byItemState: "BYTE" = None  # eITEMSTATE

    def __init__(self):
        super().__init__()  # was a C++ initializer list: hItem ( INVALID_HOBJECT )
        def byPrivateShopInventorySlotPos(self, arg1) -> ",":
            def dwZenny(self, arg1) -> ",":
                def byItemState(self, arg1) -> ",":
                    def bIsSaveItem(self, false) -> ",":
                        ZeroMemory( sItem, len( sItem ))


# ItemUpgrade
#new
@dataclass  # was a struct
class sDBO_UPGRADED_ITEM_ABILITY:
    self.afAdditionalAbilityWeapon = [None] * NTL_ITEM_MAX_GRADE  # was float[NTL_ITEM_MAX_GRADE]
    self.afAdditionalAbilityArmor = [None] * NTL_ITEM_MAX_GRADE  # was float[NTL_ITEM_MAX_GRADE]

#-----------------------------------------------------------------------------------
# ¾ÆÀÌÅÛ UPGRADE Scouter Add Rate Á¤ÀÇ
#-----------------------------------------------------------------------------------
class eITEM_UPGRADE_RATE(IntEnum):
    ITEM_UPGRADE_RATE_0 = 0  #-10.0f,
    ITEM_UPGRADE_RATE_1 = auto()  #-5.0f,
    ITEM_UPGRADE_RATE_2 = auto()  # 0.0f,
    ITEM_UPGRADE_RATE_3 = auto()  # 5.0f,
    ITEM_UPGRADE_RATE_4 = auto()  # 10.0f,
    ITEM_UPGRADE_RATE_5 = auto()  # 20.0f,

class eITEM_UPGRADE_RESULT(IntEnum):
    ITEM_UPGRADE_RESULT_SUCCESS = auto()  # upgrade success
    ITEM_UPGRADE_RESULT_FAIL = auto()  # upgrade failes
    ITEM_UPGRADE_RESULT_RESET = auto()  # upgrade failed and item grade set to 0
    ITEM_UPGRADE_RESULT_DESTROY = auto()  # upgrade failed and item destroyed


# Obtain the probability of complying with the attribute.
def Dbo_GetHoipoiStoneCount(byStoneType, byItemType, byGrade) -> "BYTE": ...
# ¾ÆÀÌÅÛ Å¸ÀÔ°ú µî±Þ¿¡ µû¸¥ ¼Ò¿ä È£ÀÌÆ÷ÀÌ °¹¼ö °¡Á®¿À±â
def Dbo_GetRepairPay(dwCost, byDur, byCurDur) -> "DWORD": ...
# ¾ÆÀÌÅÛ ¹Í½º EXP
def Dbo_GetHoipoiMixEXP(bIsSuccess, byMadeLevel, byNeedMixLevel) -> "DWORD": ...


# Item Copy
def Dbo_SetItemData(pItemData, itemId, itemNo, charId, byPlace, byPosition, byStackcount, byRank, byCurrentDurability, bNeedToIdentify, byGrade, byBattleAttribute, byRestrictType, awchMaker, aOptionTblidx, byDurationType, nUseStartTime, nUseEndTime) -> "bool": ...
def Dbo_SetItemData_CheckNeedToIdentify(pItemData, itemId, itemNo, charId, byPlace, byPosition, byStackcount, byRank, byCurrentDurability, bNeedToIdentify, byGrade, byBattleAttribute, byRestrictType, awchMaker, aOptionTblidx, byDurationType, nUseStartTime, nUseEndTime) -> "bool": ...
# Item Profile
def Dbo_SetItemProfile(pItemProfile, handle, tblidx, byPlace, byPos, byStackcount, byRank, byCurDur, bNeedToIdentify, byGrade, byBattleAttribute, byRestrictType, awchMaker, aOptionTblidx, byDurationType, nUseStartTime, nUseEndTime) -> "bool": ...
# Bank Item Profile
#bool Dbo_SetBankItemProfile( sBANK_PROFILE* const pItemProfile, HOBJECT handle, TBLIDX tblidx, BYTE byPos, BYTE byStackcount, BYTE byRank, BYTE byCurDur, bool bNeedToIdentify, BYTE byGrade, BYTE byBattleAttribute, BYTE byRestrictType, WCHAR* const awchMaker, TBLIDX* const aOptionTblidx, BYTE byDurationType, DBOTIME nUseStartTime, DBOTIME nUseEndTime );


#/////////NEW
def Dbo_CheckClass(byClass, dwNeedClassBitFlag) -> "bool": ...
def Dbo_GetAuctionHouseSellFee(dwCost) -> "DWORD": ...


def Dbo_GetItemRestrictFlagType(byItemRestrictType, byItemRestrictState) -> "DWORD": ...  #byte 1 = restrict type from table. byte 2 = current restrict from item(DB)

def Dbo_GetRandomOptionSystemEffectRate(byRvType, wMaxValue, byValue, fAttack_Physical_Revision, fAttack_Energy_Revision, fDefence_Physical_Revision, fDefence_Energy_Revision) -> "float": ...

def IsBagContainer(byContainr) -> "bool": ...
def IsInvenContainer(byContainr) -> "bool": ...
def IsEquipContainer(byContainr) -> "bool": ...
def IsBankContainer(byContainr) -> "bool": ...
def IsGuildContainer(byContainr) -> "bool": ...
def GetBagSlotPositionByContainerType(container) -> "BYTE": ...
def GetContainerTypeByBagSlotPosition(eBagSlotPosition) -> "BYTE": ...

def GetDisassembleHigherRankRate(byItemRank, byItemNeedMinLevel, byHigherRank, byItemNeedMaxLevel) -> "float": ...

def Dbo_NeedToSaveItemCoolTime(byItemCoolTimeGroup) -> "bool": ...

def Dbo_GetItemCategoryByItemType(byItemType) -> "BYTE": ...
def Dbo_GetItemWorth(byItemRank, byItemLevel) -> "float": ...
def GetRequiredSealItemNum(byRank, byGrade) -> "BYTE": ...

#DboGetPowderItemCount
def Dbo_GetChargeItemBattleAttributeChange(byRank, byItemLv) -> "DWORD": ...
def Dbo_GetChangeItemBattleAttributeSuccessRate(byAttributePosNum) -> "float": ...
def Dbo_GetChangeItemBattleAttributeEachRate(byAdditionalAttribute, panEachRate) -> None: ...
def Dbo_CanChangeItemBattleAttribute(byEquipType, byItemType) -> "bool": ...

def IsSealItem(byRestrictState) -> "bool": ...
def IsSealing(byRestrictType, byRestrictState, byEquipType) -> "bool": ...
def CanChangeOption(byEquip_Type, byItemRank, byRestrictState, byNeed_Min_Level) -> "bool": ...

def GetInsertBeadByDurationType(byItem_Type) -> "bool": ...

def GetDefaultRestrictState(byRestrictType, byItemType, bActivate) -> "BYTE": ...  #used when creating new item

def GetItemTypeGroup(byItemType) -> "BYTE": ...  #weapon, armor, ETC

def IsValidStateToUseItem(itemIdx, wNeed_State_Bit_Flag, byCurStateId, byCurAspectStateId, qwCurCharCondition, bIsSwimmingState, bIsJumpingState, byAirState) -> "bool": ...



@dataclass  # was a struct
class sDBO_ITEM_COOL_TIME:
    self.byItemCoolTimeGroupIndex: "BYTE" = None  #eITEM_COOL_TIME_GROUP
    self.dwInitialItemCoolTime: "DWORD" = None  #Max cd time
    self.dwItemCoolTimeRemaining: "DWORD" = None  #CD time left

@dataclass  # was a struct
class sITEM_CREATE_BRIEF:
    self.byStack: "BYTE" = None
    self.tblidx: "TBLIDX" = None

@dataclass  # was a struct
class sITEM_BULK_CREATE_SUB_DATA:
    self.tblidx: "TBLIDX" = None
    self.byPlace: "BYTE" = None
    self.byPos: "BYTE" = None
    self.byKeyPlace: "BYTE" = None
    self.byKeyPos: "BYTE" = None

#NEW
class eITEM_MATERIAL_TYPE(IntEnum):
    ITEM_MATERIAL_TYPE_ETC = 0
    ITEM_MATERIAL_TYPE_STONE = auto()
    ITEM_MATERIAL_TYPE_WOOD = auto()
    ITEM_MATERIAL_TYPE_FABRIC = auto()
    ITEM_MATERIAL_TYPE_SKIN = auto()
    ITEM_MATERIAL_TYPE_MATAL = auto()

    ITEM_MATERIAL_TYPE_COUNT = auto()
    ITEM_MATERIAL_TYPE_FIRST = ITEM_MATERIAL_TYPE_ETC
    ITEM_MATERIAL_TYPE_LAST = ITEM_MATERIAL_TYPE_MATAL

class eITEM_MATERIAL_TYPE_BIT_FLAG(IntEnum):
    ITEM_MATERIAL_TYPE_BIT_FLAG_NOTHING = MAKE_BIT_FLAG( ITEM_MATERIAL_TYPE_ETC )
    ITEM_MATERIAL_TYPE_BIT_FLAG_STONE = MAKE_BIT_FLAG( ITEM_MATERIAL_TYPE_STONE )
    ITEM_MATERIAL_TYPE_BIT_FLAG_WOOD = MAKE_BIT_FLAG( ITEM_MATERIAL_TYPE_WOOD )
    ITEM_MATERIAL_TYPE_BIT_FLAG_FABRIC = MAKE_BIT_FLAG( ITEM_MATERIAL_TYPE_FABRIC )
    ITEM_MATERIAL_TYPE_BIT_FLAG_SKIN = MAKE_BIT_FLAG( ITEM_MATERIAL_TYPE_SKIN )
    ITEM_MATERIAL_TYPE_BIT_FLAG_MATAL = MAKE_BIT_FLAG( ITEM_MATERIAL_TYPE_MATAL )

    ITEM_MATERIAL_TYPE_BIT_FLAG_START = ITEM_MATERIAL_TYPE_BIT_FLAG_STONE
    ITEM_MATERIAL_TYPE_BIT_FLAG_LAST = ITEM_MATERIAL_TYPE_BIT_FLAG_MATAL

class eITEM_RANDOM_OPTION_TYPE(IntEnum):
    eITEM_RANDOM_OPTION_TYPE_NORMAL = 0
    eITEM_RANDOM_OPTION_TYPE_BEAD01 = 6
    eITEM_RANDOM_OPTION_TYPE_BEAD02 = 7
    eITEM_RANDOM_OPTION_TYPE_COUNT = auto()

    eITEM_RANDOM_OPTION_TYPE_INVALID = 0xFF
    eITEM_RANDOM_OPTION_TYPE_MAX_BEAD = 0x2

class eITEM_CREATE_TYPE(IntEnum):
    eITEM_CREATE_NORMAL = auto()
    eITEM_CREATE_TRADE = auto()
    eITEM_CREATE_UNSTACK = auto()
    eITEM_CREATE_DROP_PICKUP = auto()
    eITEM_CREATE_EXCHANGE_BUY = auto()

class eITEM_USE_VALID_STATE(IntEnum):
    ITEM_USE_VALID_STATE_NOT_TRANSFORMED = 0  # item only use-able when player is not transformed
    ITEM_USE_VALID_STATE_STANDING = auto()  #item only use-able when player is standing
    ITEM_USE_VALID_STATE_NOT_UNKNOWN2 = auto()
    ITEM_USE_VALID_STATE_NOT_UNKNOWN3 = auto()
    ITEM_USE_VALID_STATE_NOT_UNKNOWN4 = auto()
    ITEM_USE_VALID_STATE_NOT_UNKNOWN5 = auto()
    ITEM_USE_VALID_STATE_NOT_UNKNOWN6 = auto()
    ITEM_USE_VALID_STATE_NOT_UNKNOWN7 = auto()

    ITEM_USE_VALID_STATE_COUNT = auto()

# #pragma pack()
