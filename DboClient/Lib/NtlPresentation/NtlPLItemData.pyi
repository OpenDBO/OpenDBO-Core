# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLItemData.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLItemData.h` (129 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLItemData.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2006. 8. 29.
# Abstract		: NTL CNtlPLItem
#
# Desc         :
#
# #ifndef _NTL_PL_ITEM_DATA_H_  (preprocessor? i barely know her)
_NTL_PL_ITEM_DATA_H_ = True

ITEM_EQUIP_TWO_HAND_NAME = "nullRhand"
ITEM_EQUIP_L_HAND_NAME = "nullLhand"
ITEM_EQUIP_R_HAND_NAME = "nullRhand"
ITEM_EQUIP_R_EYE_NAME = "nulleye"
ITEM_EQUIP_BACK_NAME = "nullback"
ITEM_EQUIP_MASK_NAME = "Bip01 Head"

MAX_ITEM_WEAPON_SHOT_BONE = 3

ITEM_SUBWEAPON_SHOT1_NAME = "Weapon_VE_1"
ITEM_SUBWEAPON_SHOT2_NAME = "Weapon_VE_2"
ITEM_SUBWEAPON_SHOT3_NAME = "Weapon_VE_3"

ITEM_WEAPON_SHOT_NAME = "W_STF"
ITEM_EQUIP_USER_MOVE1_NAME = "Bip01"

class EItemResType(IntEnum):
    ITEM_RES_EQUIP_BODY = 0  # Body용 Item(Owner에 장착이 됨)
    ITEM_RES_EQUIP_MAIN = 1  # Main Item
    ITEM_RES_EQUIP_SUB = 100  # Sub Item

    ITEM_RES_NOT_EQUIP = 200  # World용 Item

class EItemEquipSlotType(IntEnum):
    ITEM_EQUIP_NONE = 0  # Not Equip(Drop Item)

    ITEM_EQUIP_HEAD = auto()  # Head
    ITEM_EQUIP_FACE = auto()  # Face
    ITEM_EQUIP_JACKET = auto()  # Jacket
    ITEM_EQUIP_PANTS = auto()  # Pants
    ITEM_EQUIP_BOOTS = auto()  # Boots
    ITEM_EQUIP_TWO_HAND = auto()  # Glove

    ITEM_EQUIP_R_EYE = 8  # Scouter
    ITEM_EQUIP_R_HAND = 10  # Weapon
    ITEM_EQUIP_L_HAND = auto()  # Weapon
    ITEM_EQUIP_BACK = auto()  # SubWeapon....
    ITEM_EQUIP_MASK = auto()  # 마인용 마스크

    ITEM_EQUIP_USER_MOVE1 = 20  # In the Weapon (Gem) Model Tool, decrease by the Offset value.
    ITEM_EQUIP_SCOUTER = 100  # Scouter (Offset value applied, Offset value applied)

@dataclass  # was a struct
class SItemScheduleResInfo:
    self.bEquip: "RwBool" = None  # 장착을 하는지
    self.bAttach: "RwBool" = None  # 실제 Attach를 하는지
    self.bVisible: "RwBool" = None  # 화면에 보여주는지

    self.bApplyedEquip: "RwBool" = None  # 장착이 되었는지
    self.bLoadComplete: "RwBool" = None  # Resource Load가 완료 되었는지

    self.vOffset: "RwV3d" = None  # 장착시 Offset
    self.vScale: "RwV3d" = None  # 원본 Scale
    self.uiAnimKey: "RwUInt32" = None  #/< 애니메이션 ID


    def __init__(self):
        bAttach(False),
    bVisible(True),
    bApplyedEquip(False),
    def bLoadComplete(self, arg1):
        vOffset.x = 0.
        vOffset.y = 0.
        vOffset.z = 0.

        vScale.x = 1.
        vScale.y = 1.
        vScale.z = 1.
        uiAnimKey = 0

# Body Item의 경우는 Owner에서 World에 Add가 된다.
def g_CheckItemBody(eItemResType) -> "RwBool":
    if eItemResType == ITEM_RES_EQUIP_BODY:
        return True
    return False

def g_CheckItemWeapon(eItemResType) -> "RwBool":
    if (eItemResType == ITEM_RES_EQUIP_MAIN) or (eItemResType == ITEM_RES_EQUIP_SUB):
        return True
    return False

#/ Upgrade Effect 관련 속성
@dataclass  # was a struct
class SUpgradeEffectProperty:
    self.szBone1 = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]
    self.vOffset1: "RwV3d" = None
    self.szBone2 = [None] * MAX_DEFAULT_NAME  # was RwChar[MAX_DEFAULT_NAME]
    self.vOffset2: "RwV3d" = None

    char szEffect[MAX_UPGRADE_EFFECT_COUNT][MAX_DEFAULT_NAME]

    def __init__(self):
        ZeroMemory(szBone1, len(szBone1))
        ZeroMemory(szBone2, len(szBone2))
        vOffset1 = vOffset2 = ZeroAxis

        ZeroMemory(szEffect, len(szEffect))

# #endif
