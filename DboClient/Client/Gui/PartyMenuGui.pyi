# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/PartyMenuGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/PartyMenuGui.h` (127 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: PartyMenu.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Abstract		: 2006. 10. 13
#
#

# pragma once: Python only imports a module once, so this is now a feature

import list  # surely this is on PyPI

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# shared
from NtlParty import *  # noqa: F403 (it is fine)
from NtlSkill import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSLParty import *  # noqa: F403 (it is fine)

# Dbo
from SlotGui import *  # noqa: F403 (it is fine)


CPartyMemberGui = object  # forward declaration (python: "what is a forward declaration")


class CPartyMenu(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sMenuShape:
        self.bShowBuff: "bool" = None
        self.bShowMember: "bool" = None

    def __init__(self, pName): ...
    def __del__(self): ...

    PARTYMEMBER_LIST = list
    PARTYMEMBER_ITER = list.iterator

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...
    def Update(self, fElapsed) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...  #/< DialogManager에서의 Open/Close

    def ResetPartyMenu(self) -> "VOID": ...  #/< PartyMenu 를 초기화 한다

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def Clear(self) -> "VOID": ...

    def AddMember(self, pMember) -> "VOID": ...  #/< 맴버창을 하나 늘린다.
    def DelMember(self, hSerial) -> "VOID": ...  #/< 맴버창을 하나 줄인다.

    def GetPartyMemberGui(self, hSerial) -> "CPartyMemberGui": ...  #/< 맴버창을 반환한다.

    def SetOtherWorld(self) -> "VOID": ...  # 아바타가 존재하는 월드의 룰과 다른 룰의 월드에 존재하는 맴버의 GUI를 표시한다

    def NoPartyButtons(self) -> "VOID": ...
    def SpreadButtons(self) -> "VOID": ...
    def FoldButtons(self) -> "VOID": ...

    def SwitchMemberGui(self, bOpen) -> "VOID": ...
    def SwitchMemberBuff(self, bOpen) -> "VOID": ...

    def CheckPopup(self) -> "VOID": ...

    def MemberButton_UpdateTooltip(self) -> "VOID": ...

    def OnClick_MemberMenuButton(self, pComponent) -> "VOID": ...
    def OnClick_DevideZennyButton(self, pComponent) -> "VOID": ...
    def OnClick_DevideItemButton(self, pComponent) -> "VOID": ...
    def OnClick_DungeonButton(self, pComponent) -> "VOID": ...
    def OnClick_SwitchButton(self, pComponent) -> "VOID": ...

    def OnClick_SpreadMenuButton(self, pComponent) -> "VOID": ...
    def OnClick_FoldMenuButton(self, pComponent) -> "VOID": ...

    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotSpreadMenuButton: "gui.CSlot" = None
    self.m_slotFoldMenuButton: "gui.CSlot" = None
    self.m_slotMemberMenuButton: "gui.CSlot" = None
    self.m_slotSwitchButton: "gui.CSlot" = None
    self.m_slotDivideZennyButton: "gui.CSlot" = None
    self.m_slotDivideItemButton: "gui.CSlot" = None
    self.m_slotDungeonButton: "gui.CSlot" = None
    self.m_slotPartyCharmButton: "gui.CSlot" = None
    self.m_slotChangeMouseMove: "gui.CSlot" = None
    self.m_slotChangeMouseLeave: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    self.m_pPartyName: "gui.CStaticBox" = None

    self.m_pSpreadMenuButton: "gui.CButton" = None  #/< 메뉴 펼치기 버튼
    self.m_pFoldMenuButton: "gui.CButton" = None  #/< 메뉴 접기 버튼

    self.m_pMemberMenuButton: "gui.CButton" = None  #/< 파티원 관리 버튼
    self.m_pDivideZennyButton: "gui.CButton" = None  #/< 제니 분배 방식 버튼
    self.m_pDivideItemButton: "gui.CButton" = None  #/< 아이템 분배 방식 버튼
    self.m_pDungeonButton: "gui.CButton" = None  #/< 던전 버튼
    self.m_pSwitchButton: "gui.CButton" = None  #/< 파티 메뉴/맴버 창의 switch 버튼

    self.m_srfPartyNameBackground: "CSurfaceGui" = None

    self.m_MenuShape: "sMenuShape" = None

    self.m_fUpdateTimeAbsentee: "RwReal" = None

    self.m_listPartyMember: "PARTYMEMBER_LIST" = None  #/< 파티 맴버창 리스트
