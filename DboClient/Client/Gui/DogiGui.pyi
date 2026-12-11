# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DogiGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DogiGui.h` (137 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DogiGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2009. 4. 6
# Abstract		:
#
# Desc			: 도복 GUI

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

# client
from SlotGui import *  # noqa: F403 (it is fine)


class CDogiGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    dMAX_COLOR_ROW = (4)
    dMAX_COLOR_COLUMN = (8)
    dMAX_PALETTE = (dMAX_COLOR_ROW*dMAX_COLOR_COLUMN)

    @dataclass  # was a struct
    class sUSE_COLOR_INFO:
        self.bUseAllColor: "RwBool" = None
        self.byEnableColorRow: "RwUInt8" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def Clear(self) -> "VOID": ...
    def UpdateBeforeCamera(self, fElapsed) -> "VOID": ...
    def SetDogi(self, hDogi) -> "RwBool": ...
    def UnsetDogi(self) -> "VOID": ...
    def SelectColor(self, byIndex) -> "VOID": ...

    def CheckInfoWindow(self) -> "VOID": ...
    def PtinSlot(self, iX, iY) -> "RwUInt8": ...

    def RegisterDogiItem(self, tblIdx, byGrade) -> "VOID": ...
    def UnregisterDogiIem(self) -> "VOID": ...

    def OnClicked_HelpButton(self, pComponent) -> "VOID": ...
    def OnClicked_ExitButton(self, pComponent) -> "VOID": ...
    def OnPressed_LeftArrowButton(self, pComponent) -> "VOID": ...
    def OnPressed_RightArrowButton(self, pComponent) -> "VOID": ...
    def OnReleased_LeftArrowButton(self, pComponent) -> "VOID": ...
    def OnReleased_RightArrowButton(self, pComponent) -> "VOID": ...
    def OnClicked_OKButton(self, pComponent) -> "VOID": ...

    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...
    def OnCaptureMouseDown(self, key) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotHelpButton: "gui.CSlot" = None
    self.m_slotExitButton: "gui.CSlot" = None
    self.m_slotLeftArrowButtonPress: "gui.CSlot" = None
    self.m_slotLeftArrowButtonRelease: "gui.CSlot" = None
    self.m_slotRightArrowButtonPress: "gui.CSlot" = None
    self.m_slotRightArrowButtonRelease: "gui.CSlot" = None
    self.m_slotOKButton: "gui.CSlot" = None
    self.m_slotCancelButton: "gui.CSlot" = None
    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    self.m_pBtnHelp: "gui.CButton" = None
    self.m_pBtnExit: "gui.CButton" = None
    self.m_pBtnLeftArrow: "gui.CButton" = None
    self.m_pBtnRightArrow: "gui.CButton" = None
    self.m_pBtnOK: "gui.CButton" = None
    self.m_pBtnCancel: "gui.CButton" = None

    self.m_pDialogName: "gui.CStaticBox" = None
    self.m_pPreviewDogiStatic: "gui.CStaticBox" = None  #/< '도복 미리보기'
    self.m_pSetupDogiStatic: "gui.CStaticBox" = None  #/< '도복 설정'

    self.m_srfPreviewDogiBar: "CSurfaceGui" = None
    self.m_srfSetupDogiBar: "CSurfaceGui" = None
    self.m_srfCharacterBackground: "CSurfaceGui" = None
    self.m_srfDogiBackground: "CSurfaceGui" = None
    self.m_srfColorDisable = [None] * dMAX_COLOR_ROW  # was CSurfaceGui[dMAX_COLOR_ROW]
    self.m_srfCharacter: "CSurfaceGui" = None  #/< 캐릭터가 랜더링되는 서페이스
    self.m_srfSlotFocus: "CSurfaceGui" = None

    self.m_texCharacter: "gui.CTexture" = None

    self.m_DogiSlot: "CRegularSlotGui" = None

    self.m_bSlotFocus: "RwBool" = None
    self.m_bSlotDest: "RwBool" = None
    self.m_bExpectServerAnswer: "RwBool" = None

    self.m_byLeftMouseDown: "RwUInt8" = None
    self.m_byRightMouseDown: "RwUInt8" = None
    self.m_hNPCSerial: "SERIAL_HANDLE" = None
    self.m_bySelectedColorIndex: "RwUInt8" = None
    self.m_byOriginalColorIndex: "RwUInt8" = None

    self.m_uiDojoTableIndex: "RwUInt32" = None

    self.m_tUseColorInfo: "sUSE_COLOR_INFO" = None

    self.m_tblDogiItem: "TBLIDX" = None
    self.m_byDogiGrade: "RwUInt8" = None
