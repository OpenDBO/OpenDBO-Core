# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GUI_TEST.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/GUI_TEST.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from GuiLineTree import *  # noqa: F403 (it is fine)

CWindowList = object  # forward declaration (python: "what is a forward declaration")

class CGUI_test(CNtlPLGui, RWS.CEventHandler):
    # protected:  (we are all consenting adults here)

    self.m_pDigMain: "gui.CDialog" = None
    self.m_pDigStatic: "gui.CDialog" = None
    self.m_pDigEdit: "gui.CDialog" = None

    self.m_pStbTitle: "gui.CStaticBox" = None

    self.m_pStbStatic: "gui.CStaticBox" = None
    self.m_pStbEdit: "gui.CStaticBox" = None

    self.m_pBtnStatic: "gui.CButton" = None
    self.m_pBtnEdit: "gui.CButton" = None
    self.m_pBtnClose: "gui.CButton" = None

    self.m_pBtnDlgStatic: "gui.CButton" = None
    self.m_pBtnDlgEdit: "gui.CButton" = None

    self.m_pInput: "gui.CInputBox" = None

    self.m_pScroll: "gui.CScrollBar" = None
    self.m_pGuiTest: "CGUI_test" = None


    self.m_slotScroll: "gui.CSlot" = None
    self.m_slotScrollMove: "gui.CSlot" = None

    self.m_slotClickedBtnClose: "gui.CSlot" = None
    self.m_slotClickedBtnStatic: "gui.CSlot" = None
    self.m_slotClickedBtnEdit: "gui.CSlot" = None

    self.m_slotInput: "gui.CSlot" = None

    self.m_bButCheck: "bool" = None
    self.m_bdlgEdit: "bool" = None
    self.m_bdlgStatic: "bool" = None
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    # event
    def HandleEvents(self, msg) -> None: ...
    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    # btn
    def OnclickedBtnStatic(self, pComponent) -> None: ...
    def OnclickedBtnEdit(self, pComponent) -> None: ...
    def OnClickedBtnClose(self, pComponent) -> None: ...

    def OnClickedBtnDlgEdit(self, pComponent) -> None: ...
    def OnClickedBtnDlgStatic(self, pComponent) -> None: ...

    def OnScrollChanged(self, nNewOffset) -> "VOID": ...

    def OnEditInput(self) -> None: ...
