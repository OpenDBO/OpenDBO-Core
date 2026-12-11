# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SkillCommon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/SkillCommon.h` (188 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: SkillCommonGui.h
# Desc: Skill Master, Skill Gui간의 공통된 클래스 선언.
#
# 2007.9.3 Peessi@hitel.net
# To Be Desired:
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __SKILL_COMMON_H__  (preprocessor? i barely know her)
__SKILL_COMMON_H__ = True

sTBLDAT = object  # forward declaration (python: "what is a forward declaration")
sSKILL_TBLDAT = object  # forward declaration (python: "what is a forward declaration")  #/ woosungs_test 20090730
CNtlSobIcon = object  # forward declaration (python: "what is a forward declaration")
CNtlSobNpc = object  # forward declaration (python: "what is a forward declaration")

class CSkillGuiItem:
    # public:  (we are all consenting adults here)
    #! Enum
    class TYPE(IntEnum):
        SKILL = auto()
        HTB = auto()
        ACTION = auto()

    #! Constructors and Destructor
    def __init__(self, NULL):
        pass
    def __init__(self, pIcon, pData, eType):
        pass
    def __del__(self, arg1):
        pass

    #! Attributes
    def IsUseable(self, arg1) -> "RwBool":
        return m_pIcon ? True : False

    def GetIcon(self, arg1) -> "CNtlSobIcon":
        return m_pIcon
    def GetData(self, arg1) -> "sTBLDAT":
        return m_pData
    def GetType(self, arg1) -> "TYPE":
        return m_eType

    def SetIcon(self, pIcon) -> "VOID":
        m_pIcon = pIcon
    def SetData(self, pData) -> "VOID":
        m_pData = pData
    def SetType(self, eType) -> "VOID":
        m_eType = eType

    #! Variables
    # protected:  (we are all consenting adults here)
    self.m_pIcon: "CNtlSobIcon" = None
    self.m_pData: "sTBLDAT" = None
    self.m_eType: "TYPE" = None

class eSKILLRQSTATE(IntEnum):
    SRQ_FLAG_INITIAL = 0x0000
    SRQ_FLAG_NOT_LEARN_SKILL = 0x0001  # 미리 배워야 하는 스킬때문에 배울 수 없다.
    SRQ_FLAG_NOT_LEARN_LEVEL = 0x0002  # 레벨이 낮아 스킬을 배울 수 없다.
    SRQ_FLAG_CAN_LEARN_BY_SKILLMASTER = 0x0004  # 스킬마스터에게 스킬을 배울 수 있다.
    SRQ_FLAG_CAN_LEARN_BY_SELF = 0x0008  # 자신이 직접 스킬을 배울 수 있다.
    SRQ_FLAG_NOT_UPGRADE_SKILLEXP = 0x0010  # 스킬 경험치가 낮아 업그레이드를 할 수 없다.
    SRQ_FLAG_NOT_UPGRADE_LEVEL = 0x0020  # 레벨이 낮아 업그레이드를 할 수 없다.
    SRQ_FLAG_CAN_UPGRADE = 0x0040  # 업그레이드를 할 수 있다.
    SRQ_FLAG_MASTER = 0x0080  # 스킬을 마스터 했다.
    SRQ_FLAG_LEARNED = 0x0100  # 이미 배운 스킬이다.
    SRQ_FLAG_NOT_LEARN_CLASS = 0x0200  # 클래스가 안맞아 배울수 없다.
    SRQ_FLAG_NOT_LEARN_CHANGECLASSRIGHT = 0x0400  # 마스터리는 전직권한을 얻어야 배울 수 있다.

#! examin												/// woosungs_test 20090730
class SkillCommonLogic:  # namespace (namespaces are just classes if you squint)
    def IsLearnable(eType, pItemTblData) -> "RwBool": ...
    def ExmineRQBySkill(pItemTblData, bExceptSelfLearn=True) -> "RwUInt32": ...
    def ExmineRQByHTB(pItemTblData) -> "RwUInt32": ...

SKILLWND_ITEM_WIDTH = 278
SKILLWND_ITEM_HEIGHT = 66

SKILLWND_ITEM_ICON_X = 9
SKILLWND_ITEM_ICON_Y = 11
SKILLWND_ITEM_ICON_WIDTH = 32
SKILLWND_ITEM_ICON_HEIGHT = 32

SKILLWND_ITEM_BAR_X = 86
SKILLWND_ITEM_BAR_Y = 46
SKILLWND_ITEM_BAR_WIDTH = 100
SKILLWND_ITEM_BAR_HEIGHT = 10

SKILLWND_ITEM_BUTTON_X = 4
SKILLWND_ITEM_BUTTON_Y = 46
SKILLWND_ITEM_BUTTON_WIDTH = 42
SKILLWND_ITEM_BUTTON_HEIGHT = 16

SKILLWND_ITEM_RQ_X = 240
SKILLWND_ITEM_RQ_Y = 27
SKILLWND_ITEM_RQ_WIDTH = 33
SKILLWND_ITEM_RQ_HEIGHT = 33

SKILLWND_ITEM_RPTYPE_X = 31
SKILLWND_ITEM_RPTYPE_Y = 46
SKILLWND_ITEM_RPTYPE_WIDTH = 12
SKILLWND_ITEM_RPTYPE_HEIGHT = 12

SKILLWND_TEXT_NAME_X = 56
SKILLWND_TEXT_NAME_Y = 3
SKILLWND_TEXT_NAME_WIDTH = 214
SKILLWND_TEXT_NAME_HEIGHT = 20

SKILLWND_TEXT_GRADE_X = 0
SKILLWND_TEXT_GRADE_Y = 1
SKILLWND_TEXT_GRADE_WIDTH = 52
SKILLWND_TEXT_GRADE_HEIGHT = 15

SKILLWND_ITEM_TEXT_X = 0
SKILLWND_ITEM_TEXT_Y = 0
SKILLWND_ITEM_TEXT_WIDTH = 278
SKILLWND_ITEM_TEXT_HEIGHT = 64

SKILLWND_ITEM_TEXT_EXP_X = 189
SKILLWND_ITEM_TEXT_EXP_Y = 46
SKILLWND_ITEM_TEXT_EXP_WIDTH = 37
SKILLWND_ITEM_TEXT_EXP_HEIGHT = 12

SKILLWND_ITEM_RPMODE_BUTTON_X = 232
SKILLWND_ITEM_RPMODE_BUTTON_Y = 1
SKILLWND_ITEM_RPMODE_BUTTON_WIDTH = 37
SKILLWND_ITEM_RPMODE_BUTTON_HEIGHT = 12

##define SKILLWND_TEXT_CONSUME_TEXT_X		50
##define SKILLWND_TEXT_CONSUME_TEXT_Y		28//25
##define SKILLWND_TEXT_CONSUME_TEXT_WIDTH	43
##define SKILLWND_TEXT_CONSUME_TEXT_HEIGHT	17
#
##define SKILLWND_TEXT_REQUIRE1_TEXT_X		104
##define SKILLWND_TEXT_REQUIRE1_VALUE_X		124
##define SKILLWND_TEXT_REQUIRE2_TEXT_X		154
##define SKILLWND_TEXT_REQUIRE2_VALUE_X		174
##define SKILLWND_TEXT_REQUIRE_Y				30//27

SKILLWND_TEXT_EFFECT_X = 57
SKILLWND_TEXT_EFFECT_Y = 29
SKILLWND_TEXT_EFFECT_WIDTH = 210
SKILLWND_TEXT_EFFECT_HEIGHT = 14

SKILLWND_TEXT_HELP_X = 57
SKILLWND_TEXT_HELP_Y = 44//41
SKILLWND_TEXT_HELP_WIDTH = 210
SKILLWND_TEXT_HELP_HEIGHT = 14

SKILLWND_ITEM_ZENNYMARK_X = 57
SKILLWND_ITEM_ZENNYMARK_Y = 44
SKILLWND_ITEM_ZENNYMARK_WIDTH = 13
SKILLWND_ITEM_ZENNYMARK_HEIGHT = 14

SKILLWND_TEXT_ZENNY_OFFSET = 5
SKILLWND_TEXT_SP_OFFSET = 10

SKILLWND_TEXT_COST_X = 83
SKILLWND_TEXT_COST_Y = 47//44

SKILLWND_TEXT_ACTIONCOMMAND_X = 60

SKILLWND_COLOR_GRADEMASTER = RGB(255,255,64)
SKILLWND_COLOR_CONSUME_TEXT = RGB(0xB7,0xB7,0xB7)
SKILLWND_COLOR_LP = RGB(235,54,72)
SKILLWND_COLOR_EP = RGB(59,212,80)
SKILLWND_COLOR_RP = RGB(255,162,0)
SKILLWND_COLOR_CANLEARN = RGB(0xFF,0xBD,0x1D)
SKILLWND_COLOR_NOTLEARN = RGB(0x8C,0x8C,0x8C)
SKILLWND_COLOR_CANUPGRADE = RGB(0xFF,0xBD,0x1D)
SKILLWND_COLOR_MASTERED = INFOCOLOR_0
SKILLWND_COLOR_COST = RGB(0xFF,0xBD,0x1D)
SKILLWND_COLOR_SP = RGB(0xFF,0xBD,0x1D)
SKILLWND_COLOR_ACTION_COMMANDS = INFOCOLOR_0
SKILLWND_COLOR_ACTION_TEXT = INFOCOLOR_0

SKILLWND_ITEM_LEARN_COLOR_RED = 255
SKILLWND_ITEM_LEARN_COLOR_GREEN = 255
SKILLWND_ITEM_LEARN_COLOR_BLUE = 255
SKILLWND_ITEM_NOT_LEARN_COLOR_RED = 120
SKILLWND_ITEM_NOT_LEARN_COLOR_GREEN = 120
SKILLWND_ITEM_NOT_LEARN_COLOR_BLUE = 120
SKILLWND_ITEM_LEARN_ALPHA = 255
SKILLWND_ITEM_NOT_LEARN_ALPHA = 255

SKILLWND_EXP_FONT_SIZE = 80

SKILLWND_ITEM_BAR_TITLE = "srfEXPTitle"
SKILLWND_ITEM_BAR_SURFACE = "srfSkillExpGauge"
SKILLWND_ITEM_BARBACK_SURFACE = "srfSkillExpGaugeBack"
SKILLWND_UNKNOWN_TEXNAME = "skill_not_learn.png"

# #endif//__SKILL_COMMON_H__
