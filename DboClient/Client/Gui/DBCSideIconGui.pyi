# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DBCSideIconGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DBCSideIconGui.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DBCSideIcon.h
# Author		: agebreak
# Copyright		: (주)NTL
# Date			: 2007. 7. 27
# Abstract		:
#
# Desc			: 드래곤볼 수집 관련 사이드 아이콘

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)

# share
from NtlTimeQuest import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# dbo
from Windowby3 import *  # noqa: F403 (it is fine)
from SideIconGui import *  # noqa: F403 (it is fine)

class CDBCSideIconGui(CSideIconBase, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def OnSideViewClosed(self) -> "VOID": ...
    def OnIconButtonClicked(self, pComponent) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...

    def SetIconImageType(self, eType) -> "VOID": ...
    def GetIconImageType(self) -> "eDBCSideIconType": ...
    def IsCollectComplete(self) -> "RwBool": ...  #/< 드래곤볼을 전부다 수집했는지 체크한다.
    def ResetSheduleInfo(self) -> "VOID": ...  #/< 상태를 서버로 받은 상태로 되돌린다. (드래곤볼 사용후 호출)

    # protected:  (we are all consenting adults here)
    self.m_slotNoSeasonButton: "gui.CSlot" = None
    self.m_slotSeasonButton: "gui.CSlot" = None
    self.m_slotCollectButton: "gui.CSlot" = None

    self.m_pBtnNoSeason: "gui.CButton" = None  #/< 드래곤볼 수집 기간이 아닐때의 표시 아이콘
    self.m_pBtnSeason: "gui.CButton" = None  #/< 드래곤볼 수집 기간일때의 표시 아이콘
    self.m_pBtnCollect: "gui.CButton" = None  #/< 드래곤볼을 다 모은 경우의 표시 아이콘

    self.m_eIconImageType: "eDBCSideIconType" = None
    self.m_bDBCComplete: "RwBool" = None  #/< 드래곤볼을 다 모았는지 유무


class CDBCSideViewGui(CSideViewBase, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def OnPressESC(self) -> "VOID": ...
    def OnSideViewOpen(self, pData) -> "VOID": ...
    def OnSideViewClose(self) -> "VOID": ...
    def OnSideViewLocate(self, rectSideIcon) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...

    def SetState(self, eState) -> "VOID": ...
    def SetNumber(self, iNumber) -> "VOID": ...
    def LocateComponent(self) -> "VOID": ...

    def OnExitClicked(self, pComponent) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnResize(self, iOldW, iOldH) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotCloseButton: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotResize: "gui.CSlot" = None

    self.m_BackPanel: "CWindowby3" = None  #/< 배경

    self.m_pNotify: "gui.CStaticBox" = None  #/< 알림 메세지
    self.m_pTitle: "gui.CStaticBox" = None  #/< Side View 제목
    self.m_pExitButton: "gui.CButton" = None  #/< 닫기 버튼
