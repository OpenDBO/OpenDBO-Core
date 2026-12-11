# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CommunityGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/CommunityGui.h` (107 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: CCommunityGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2006. 9. 13
# Abstract		:
#
# Desc			: 커뮤니티 관련 다이얼로그 형틀
# 각각의 페이지 내용은 PageType에 따라 세팅되고
# 메세지와 이벤트도 활성화된 Page에 전달된다.

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# gui
from gui_staticbox import *  # noqa: F403 (it is fine)
from gui_inputbox import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

# client
from SlotGui import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)

CCommunityBase = object  # forward declaration (python: "what is a forward declaration")

class CCommunityGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)

    class eCommunityPageType(IntEnum):
        PAGETYPE_GUILD = auto()
        #PAGETYPE_RAID,

        NUM_PAGE = auto()

        INVALID_PAGE = auto()

    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...  #/< DialogManager에서의 Open/Close

    def SetPageType(self, iPageType) -> "VOID": ...  #/< 해당 페이지를 활성화 시킨다.
    def GetPageType(self) -> "RwInt32": ...  #/< 활성화된 페이지 인덱스 반환

    def GetGuildSelectedID(self) -> "CHARACTERID": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def SetupPage(self, iPage) -> "VOID": ...

    def CloseButtonClicked(self, pComponent) -> "VOID": ...  #/< 닫기 버튼을 눌렀다.
    def OnTabChanged(self, nIndex, nOldIndex) -> "VOID": ...  #/< 탭 버튼을 눌렀다.

    def OnPaint(self) -> "VOID": ...

    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnCaptureMouseDown(self, key) -> "VOID": ...
    def OnClickedBtnHelp(self, pComponent) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotTabChanged: "gui.CSlot" = None
    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None
    self.m_slotCloseButton: "gui.CSlot" = None

    self.m_pDialogName: "gui.CStaticBox" = None  #/< 다이얼로그의 이름 스태틱
    self.m_pExitButton: "gui.CButton" = None  #/< 창닫기 버튼
    self.m_BackLineSurface: "CWindowby3" = None  #/< 백라인

    self.m_pDumyPanel: "gui.CPanel" = None  #/< 더미

    self.m_pTabButton: "gui.CTabButton" = None  #/< 탭 버튼

    self.m_pBtnHelp: "gui.CButton" = None
    self.m_slotClickedBtnHelp: "gui.CSlot" = None

    self.m_iPageType: "RwInt32" = None  #/< 현재의 페이지 타입

    #/< 각 탭별 페이지
    self.m_pTabPage = [None] * NUM_PAGE  # was CCommunityBase[NUM_PAGE]  #/< 각 탭의 GUI
