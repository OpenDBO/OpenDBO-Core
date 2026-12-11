# -*- coding: utf-8 -*-
"""
DboClient/Client/PlayerTitleGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/PlayerTitleGui.h` (116 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# client
from Windowby3 import *  # noqa: F403 (it is fine)
from ButtonList import *  # noqa: F403 (it is fine)

TITLE_LIST_MAX_VISIBLE = 13

class CPlayerTitleGui(CNtlPLGui, RWS.CEventHandler):
    @dataclass  # was a struct
    class sTITLES:
        def __init__(self):
            titleIdx = -1
            bRegistered = False
            nEffectCount = 0

        self.titleIdx: "RwUInt32" = None  #< Title table index
        self.bRegistered: "bool" = None  #< Is title available flag
        self.wstrEffect = [None] * 3  # was str[3]  # NTL_MAX_CHAR_TITLE_EFFECT effect text
        self.nEffectCount: "int" = None

    self.m_nButtonIndex: "int" = None
    self.m_uiActiveCharTitleIndex: "int" = None
    self.m_nSelectedButton: "int" = None
    self.m_uiSelectedTitleIndex: "int" = None

    list m_vecTitles  #< hold all titles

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

    def CloseButtonClicked(self, pComponent) -> "VOID": ...

    def OnPaint(self) -> "VOID": ...

    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnClickedBtnHelp(self, pComponent) -> "VOID": ...
    def OnToggled(self, pComponent, bToggled) -> "VOID": ...
    def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> "VOID": ...
    def OnTitleScrollChanged(self, nNewOffset) -> "VOID": ...

    def OnCreateItem(self) -> "gui.CButton": ...
    def OnDestroyItem(self, pButton) -> None: ...
    def OnClickedItem(self, iIndex) -> None: ...

    def OnApplyToggled(self, pComponent, bToggle) -> None: ...

    def CreateInfoStaticBox(self) -> None: ...
    def RefreshTitleList(self) -> None: ...
    def UpdateTitleInfo(self, uiTitleIdx=0) -> None: ...

    # private:  (we are all consenting adults here)

    def LoadCharTitleInfo(self) -> None: ...
    def SelectCharTitle(self, uiIndex) -> None: ...
    def UpdateCharTitle(self, uiIndex, bDelete) -> None: ...

    # protected:  (we are all consenting adults here)

    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotCaptureWheelMove: "gui.CSlot" = None

    self.m_pDialogName: "gui.CStaticBox" = None

    CButtonList<CPlayerTitleGui, sTITLES*> m_InfoList
    self.m_pPnlBackSpace = [None] * TITLE_LIST_MAX_VISIBLE  # was gui.CPanel[TITLE_LIST_MAX_VISIBLE]
    self.m_slotListWheelMove = [None] * TITLE_LIST_MAX_VISIBLE  # was gui.CSlot[TITLE_LIST_MAX_VISIBLE]
    self.m_slotToggled = [None] * TITLE_LIST_MAX_VISIBLE  # was gui.CSlot[TITLE_LIST_MAX_VISIBLE]

    self.m_srfEffectBar: "CSurfaceGui" = None
    self.m_EffectBackSurface: "CWindowby3" = None
    self.m_pEffectBox: "gui.COutputBox" = None
    self.m_pEffectStatic: "gui.CStaticBox" = None

    self.m_pBtnHelp: "gui.CButton" = None
    self.m_slotClickedBtnHelp: "gui.CSlot" = None

    self.m_pSbTitleScroll: "gui.CScrollBar" = None
    self.m_slotScroll: "gui.CSlot" = None
    self.m_slotScrollMove: "gui.CSlot" = None

    self.m_pSbEffectScroll: "gui.CScrollBar" = None

    self.m_pApplyButton: "gui.CButton" = None
    self.m_slotApplyButton: "gui.CSlot" = None
    self.m_psttApply: "gui.CStaticBox" = None

    self.m_pExitButton: "gui.CButton" = None
    self.m_slotCloseButton: "gui.CSlot" = None
