# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/HintSideIconGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/HintSideIconGui.h` (312 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: HintSideIconGui.h
# Author		: Kim Jinsung -> Cho Haesung(2007. 1. 16)
# Copyright		: (주)NTL
# Date			: 2007. 6. 13
# Abstract		:
#
# Desc			: PoPo Icon을 통하여 Html 데이타를 출력
# CHelpHintConditionCheck			// Hint가 나올 조건을 체크하는 클래스
# CHintSideIconGui				// PoPo Icon의 Side icon
# CHelpHintSideViewGui			// PoPo Icon을 통해서 보여지는 도움말(F1)
# CGuideHintSideViewGui			// PoPo Icon을 통해서 보여지는 Html, Flash 도움말

# pragma once: Python only imports a module once, so this is now a feature

from NtlSharedType import *  # noqa: F403 (it is fine)
from WindowBy3 import *  # noqa: F403 (it is fine)

##define dHINTSIDEICON_DEBUG
dHINT_HELP_DEFAULT_HEIGHT = 60 // HelpHintText를 제외한 Component 높이
dHINT_HELP_OPEN_POS_BY_BOTTOM = 35 // HelpHintIcon에서 Bottom 값
dHINT_HTML_DIRECTORY_GUIDE = "script\\guide\\"

sHELP_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sGUIDE_HINT_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
SNtlEventRegSideHintIcon = object  # forward declaration (python: "what is a forward declaration")

CHint = object  # forward declaration (python: "what is a forward declaration")
CHelpHintConditionCheck = object  # forward declaration (python: "what is a forward declaration")
CHintSideIconGui = object  # forward declaration (python: "what is a forward declaration")
CHelpHintSideViewGui = object  # forward declaration (python: "what is a forward declaration")
CHelpHintConditionCheck = object  # forward declaration (python: "what is a forward declaration")

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Class : CHelpHintConditionCheck
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#
# \ingroup client
# \brief 도움말 힌트가 나오는 상황을 체크하는 클래스
class CHelpHintConditionCheck(RWS.CEventHandler):
    # protected:  (we are all consenting adults here)
    class eHELPHINT_CONDITION_CHECK(IntEnum):
        LEVEL_2 = 0
        LEVEL_3 = auto()  #/ level 1 도달
        LEVEL_4 = auto()
        LEVEL_5 = auto()
        LEVEL_6 = auto()
        LEVEL_7 = auto()
        LEVEL_8 = auto()
        LEVEL_9 = auto()
        LEVEL_10 = auto()
        LEVEL_15 = auto()
        LEVEL_20 = auto()  # 10
        LEVEL_25 = auto()
        LEVEL_30 = auto()
        FIRST_BATTLE_FINISH = auto()  #/ 처음 전투가 끝나고 나서
        FIRST_FAINT = auto()  #/	처음 실신했을 때
        FIRST_CLICK_WARHOUSENPC = auto()  #/ 처음 창고NPC를 클릭 할 때
        FIRST_LEARN_DASH = auto()  #/ 처음 대시를 배웠을 때
        FIRST_CLICK_SHOPNPC = auto()  #/ 처음 상점 NPC를 클릭할 때
        FIRST_LEARN_CHARGE = auto()  #/ 처음 차지를 배웠을 때
        FIRST_LEARN_HTB = auto()  #/ 처음 HTB를 배웠을 때
        FIRST_CLICK_MOB = auto()  # 20				/// 처음 몹을 클릭했을 때

        FIRST_LOOT_ITEM = auto()  #/ 최초 item 루팅
        FIRST_IN_MAINWORLD = auto()  #/ 최초 월드 진입시 NPC dialog에 대한 help hint
        FIRST_LOOT_EQUIP = auto()  #/ 최초 장비item 루팅
        FIRST_KILL_MOB = auto()  #/ 최초 Mob 사냥
        FIRST_DOWN_DURABILITY = auto()  #/ 최초 장비 내구도 다운
        FIRST_LOOT_HOIPOISTONE = auto()  #/ 호이포이스톤 item 루팅
        FIRST_OPEN_CAPSULEKIT = auto()  #/ 최초 open inventory
        FIRST_USE_SCOUTER = auto()  #/ 최초 use scouter

        FIRST_INTO_TMQ = auto()

    TBLIDXVEC = list
    HELPMAP = dict

    # protected:  (we are all consenting adults here)
    self.m_mapHelpHint: "HELPMAP" = None
    self.m_uiHelpHint: "RwUInt32" = None
    self.m_bRegNewHint: "RwBool" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, msg) -> None: ...

    # protected:  (we are all consenting adults here)
    def RegHelpHint(self, byID) -> "RwBool": ...
    def IsRegedHelpHint(self, byID) -> "RwBool": ...
    def SendPacketHintReq(self) -> None: ...

    def IsHelpHint_First_Battle_Finish(self, msg) -> "RwBool": ...
    def IsHelpHint_First_Faint(self, msg) -> "RwBool": ...
    def IsHelpHint_First_Click_Mob(self, msg) -> "RwBool": ...
    def IsHelpHint_Learn_HTBSkill(self, msg) -> "RwBool": ...
    def IsHelpHint_Learn_Skill(self, msg, eHelpHint, uiSkill) -> "RwBool": ...
    def IsHelpHint_Level(self, msg, eHelpHint, uiLevel) -> "RwBool": ...
    def IsHelpHint_First_Click_NPC(self, msg, eHelpHint, uiNPC) -> "RwBool": ...
    def IsHelpHint_First_Into_Tmq(self, msg) -> "RwBool": ...
    def IsHelpHint_First_TSItemGet(self, msg) -> "RwBool": ...  #/ 최초 item 루팅
    def IsHelpHint_EndterWorldNPCDialog(self, msg) -> "RwBool": ...  #/ 최초 월드 진입시 NPC dialog에 대한 help hint
    def IsHelpHint_First_TSItemGetEquip(self, msg) -> "RwBool": ...  #/ 최초 장비item 루팅
    def IsHelpHint_First_AvatarKillMob(self, msg) -> "RwBool": ...  #/ 최초 Mob 사냥
    def IsHelpHint_First_SobEquipItemDurDown(self, msg) -> "RwBool": ...  #/ 최초 장비 내구도 다운
    def IsHelpHint_First_TSItemGetHoipoiStone(self, msg) -> "RwBool": ...  #/ 호이포이스톤 item 루팅
    def IsHelpHint_First_OpenBagGui(self, msg) -> "RwBool": ...  #/ 최초 open inventory
    def IsHelpHint_First_OpenScouterBackgroundGui(self, msg) -> "RwBool": ...  #/ 최초 use scouter

class CHintSideIconGui(CSideIconBase, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    HINTVEC = list

    # protected:  (we are all consenting adults here)
    self.m_pIconButton: "gui.CButton" = None

    self.m_slotIconButtonClicked: "gui.CSlot" = None

    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    self.m_vecHelpHint: "HINTVEC" = None
    self.m_helpHintConditionCheck: "CHelpHintConditionCheck" = None

    self.m_feEffect: "gui.CFlickerEffect" = None


    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def HandleEvents(self, msg) -> None: ...

    def UpdateHint(self) -> "RwBool": ...
    def ShowHint(self) -> None: ...
    def HideHint(self) -> None: ...
    def ShowHintView(self) -> None: ...

    def OnSideViewClosed(self) -> None: ...
    def OnIconButtonClicked(self, pComponent) -> None: ...
    def OnPaint(self) -> None: ...
    def OnMove(self, nOldX, nOldY) -> None: ...


#
# \ingroup client
# \brief 도움말 힌트 SideView
class CHelpHintSideViewGui(CSideViewBase, RWS.CEventHandler):
    # protected:  (we are all consenting adults here)
    self.m_pHelpHintTitle: "gui.CStaticBox" = None
    self.m_pHelpHintText: "gui.CStaticBox" = None
    self.m_pCloseButton: "gui.CButton" = None
    self.m_pOpenButton: "gui.CButton" = None

    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotOpenButtonClicked: "gui.CSlot" = None
    self.m_slotCloseButtonClicked: "gui.CSlot" = None

    self.m_pHelpHintData: "sHELP_TBLDAT" = None
    self.m_BackPanel: "CWindowby3" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, msg) -> None: ...

    def OnPaint(self) -> None: ...
    def OnMove(self, iOldX, iOldY) -> None: ...
    def OnOpenButtonClicked(self, pComponent) -> None: ...
    def OnCloseButtonClicked(self, pComponent) -> None: ...

    def OnPressESC(self) -> None: ...
    def OnSideViewOpen(self, pData) -> None: ...
    def OnSideViewClose(self) -> None: ...
    def OnSideViewLocate(self, rectSideIcon) -> None: ...

    def ShowHelpHint(self, pTableData) -> None: ...

#
# \ingroup client
# \brief Html or Flash 도움말
class CGuideHintSideViewGui(CSideViewBase, RWS.CEventHandler):
    # protected:  (we are all consenting adults here)
    class eGUIDE_ALIGN_VERTICAL(IntEnum):
        GUIDE_LEFT = 1
        GUIDE_CENTER = 2
        GUIDE_RIGHT = 3

    class eGUIDE_ALIGN_HORIZONTAL(IntEnum):
        GUIDE_TOP = 1
        GUIDE_MIDDLE = 2
        GUIDE_BOTTOM = 3

    class eGUIDE_TYPE(IntEnum):
        GUIDE_FLASH = 1
        GUIDE_HTML = 2

    # protected:  (we are all consenting adults here)
    self.m_pCloseButton: "gui.CButton" = None
    self.m_pHtmlBox: "gui.CHtmlBox" = None
    self.m_pFlash: "gui.CFlash" = None

    self.m_slotCloseButtonClicked: "gui.CSlot" = None

    self.m_pGuideHintData: "sGUIDE_HINT_TBLDAT" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> None: ...

    def HandleEvents(self, msg) -> None: ...

    def OnCloseButtonClicked(self, pComponent) -> None: ...

    def OnPressESC(self) -> None: ...
    def OnSideViewOpen(self, pData) -> None: ...
    def OnSideViewClose(self) -> None: ...
    def OnSideViewLocate(self, rectSideIcon) -> None: ...

    def SetDialog(self, eGuideType) -> None: ...
    def OpenFlashBox(self, pTableData) -> None: ...
    def OpenHtmlBox(self, pTableData) -> None: ...

#
# \ingroup client
# \brief 문자열 알림말 힌트 SideView

# 알림 메시지가 떠 있을 시간
dSTRING_HINT_LIFE_TIME = 5.0

class CStringHintSideViewGui(CSideViewBase, RWS.CEventHandler):
    # protected:  (we are all consenting adults here)
    self.m_pStringHintTitle: "gui.CStaticBox" = None
    self.m_pStringHintText: "gui.CStaticBox" = None
    self.m_pCloseButton: "gui.CButton" = None

    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotCloseButtonClicked: "gui.CSlot" = None

    self.m_BackPanel: "CWindowby3" = None

    self.m_fCurrentTime: "RwReal" = None
    self.m_fLifeTime: "RwReal" = None
    self.m_bNotifyShow: "RwBool" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, msg) -> None: ...
    def Update(self, fElapsed) -> None: ...

    def OnPaint(self) -> None: ...
    def OnMove(self, iOldX, iOldY) -> None: ...
    def OnCloseButtonClicked(self, pComponent) -> None: ...

    def OnPressESC(self) -> None: ...
    def OnSideViewOpen(self, pData) -> None: ...
    def OnSideViewClose(self) -> None: ...
    def OnSideViewLocate(self, rectSideIcon) -> None: ...

    def StartStringHint(self) -> None: ...
    def EndStringHint(self) -> None: ...

    def ShowStringHint(self, pwcTitle, pwcText) -> None: ...
