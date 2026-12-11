# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CharSelectGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/CharSelectGui.h` (108 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: CharCreateGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2006. 12. 8
# Update		: 2007. 10. 11
# Abstract		:
#
# Desc			: CCharSelectGui

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# gui
from gui_button import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from Inputhandler import *  # noqa: F403 (it is fine)

# dbo
from Windowby3 import *  # noqa: F403 (it is fine)

CCharSelecterGui = object  # forward declaration (python: "what is a forward declaration")
CChannelSelectGui = object  # forward declaration (python: "what is a forward declaration")
CCharacterInfoGui = object  # forward declaration (python: "what is a forward declaration")
CAccountGui = object  # forward declaration (python: "what is a forward declaration")


class CCharSelectGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class eRotation(IntEnum):
        ER_STOP = auto()
        ER_TURN_LEFT = auto()
        ER_TURN_RIGHT = auto()

    @dataclass  # was a struct
    class sMOUSE_ROL:
        self.bPressLeft: "RwBool" = None
        self.iOldX: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def GetSelectedChannelIndex(self) -> "RwUInt8": ...

    # 캐릭터 스테이지(로비)에서의 GUI의 컨트롤의 위한 함수
    def SwitchDialog(self, bShow) -> "VOID": ...
    def EnableButtons(self, bEnable) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def LocateComponent(self, IWidth, IHeight) -> "VOID": ...

    def OnPress_LeftTurnButton(self, pComponent) -> "VOID": ...
    def OnPress_RightTurnButton(self, pComponent) -> "VOID": ...
    def OnRelease_TurnButton(self, pComponent) -> "VOID": ...
    def OnClickedGameStartButton(self, pComponent) -> "VOID": ...
    def OnClickedExitButton(self, pComponent) -> "VOID": ...
    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> "VOID": ...
    def OnCaptureMouseUp(self, key) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotPressLeftButton: "gui.CSlot" = None
    self.m_slotReleaseLeftButton: "gui.CSlot" = None
    self.m_slotPressRightButton: "gui.CSlot" = None
    self.m_slotReleaseRightButton: "gui.CSlot" = None
    self.m_slotGameStartButton: "gui.CSlot" = None
    self.m_slotExitButton: "gui.CSlot" = None
    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotCaptureWheelMove: "gui.CSlot" = None
    self.m_slotCaptureMouseUp: "gui.CSlot" = None

    self.m_pLeftRotButton: "gui.CButton" = None  #/< 왼쪽 회전 버튼
    self.m_pRightRotButton: "gui.CButton" = None  #/< 오른쪽 회전 버튼
    self.m_pGameStartButton: "gui.CButton" = None  #/< 게임 시작 버튼
    self.m_pExitButton: "gui.CButton" = None  #/< 나가기 버튼

    self.m_pAccountGui: "CAccountGui" = None  #/< 계정 정보 GUI
    self.m_pCharacterInfoGui: "CCharacterInfoGui" = None  #/< 캐릭터 정보 GUI
    self.m_pCharSelecterGui: "CCharSelecterGui" = None  #/< 캐릭터 선택기 GUI
    self.m_pChannelSelectGui: "CChannelSelectGui" = None  #/< 채널 셀렉트 GUI

    self.m_byRotationState: "RwUInt8" = None  #/< 캐릭터 회전상태

    self.m_tMouseRol: "sMOUSE_ROL" = None  #/< 마우스를 이용한 캐릭터 회전
