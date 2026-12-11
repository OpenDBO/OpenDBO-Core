# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/OptionFilter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/OptionFilter.h` (160 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: OptionFilter.h
# Author		: Santiago A.K.A Lothkru
# Date			: 2025. 5. 12
# Abstract		: Drop filter GUI for selecting item rarity
# #ifndef _OPTIONFILTER_H_  (preprocessor? i barely know her)
_OPTIONFILTER_H_ = True

# pragma once: Python only imports a module once, so this is now a feature

from GuiLineTree import *  # noqa: F403 (it is fine)

# Option Filter List Size
dOPTIONFILTER_LIST_X = 0
dOPTIONFILTER_LIST_Y = 0
dOPTIONFILTER_LIST_WIDTH = 288
dOPTIONFILTER_LIST_HEIGHT = 304

# OptionFilterList ScrollBar Size
dOPTIONFILTER_LIST_SCROLL_WIDTH = 12
dOPTIONFILTER_LIST_SCROLL_HEIGHT = 19
dOPTIONFILTER_LIST_SLIDER_WIDTH = 12
dOPTIONFILTER_LIST_SLIDER_HEIGHT = 39

# CGuiLineTree Item Size
dOPTIONFILTER_LINE_HEIGHT = 20
dOPTIONFILTER_LINE_MARGIN = 4
dOPTIONFILTER_CHILD_MARGIN_WIDTH = 20

# Filter categories
dOPTIONFILTER_CATEGORY_RARITY = -2
dOPTIONFILTER_CATEGORY_STONES = -3
dOPTIONFILTER_CATEGORY_MISC = -4

class eFILTEROPTIONID(IntEnum):
    # Rarity
    eFILTER_RARITY_NORMAL = 0
    eFILTER_RARITY_SUPERIOR = auto()
    eFILTER_RARITY_EXCELLENT = auto()
    eFILTER_RARITY_RARE = auto()
    eFILTER_RARITY_LEGENDARY = auto()

    # Stones
    eFILTER_STONE_BLUE = auto()
    eFILTER_STONE_RED = auto()
    eFILTER_STONE_GREEN = auto()
    eFILTER_STONE_PURPLE = auto()
    eFILTER_STONE_WHITE = auto()
    eFILTER_STONE_ADOWN = auto()
    eFILTER_STONE_WDOWN = auto()
    eFILTER_MYSTERYITEM = auto()
    eFILTER_CONSUMABLE = auto()

    eFILTEROPTIONID_NUMS = eFILTER_CONSUMABLE
    INVALID_FILTEROPTIONID = 0xFF

#
# \ingroup client
class COptionFilterCategoryNode(CGuiLineTreeNode):
    # public:  (we are all consenting adults here)
    def __init__(self, pMgr, strTitle, nID): ...
    def __del__(self): ...

    def ShowProc(self) -> None: ...  #/< CGuiLineTreeNode override
    def HideProc(self) -> None: ...  #/< CGuiLineTreeNode override

    def OnClickBtnExpand(self, pComponent) -> None: ...  #/< + button click handler
    def OnClickBtnReduce(self, pComponent) -> None: ...  #/< - button click handler

    # protected:  (we are all consenting adults here)
    self.m_pBtnExpand: "gui.CButton" = None  # + Button
    self.m_pBtnReduce: "gui.CButton" = None  # - Button

    self.m_slotClickedBtnExpand: "gui.CSlot" = None  # + Button's signal
    self.m_slotClickedBtnReduce: "gui.CSlot" = None  # - Button's signal

#
# \ingroup client
class CCheckFilterNode(CGuiLineTreeNode):
    # public:  (we are all consenting adults here)
    def __init__(self, pMgr, nID, strTitle, strToolTip): ...
    def __del__(self): ...

    def ShowProc(self) -> None: ...
    def HideProc(self) -> None: ...

    def SetDown(self, bDown) -> None:
        m_pBtnCheck.SetDown(B2b(bDown))
    def SetDown(self, bDown) -> None:
        m_pBtnCheck.SetDown(bDown)
    def GetDown(self) -> "bool":
        return m_pBtnCheck.IsDown()

    def OnToggledCheckFilter(self, pComponent, bDown) -> None: ...
    # protected:  (we are all consenting adults here)
    self.m_pBtnCheck: "gui.CButton" = None
    self.m_pStbTitle: "gui.CStaticBox" = None

    self.m_slotToggledBtnCheck: "gui.CSlot" = None
#
# \ingroup client
class COptionFilterList(CGuiLineTree):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, rect, pParent, nLineHeight, nLineMargin, nChildXMargin, nScrollBarWidth, pOptionFilter=None) -> "RwBool": ...

    def CreateTree(self) -> None: ...  #/< Build the tree structure

    #/< Handle mouse wheel scrolling
    def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_pOptionFilter: "COptionFilter" = None

    self.m_slotCaptureWheelMove: "gui.CSlot" = None

#
# \ingroup client
# COptionBase implementation for the Filter tab
class COptionFilter(COptionBase):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pOptionWindow) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Show(self) -> None: ...
    def Hide(self) -> None: ...

    def OnInit(self) -> None: ...
    def OnReset(self) -> None: ...
    def OnOk(self) -> None: ...
    def OnCancel(self) -> None: ...
    def OnHandleEvents(self, pMsg) -> None: ...

    # Serialization
    def LoadSerializer(self) -> "VOID": ...
    def SaveSerializer(self) -> "VOID": ...
    def DefaultOption(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pOptionFilterList: "COptionFilterList" = None  #/< Main list
    self.m_pDlgFilterList: "gui.CDialog" = None  #/< Parent dialog

# #endif
