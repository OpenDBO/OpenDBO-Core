# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/HelpWindowGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/HelpWindowGui.h` (140 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from GuiLineTree import *  # noqa: F403 (it is fine)

##define	dHELPWINDOW_DEBUG
dHELPWINDOW_HTML_DIRECTORY = "script\\help\\"

sHELP_TBLDAT = object  # forward declaration (python: "what is a forward declaration")

CHelpWindowGui = object  # forward declaration (python: "what is a forward declaration")
CHelpWindowList = object  # forward declaration (python: "what is a forward declaration")
CHelpWindowCategoryNode = object  # forward declaration (python: "what is a forward declaration")
CHelpWindowContentNode = object  # forward declaration (python: "what is a forward declaration")

#////////////////////////////////////////////////////////////////////////
# CHelpWindowList
#////////////////////////////////////////////////////////////////////////
class CHelpWindowList(CGuiLineTree):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, rect, pParent, nLineHeight, nLineMargin, nChildXMargin, nScrollBarWidth) -> "RwBool": ...

    def AddNode(self, pHelpTableData, bAddCategory=True, bAddContent=True) -> None: ...

    def GetScrollBar(self) -> "gui.CScrollBar":
        return gui.CScrollBar(CGuiLineTree.GetScrollBar())

#////////////////////////////////////////////////////////////////////////
# CHelpWindowCategoryNode
#////////////////////////////////////////////////////////////////////////
class CHelpWindowCategoryNode(CGuiLineTreeNode):
    # gui::CStaticBox*	m_pStbTitle;
    self.m_pBtnExpand: "gui.CButton" = None
    self.m_pBtnReduce: "gui.CButton" = None

    self.m_slotClickedBtnExpand: "gui.CSlot" = None
    self.m_slotClickedBtnReduce: "gui.CSlot" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pMgr, pHelpTableData): ...
    def __del__(self): ...

    def ShowProc(self) -> None: ...
    def HideProc(self) -> None: ...

    def OnClickBtnExpand(self, pComponent) -> None: ...
    def OnClickBtnReduce(self, pComponent) -> None: ...

#////////////////////////////////////////////////////////////////////////
# CHelpWindowContentNode
#////////////////////////////////////////////////////////////////////////
class CHelpWindowContentNode(CGuiLineTreeNode):
    self.m_pBtnTitle: "gui.CButton" = None

    self.m_slotClickedBtnTitle: "gui.CSlot" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pMgr, pHelpTableData): ...
    def __del__(self): ...

    def ShowProc(self) -> None: ...
    def HideProc(self) -> None: ...

    def OnClickedBtnTitle(self, pComponent) -> None: ...

#////////////////////////////////////////////////////////////////////////
# CHelpWindowGui
#////////////////////////////////////////////////////////////////////////
class CHelpWindowGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class eHELPWINDOW_TYPE(IntEnum):
        eHELPWINDOW_TYPE_NONE = auto()
        eHELPWINDOW_TYPE_LIST = auto()
        eHELPWINDOW_TYPE_CONTECT = auto()

        eHELPWINDOW_TYPE_NUM = auto()

    # protected:  (we are all consenting adults here)
    self.m_pDlgList: "gui.CDialog" = None
    self.m_pDlgContent: "gui.CDialog" = None

    self.m_pBtnClose: "gui.CButton" = None
    self.m_pBtnGoList: "gui.CButton" = None

    self.m_pHtmlContent: "gui.CHtmlBox" = None

    self.m_pStbTitle: "gui.CStaticBox" = None
    self.m_pStbListTopTitle: "gui.CStaticBox" = None
    self.m_pStbContentTopTitleParent: "gui.CStaticBox" = None
    self.m_pStbContentTopTitleChild: "gui.CStaticBox" = None
    self.m_pStbHelpContents: "gui.CStaticBox" = None
    self.m_pStbGoList: "gui.CStaticBox" = None

    self.m_pBtnRequestPetition: "gui.CButton" = None

    self.m_slotRequestPetition: "gui.CSlot" = None
    self.m_slotClickedBtnClose: "gui.CSlot" = None
    self.m_slotClickedBtnGoList: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None
    self.m_slotCaptureWheelMove: "gui.CSlot" = None


    self.m_eHelpWindowType: "eHELPWINDOW_TYPE" = None
    self.m_pHelpWindowList: "CHelpWindowList" = None
    self.m_tableIndex: "TBLIDX" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def CreateHelpWindowList(self, pParent) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def HandleEvents(self, msg) -> None: ...

    def OnClickedBtnClose(self, pComponent) -> None: ...
    def OnClickedBtnRequestPetition(self, pComponent) -> None: ...
    def OnClickedBtnGoList(self, pComponent) -> None: ...
    def OnCaptureMouseDown(self, key) -> None: ...

    def OpenUserInterface(self, ehelpWindowType, tableIndex=INVALID_TBLIDX) -> None: ...
    def ClearUserInterface(self) -> None: ...
    def CloseUserInterface(self) -> None: ...

    def OpenHelpList(self, tableIndex) -> None: ...
    def OpenHelpContent(self, tableIndex) -> None: ...
    def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> None: ...
