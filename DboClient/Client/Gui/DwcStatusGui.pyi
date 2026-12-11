# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DwcStatusGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DwcStatusGui.h` (85 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DwcStatusGui.h
# Abstract		: Dragon World Challenge objectives side dialog
#
# Desc			: port of the tw CDwcStatusGui (DWC_MissionInfo.frm)
# lists the event status the server script registers and owns the
# countdown of the script (GU_SERVERSCRIPT_COUNTDOWN_NFY)

# #ifndef __DWC_STATUS_GUI_H__  (preprocessor? i barely know her)
__DWC_STATUS_GUI_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

CCounterGui = object  # forward declaration (python: "what is a forward declaration")

class CDwcStatusGui(CNtlPLGui, RWS.CEventHandler):
    # tw: an objective is a text and, for the count objectives, a "%d/%d" on the right
    @dataclass  # was a struct
    class sOBJECTIVE:
        self.pstbText: "gui.CStaticBox" = None
        self.pstbCount: "gui.CStaticBox" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    def CreateInstance(self, arg1) -> "VOID": ...
    def DestroyInstance(self, arg1) -> "VOID": ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def RefreshObjectives(self, arg1) -> "VOID": ...
    def ClearObjectives(self, arg1) -> "VOID": ...

    def StartCountdown(self, fSecond) -> "VOID": ...
    def StopCountdown(self, arg1) -> "VOID": ...
    def LocateCountdown(self, arg1) -> "VOID": ...

    def OnClickedBtnMinimize(self, pComponent) -> "VOID": ...
    def OnClickedBtnPrologInfo(self, pComponent) -> "VOID": ...
    def OnClickedBtnScenarioInfo(self, pComponent) -> "VOID": ...
    def OnScrollChanged(self, iValue) -> "VOID": ...
    def OnMouseWheel(self, nFlag, sDelta, pos) -> "VOID": ...

    self.m_pInstance: "CDwcStatusGui" = None

    self.m_slotClickedBtnMinimize: "gui.CSlot" = None
    self.m_slotClickedBtnPrologInfo: "gui.CSlot" = None
    self.m_slotClickedBtnScenarioInfo: "gui.CSlot" = None
    self.m_slotScrollChanged: "gui.CSlot" = None
    self.m_slotScrollMoved: "gui.CSlot" = None
    self.m_slotMouseWheel: "gui.CSlot" = None

    self.m_pstbDialogName: "gui.CStaticBox" = None
    self.m_pstbManual: "gui.CStaticBox" = None
    self.m_pstbStep: "gui.CStaticBox" = None
    self.m_pbtnMinimize: "gui.CButton" = None
    self.m_pbtnPrologInfo: "gui.CButton" = None
    self.m_pbtnScenarioInfo: "gui.CButton" = None
    self.m_ppnlClippingFrame: "gui.CPanel" = None
    self.m_ppnlInfoTextView: "gui.CPanel" = None
    self.m_pscbScroll: "gui.CScrollBar" = None

    self.m_vecObjective: "list" = None
    self.m_iViewTop: "RwInt32" = None  #/< y of pnlInfoTextView without the scroll

    self.m_pCounterGui: "CCounterGui" = None

# #endif//__DWC_STATUS_GUI_H__
