# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DojoUpgradeGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DojoUpgradeGui.h` (164 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DojoUpgradeGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2009. 4. 6
# Abstract		:
#
# Desc			: 도장 업그레이드 GUI

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

# client
from SurfaceGui import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)
from SlotGui import *  # noqa: F403 (it is fine)

sDOJO_INFO = object  # forward declaration (python: "what is a forward declaration")
sDBO_DOJO_NPC_INFO = object  # forward declaration (python: "what is a forward declaration")


class CDojoUpradeGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class eDOJO_VISUAL_LEVEL(IntEnum):
        DOJO_VISUAL_LEVEL_1 = auto()
        DOJO_VISUAL_LEVEL_2 = auto()
        DOJO_VISUAL_LEVEL_3 = auto()
        DOJO_VISUAL_LEVEL_4 = auto()

        NUM_DOJO_VISUAL_LEVEL = auto()

    class eINFO_WINDOW_TYPE(IntEnum):
        INFO_WINDOW_TYPE_SLOT = auto()
        INFO_WINDOW_TYPE_LEFT_DOJO_VISUAL = auto()
        INFO_WINDOW_TYPE_RIGHT_DOJO_VISUAL = auto()

        NUM_INFO_WINDOW_TYPE = auto()

        INVALID_INFO_WINDOW_TYPE = auto()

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
    def SetHoipoiRock(self, hItem, uiCount) -> "RwBool": ...
    def UnsetHoipoiRock(self) -> "VOID": ...

    def SetDojoName(self, pwcGuildName) -> "VOID": ...

    def GetNeedGuildPoint(self, pDOJO_INFO) -> "RwUInt32": ...
    def GetNeedZennyPoint(self, pDOJO_INFO) -> "RwUInt32": ...

    def SetNeedGuildPoint(self, pDOJO_INFO) -> "VOID": ...
    def SetNeedZennyPoint(self, pDOJO_INFO) -> "VOID": ...
    def SetConsumptionGuildPoint(self, pDOJO_INFO) -> "VOID": ...
    def SetConsumptionZennyPoint(self, pDOJO_INFO) -> "VOID": ...
    def SetNeedItem(self, pDOJO_INFO) -> "VOID": ...
    def SetDojoLevel(self, pDOJO_INFO) -> "VOID": ...

    def ConvertDojoLeveltoGuildFunction(self, byDojoLevel) -> "RwUInt8": ...

    def CheckInfoWindow(self) -> "VOID": ...
    def PtinSlot(self, iX, iY) -> "RwInt8": ...

    def OnClicked_HelpButton(self, pComponent) -> "VOID": ...
    def OnClicked_ExitButton(self, pComponent) -> "VOID": ...
    def OnClicked_UpgradeButton(self, pComponent) -> "VOID": ...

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
    self.m_slotUpgradeButton: "gui.CSlot" = None
    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    self.m_pBtnHelp: "gui.CButton" = None
    self.m_pBtnExit: "gui.CButton" = None
    self.m_pBtnUpgrade: "gui.CButton" = None

    self.m_pDialogName: "gui.CStaticBox" = None
    self.m_pDojoNameStatic: "gui.CStaticBox" = None  #/< '도장 이름'
    self.m_pDojoName: "gui.CStaticBox" = None
    self.m_pDojoCurLevel: "gui.CStaticBox" = None
    self.m_pDojoNextLevel: "gui.CStaticBox" = None
    self.m_pNeedGuildPointStatic: "gui.CStaticBox" = None  #/< '필요한 유파 포인트'
    self.m_pNeedGuildPoint: "gui.CStaticBox" = None
    self.m_pConsumptionGuildPointStatic: "gui.CStaticBox" = None  #/< '소모 유파 포인트'
    self.m_pConsumptionGuildPoint: "gui.CStaticBox" = None
    self.m_pNeedZennyStatic: "gui.CStaticBox" = None  #/< '필요한 제니'
    self.m_pNeedZenny: "gui.CStaticBox" = None
    self.m_pConsumptionZennyStatic: "gui.CStaticBox" = None  #/< '소모 제니'
    self.m_pConsumptionZenny: "gui.CStaticBox" = None
    self.m_pNeedItemStatic: "gui.CStaticBox" = None  #/< '필요한 아이템'
    self.m_pNeedItem: "gui.CStaticBox" = None

    self.m_srfDojo = [None] * NUM_DOJO_VISUAL_LEVEL  # was CSurfaceGui[NUM_DOJO_VISUAL_LEVEL]
    self.m_srfNextArrowBar: "CSurfaceGui" = None
    self.m_srfNeedGuildPoint: "CSurfaceGui" = None
    self.m_srfMyGuildPoint: "CSurfaceGui" = None
    self.m_srfNeedZenny: "CSurfaceGui" = None
    self.m_srfCumptionZenny: "CSurfaceGui" = None
    self.m_srfSlot: "CSurfaceGui" = None
    self.m_srfSlotFocus: "CSurfaceGui" = None

    self.m_DojoNameBackground: "CWindowby3" = None
    self.m_NeedGuildPointBackground: "CWindowby3" = None
    self.m_NeedZennyBackground: "CWindowby3" = None
    self.m_NeedItemBackground: "CWindowby3" = None

    self.m_StuffSlot: "CRegularSlotGui" = None

    self.m_hNPCSerial: "SERIAL_HANDLE" = None

    self.m_byLeftMouseDown: "RwInt8" = None
    self.m_byRightMouseDown: "RwInt8" = None

    self.m_bSlotFocus: "RwBool" = None
    self.m_bSlotDest: "RwBool" = None

    self.m_bExpectServerAnswer: "RwBool" = None

    self.m_uiDojoTableIndex: "RwUInt32" = None
    self.m_eInfoWindowType: "eINFO_WINDOW_TYPE" = None

    self.m_eDojoVisualLevel: "eDOJO_VISUAL_LEVEL" = None
