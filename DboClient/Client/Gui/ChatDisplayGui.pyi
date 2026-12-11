# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ChatDisplayGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/ChatDisplayGui.h` (163 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: ChatDisplayGui.h
# Author		: Hong SungBock
# Copyright		: (占쏙옙)NTL
# Date			: 2008. 7. 1
# Abstract		:
#
# Desc			: ä�� �αװ� ȭ�鿡 �������� GUI

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)
from InputHandler import *  # noqa: F403 (it is fine)

# dbo
from ChatDefine import *  # noqa: F403 (it is fine)

CChatGui = object  # forward declaration (python: "what is a forward declaration")

class CChatDisplayGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class eResizeType(IntEnum):
        RESIZE_TYPE_TOP = auto()
        RESIZE_TYPE_RIGHT_TOP = auto()
        RESIZE_TYPE_RIGHT = auto()
        RESIZE_TYPE_RIGHT_BOTTOM = auto()
        RESIZE_TYPE_BOTTOM = auto()

        INVALID_RESIZE_TYPE = auto()

    @dataclass  # was a struct
    class sResizingInfo:
        self.eType: "eResizeType" = None
        self.iConfirmXPos: "RwInt32" = None  #/< 변경 완료된 X 좌표
        self.iConfirmYPos: "RwInt32" = None  #/< 변경 완료된 Y 좌표
        self.iConfirmWidth: "RwInt32" = None  #/< 변경 완료된 넓이
        self.iConfirmHeight: "RwInt32" = None  #/< 변경 완료된 높이

    @dataclass  # was a struct
    class sAlphaInfo:
        self.fElapsed: "RwReal" = None
        self.byAlpha: "RwUInt8" = None
        self.byAlphaWeight: "RwUInt8" = None

        self.binCleintRect: "RwBool" = None

    @dataclass  # was a struct
    class sTrackingInfo:
        self.bTracking: "RwBool" = None
        self.iCapturedX: "RwInt32" = None
        self.iCapturedY: "RwInt32" = None

    @dataclass  # was a struct
    class sPositionInfo:
        self.iOldScreenHeight: "RwInt32" = None  #/< 클占쏙옙占싱억옙트 Resize占쏙옙 占싹단울옙占쏙옙 占쏙옙占쏙옙占쏙옙 占신몌옙 占쏙옙占쏙옙 占쏙옙占쏙옙


    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self, pChatGui) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    def SetMovable(self, bMovable) -> None:  # To avoid being affected by the Movable property of DialogManager
        pass

    def Show(self, bShow) -> "VOID": ...
    def AddText(self, byChatType, pwcText) -> "VOID": ...
    def AddText(self, byChatType, pwcText, uiColor) -> "VOID": ...

    def SetIndex(self, byIndex) -> "VOID":
        m_byDisplayGuiIndex = byIndex
    def GetIndex(self) -> "RwUInt8":
        return m_byDisplayGuiIndex

    def Refresh(self) -> "VOID": ...
    def SetAlphaWeight(self, byAlpha) -> "VOID": ...
    def EnableLogType(self, eType, bEnable) -> "VOID": ...

    def Lock(self, bLock) -> "VOID": ...

    def PageUp(self) -> "VOID": ...
    def PageDown(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def Component_Locate(self) -> "VOID": ...
    def SetAlpha(self, byAlpha) -> "VOID": ...

    def CheckResizePosition(self, iX, iY) -> "eResizeType": ...
    def CursorCheck(self) -> "VOID": ...
    def ResizeDisplay(self, iCurMouseX, iCurMouseY) -> "VOID": ...

    def Event_MouseEnter(self) -> "VOID": ...
    def Event_MouseLeave(self) -> "VOID": ...

    def OnPaint(self) -> "VOID": ...

    def OnClicked_LastButton(self, pComponent) -> "VOID": ...

    def MouseMoveHandler(self, uiMouseData) -> "RwInt32": ...
    def MouseUpHandler(self, uiMouseData) -> "RwInt32": ...
    def OnCaptureWheelMove(self, iFlag, sDelta, pos) -> "VOID": ...

    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnResize(self, iOldW, iOldH) -> "VOID": ...
    def OnMouseEnter(self, pComponent) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotLastButton: "gui.CSlot" = None
    self.m_slotCaptureWheelMove: "gui.CSlot" = None
    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotResize: "gui.CSlot" = None
    self.m_slotMoveEnter: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotOutPutMouseDown: "gui.CSlot" = None
    self.m_slotOutPutMouseUp: "gui.CSlot" = None
    self.m_slotOutPutMoveEnter: "gui.CSlot" = None
    self.m_slotOutPutMouseMove: "gui.CSlot" = None
    self.m_slotOutPutMouseLeave: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    self.m_pChatGui: "CChatGui" = None

    self.m_pOutDisplay: "gui.COutputBox" = None
    self.m_pLastButton: "gui.CButton" = None

    self.m_bLock: "RwBool" = None
    self.m_hMouseMove: "INPUT_HANDLE" = None
    self.m_hMouseUp: "INPUT_HANDLE" = None

    self.m_ResizingInfo: "sResizingInfo" = None
    self.m_AlphaInfo: "sAlphaInfo" = None
    self.m_Tracking: "sTrackingInfo" = None
    self.m_tPositionInfo: "sPositionInfo" = None

    self.m_EnableLogType = [None] * NUM_ALL_CHAT_TYPE  # was RwBool[NUM_ALL_CHAT_TYPE]
    self.m_byDisplayGuiIndex: "RwUInt8" = None  #/< 占쏙옙 占쏙옙째 占쏙옙占시뤄옙占쏙옙 창占쏙옙占쏙옙
