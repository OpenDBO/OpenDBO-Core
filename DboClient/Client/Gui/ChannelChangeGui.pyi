# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ChannelChangeGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/ChannelChangeGui.h` (124 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: ChannelChangeGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 8. 28
# Abstract		:
#
# Desc			: 게임중 실시간으로 채널을 변경하기 위한 GUI

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# shared
from NtlCSArchitecture import *  # noqa: F403 (it is fine)

# gui
from gui_button import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# dbo
from Windowby3 import *  # noqa: F403 (it is fine)

sDBO_GAME_SERVER_CHANNEL_INFO = object  # forward declaration (python: "what is a forward declaration")

class CChannelChangeGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sChannelGui:
        self.pChannelNum: "gui.CStaticBox" = None
        self.pChannelState: "gui.CStaticBox" = None
        self.pUseGauge: "gui.CProgressBar" = None
        self.srfGaugeBack: "CSurfaceGui" = None
        self.srfEventIcon: "CSurfaceGui" = None  #/< dragonball scramble channel mark
        self.bScrambleChannel: "bool" = None

        self.byChannelID: "RwUInt8" = None

    CHANNEL_LIST = list
    CHANNEL_ITER = list.iterator


    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def GetSelectedChannelIndex(self) -> "RwUInt8": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def CreateChannels(self) -> "VOID": ...
    def DestroyChannels(self) -> "VOID": ...
    def RefreshChannel(self, pChannelInfo) -> "VOID": ...

    def SetServerName(self) -> "VOID": ...
    def SetChannelState(self, pChannelGui, pChannelInfo) -> "VOID": ...
    def UpdateList(self, iOffset) -> "VOID": ...

    def PtinSlot(self, iX, iY) -> "RwUInt8": ...
    def Slot_to_Index(self, bySlot) -> "RwUInt8": ...
    def FocusEffect(self, bySlot) -> "VOID": ...
    def CalcDownBarPosition(self, bySlot) -> "VOID": ...
    def CalcSelectBarPosition(self, bySlot) -> "VOID": ...

    def OnScrollChanged(self, iOffset) -> "VOID": ...
    def OnCaptureWheelMove(self, iFlag, sDelta, pos) -> "VOID": ...
    def OnClickOKButton(self, pComponent) -> "VOID": ...
    def OnClickCancleButton(self, pComponent) -> "VOID": ...

    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotServerScrollChanged: "gui.CSlot" = None
    self.m_slotServerScrollSliderMoved: "gui.CSlot" = None
    self.m_slotCaptureWheelMove: "gui.CSlot" = None
    self.m_slotCloseButton: "gui.CSlot" = None
    self.m_slotOKButton: "gui.CSlot" = None
    self.m_slotCancelButton: "gui.CSlot" = None
    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    self.m_pDialogName: "gui.CStaticBox" = None
    self.m_pChannelSelect: "gui.CStaticBox" = None  #/< '채널선택'
    self.m_pServerlName: "gui.CStaticBox" = None  #/< 서버 이름

    self.m_pExitButton: "gui.CButton" = None
    self.m_pOkButton: "gui.CButton" = None  #/< 확인 버튼
    self.m_pCancelButton: "gui.CButton" = None  #/< 취소 버튼

    self.m_srfFocusBar: "CSurfaceGui" = None
    self.m_srfSelectBar: "CSurfaceGui" = None
    self.m_srfDownBar: "CSurfaceGui" = None

    self.m_pScrollBar: "gui.CScrollBar" = None  #/< 채널 스크롤

    self.m_byFocusIndex: "RwUInt8" = None
    self.m_byDownIndex: "RwUInt8" = None
    self.m_bySelectIndex: "RwUInt8" = None
    self.m_byMouseDownSlot: "RwUInt8" = None

    self.m_listChannel: "CHANNEL_LIST" = None
