# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlMascot.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlMascot.h` (120 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSharedDef import *  # noqa: F403 (it is fine)

#-----------------------------------------------------------------------------------
# NtlMascot 3.12.2014
#-----------------------------------------------------------------------------------

DBO_MAX_LENGTH_MASCOT_NAME_TEXT = 32
DBO_MASCOT_MAX_SP = 1000
GMT_MAX_PC_HAVE_MASCOT = 40
DBO_MASCOT_MAX_SKILL_COUNT = 4
DBO_MASCOT_MAX_LOOT = 20
DBO_MASCOT_REMOTE_SELL_TAX_RATE = 10  # percent of a remote sale the server keeps when the skill gives no rate

class eMASCOT_MODEL_TYPE(IntEnum):
    MASCOT_MODEL_TYPE_ANIMAL = auto()
    MASCOT_MODEL_TYPE_HUMAN_ANIMAL = auto()
    MASCOT_MODEL_TYPE_DINOSAUR = auto()
    MASCOT_MODEL_TYPE_ALIEN = auto()
    MASCOT_MODEL_TYPE_ANDROID = auto()
    MASCOT_MODEL_TYPE_ROBOT = auto()
    MASCOT_MODEL_TYPE_DRAGON = auto()
    MASCOT_MODEL_TYPE_DEVIL = auto()
    MASCOT_MODEL_TYPE_UNDEAD = auto()
    MASCOT_MODEL_TYPE_PLANT = auto()
    MASCOT_MODEL_TYPE_INSECT = auto()
    MASCOT_MODEL_TYPE_HUMAN = auto()
    MASCOT_MODEL_TYPE_NAMEC = auto()
    MASCOT_MODEL_TYPE_MAJIN = auto()
    MASCOT_MODEL_TYPE_NON_LIVING = auto()
    MASCOT_MODEL_TYPE_EGG = auto()

    MASCOT_MODEL_TYPE_COUNT = auto()
    MASCOT_MODEL_TYPE_FIRST = MASCOT_MODEL_TYPE_ANIMAL
    MASCOT_MODEL_TYPE_LAST = MASCOT_MODEL_TYPE_COUNT - 1

# GU_MASCOT_EMOTION_NFY / GU_MASCOT_EX_EMOTION_NFY byEmotionType (tw client: effect GME_Mascot_<name> over the mascot)
class eMASCOT_EMOTION(IntEnum):
    MASCOT_EMOTION_WORRY = auto()
    MASCOT_EMOTION_RESPECT = auto()
    MASCOT_EMOTION_WONDER = auto()
    MASCOT_EMOTION_CHEER = auto()
    MASCOT_EMOTION_DISAPPOINTMENT = auto()
    MASCOT_EMOTION_HOORAY = auto()
    MASCOT_EMOTION_BORED = auto()
    MASCOT_EMOTION_MISS = auto()
    MASCOT_EMOTION_SKILL = auto()  # skill animation only, no effect

    MASCOT_EMOTION_COUNT = auto()
    MASCOT_EMOTION_EFFECT_COUNT = MASCOT_EMOTION_SKILL

# zeni a remote sale (mascot skill) pays for an item worth dwPrice; nTaxRate in percent. Shared so the
# remote sell window shows what the server pays.
def Dbo_GetMascotRemoteSellPrice(dwPrice, nTaxRate) -> "DWORD":
    if dwPrice == 0:
        return 0

    if nTaxRate < 0:
        nTaxRate = 0
    elif nTaxRate > 100:
        nTaxRate = 100

    # a sold item pays at least 1 zeni
    dwPaid = DWORD(double(dwPrice) * (100 - nTaxRate) / 100.0)
    return dwPaid > 0 ? dwPaid : 1

# a sealed mascot (ITEM_TYPE_MASCOT_SEAL) keeps the mascot in the random options of the item, tw layout
class eMASCOT_SEAL_OPTION(IntEnum):
    MASCOT_SEAL_OPTION_TBLIDX = auto()
    MASCOT_SEAL_OPTION_VP = auto()  # max vp, the mascot comes back with full vp
    MASCOT_SEAL_OPTION_RANK = auto()
    MASCOT_SEAL_OPTION_EXP = auto()
    MASCOT_SEAL_OPTION_SKILL_FIRST = auto()  # one option per skill slot


# #pragma pack(1)
@dataclass  # was a struct
class sMASCOT_DATA:
    self.tblidx: "TBLIDX" = None
    self.dwCurVP: "DWORD" = None
    self.index: "BYTE" = None  #the pet index like slotid(skillindex) for skill

@dataclass  # was a struct
class sMASCOT_DATA_EX:
    self.tblidx: "TBLIDX" = None

    self.wunknown: "WORD" = None
    self.wunknown2: "WORD" = None

    self.itemTblidx: "TBLIDX" = None

    self.dwCurVP: "DWORD" = None
    self.dwMaxVP: "DWORD" = None

    self.dwCurExp: "DWORD" = None

    self.byItemRank: "BYTE" = None

    self.skillTblidx = [None] * DBO_MASCOT_MAX_SKILL_COUNT  # was TBLIDX[DBO_MASCOT_MAX_SKILL_COUNT]

    self.byIndex: "BYTE" = None

    self.byUnknown: "BYTE" = None

# #pragma pack()
