# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuestListGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/QuestListGui.h` (191 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: QuestListGui.h
# Desc: QuestList
#
# 2006.10.11 Peessi@hitel.net
#
# To Be Desired:
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __QUEST_LIST_GUI_H__  (preprocessor? i barely know her)
__QUEST_LIST_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from GuiLineTree import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)

CQuestList = object  # forward declaration (python: "what is a forward declaration")
CQuestNode = object  # forward declaration (python: "what is a forward declaration")
CRegionNode = object  # forward declaration (python: "what is a forward declaration")
CQuestGui = object  # forward declaration (python: "what is a forward declaration")
CQuestInventoryGui = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class stQUESTLISTDATA:
    self.m_TSKey: "sTS_KEY" = None
    self.m_uiSortType: "RwUInt32" = None

class CQuestListGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Constructor & Destructor
    def __init__(self, arg1): ...
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, pQuestGui) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def GetQuestList(self, pList) -> "VOID": ...
    def CancelIndicator(self, sTSKey, bAuto) -> "VOID": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def ClearIndicator(self, arg1) -> "VOID": ...
    def RestoreIndicator(self, arg1) -> "VOID": ...

    #! Callback
    self.m_slotClickExitButton: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None
    self.m_slotCaptureWheelMove: "gui.CSlot" = None

    def OnClickExitButton(self, pComponent) -> "VOID": ...
    def OnClickedBtnHelp(self, pComponent) -> "VOID": ...
    def OnCaptureMouseDown(self, key) -> "VOID": ...
    def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> "VOID": ...

    #! Variables
    self.m_pQuestList: "CQuestList" = None
    self.m_pbtnClose: "gui.CButton" = None
    self.m_pstbTitle: "gui.CStaticBox" = None
    self.m_pstbInventoryTitle: "gui.CStaticBox" = None
    self.m_pstbNoQuest: "gui.CStaticBox" = None
    self.m_pstbQuestTotalCount: "gui.CStaticBox" = None

    self.m_pBtnHelp: "gui.CButton" = None
    self.m_slotClickedBtnHelp: "gui.CSlot" = None

    self.m_pQuestGui: "CQuestGui" = None
    self.m_pQuestInventory: "CQuestInventoryGui" = None

    self.m_questCounter: "int" = None

class CQuestList(CGuiLineTree):
    # public:  (we are all consenting adults here)
    def __init__(self, pQuestGui): ...
    def __del__(self, arg1): ...

    def Create(self, rect, pParent, nLineHeight, nLineMargin, nChildXMargin, nScrollBarWidth) -> "RwBool": ...
    def RegistQuest(self, pData) -> "VOID": ...
    def UnRegistQuest(self, tID) -> "VOID": ...
    def UpdateState(self, pData) -> "VOID": ...

    def ToggleIndicator(self, stTSKey, bToggle, bAuto=True) -> "VOID": ...

    MAP_REGIONID = dict

    # protected:  (we are all consenting adults here)
    #! Implementation
    def RegionNameToID(self, wstrRegion) -> "RwInt32": ...

    #! Variables
    self.m_pQuestGui: "CQuestGui" = None
    self.m_mapRegionID: "MAP_REGIONID" = None

class CRegionNode(CGuiLineTreeNode):
    # public:  (we are all consenting adults here)
    def __init__(self, pTree, nRegionID, wstrRegionName): ...
    def __del__(self, arg1): ...

    #! Override
    def ShowProc(self, arg1) -> "VOID": ...
    def HideProc(self, arg1) -> "VOID": ...
    def Expand(self, bExpand) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    #! Callback
    def OnClickExpand(self, pComponent) -> "VOID": ...
    def OnClickReduce(self, pComponent) -> "VOID": ...

    self.m_slotClickExpand: "gui.CSlot" = None
    self.m_slotClickReduce: "gui.CSlot" = None

    #! Variable
    self.m_pbtnExpand: "gui.CButton" = None
    self.m_pbtnReduce: "gui.CButton" = None
    self.m_pstbTitle: "gui.CStaticBox" = None

class CQuestNode(CGuiLineTreeNode, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pTree, stTSKey, wstrTitle, uiType, uiState, bShare, bIsNew): ...
    def __del__(self, arg1): ...

    #! Operation
    def SetState(self, uiState) -> "VOID": ...

    def HandleEvents(self, msg) -> "VOID": ...

    def SetDownIndicatorBtn(self, bDown) -> "VOID": ...
    def SetEnableIndicatorBtn(self, bEnable) -> "VOID": ...
    def SetReserveIndicator(self, bReserved) -> "VOID":
        m_bReserveIndicator = bReserved

    def IsIndicatorBtnDown(self, arg1) -> "RwBool": ...
    def IsReservedIndicator(self, arg1) -> "RwBool":
        return m_bReserveIndicator
    def GetQuestSortType(self, arg1) -> "RwUInt32":
        return m_uiSortType
    def GetQuestKey(self, arg1) -> "sTS_KEY":
        return m_TSKey

    #! Override
    def ShowProc(self, arg1) -> "VOID": ...
    def HideProc(self, arg1) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    #! Implements
    def CanShowShareButton(self, arg1) -> "RwBool": ...

    #! Callback
    def OnToggleIndicator(self, pComponent, bToggle) -> "VOID": ...
    def OnClickShare(self, pComponent) -> "VOID": ...
    def OnTitleClick(self, pComponent) -> "VOID": ...
    def OnPressedCommand(self, pComponent) -> "VOID": ...
    def OnReleasedCommand(self, pComponent) -> "VOID": ...

    self.m_slotToggleIndicator: "gui.CSlot" = None
    self.m_slotShareClick: "gui.CSlot" = None
    self.m_slotTitleClick: "gui.CSlot" = None
    self.m_slotTitlePressed: "gui.CSlot" = None
    self.m_slotTitleReleased: "gui.CSlot" = None

    #! Variable
    self.m_pbtnIndicator: "gui.CButton" = None  # Indicator 버튼. Toggle식
    self.m_pbtnShare: "gui.CButton" = None  # 공유 버튼.
    self.m_pbtnTitle: "gui.CButton" = None  # Title 버튼.
    self.m_ppnlState: "gui.CPanel" = None  # Quest 상태

    self.m_TSKey: "sTS_KEY" = None
    self.m_uiState: "RwUInt32" = None
    self.m_uiSortType: "RwUInt32" = None
    self.m_wstrTitle: "str" = None  # 원본 보관.

    self.m_dwClickTime: "RwUInt32" = None
    self.m_bShare: "bool" = None
    self.m_bIsNew: "RwBool" = None
    self.m_bReserveIndicator: "RwBool" = None  # TMQ에서 돌아왔을때 다시 뜰때 Indicator표시 여부

# #endif
