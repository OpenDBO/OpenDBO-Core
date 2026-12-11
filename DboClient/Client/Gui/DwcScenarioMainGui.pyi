# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DwcScenarioMainGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DwcScenarioMainGui.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DwcScenarioMainGui.h
# Abstract		: Dragon World Challenge objectives of the dwc the avatar plays
#
# Desc			: port of the tw CDwcScenarioInfoGui (DWC_ScenarioMain.frm, dialog 0x95)
# opened by the scenario button of the dwc status

# #ifndef __DWC_SCENARIOMAIN_GUI_H__  (preprocessor? i barely know her)
__DWC_SCENARIOMAIN_GUI_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

class CDwcScenarioMainGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def Refresh(self, arg1) -> "VOID": ...
    def SetHtml(self, pHtmlBox, wstrHtml) -> "VOID": ...

    def OnClickClose(self, pComponent) -> "VOID": ...

    self.m_slotClickClose: "gui.CSlot" = None

    self.m_pstbTitle: "gui.CStaticBox" = None
    self.m_pstbTargetTitle: "gui.CStaticBox" = None
    self.m_pstbEssentialTitle: "gui.CStaticBox" = None
    self.m_pstbChooseTitle: "gui.CStaticBox" = None
    self.m_phbxTargetText: "gui.CHtmlBox" = None
    self.m_phbxEssentialText: "gui.CHtmlBox" = None
    self.m_phbxChooseText: "gui.CHtmlBox" = None
    self.m_pbtnClose: "gui.CButton" = None

# #endif//__DWC_SCENARIOMAIN_GUI_H__
