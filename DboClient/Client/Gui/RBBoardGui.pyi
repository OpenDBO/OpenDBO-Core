# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/RBBoardGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/RBBoardGui.h` (180 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: RBBoardGui.h
# Desc: Rank Battle 게시판 Gui
#
# 2007.07.20 Peessi@hitel.net
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __RB_BOARD_GUI_H__  (preprocessor? i barely know her)
__RB_BOARD_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)

CRBBoardGui = object  # forward declaration (python: "what is a forward declaration")
sRANKBATTLE_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sRANKBATTLE_ARENA_INFO = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class sRBBoardData:
    self._uiFieldID: "UINT32" = None  # 데이터의 TableIndex;
    self._wstrFieldName: "str" = None
    self._uiAppliedCount: "UINT32" = None
    self._infoIndex: "UINT32" = None  # tooltip

VEC_RBBOARDDATA = list
VEC_RBBOARDDATA_ITER = list.iterator

class CRBBoardItem:
    # public:  (we are all consenting adults here)
    #! Constructor and Destructor
    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, pBoardGui, pParent, pSurfaceManager, nItemID) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Show(self, bShow=True) -> "VOID":
        m_pThis.Show( bShow )
    def Enable(self, bEnable=True) -> "VOID":
        m_pThis.Enable( bEnable )
    def Clear(self, arg1) -> "VOID": ...

    def SetItemData(self, uiFieldID, pName, uiAppliedCount, pInfo) -> "VOID": ...

    #! Attributes
    def GetFieldID(self, arg1) -> "RwUInt32":
        return m_uiFieldID
    def GetItemGui(self, arg1) -> "gui.CButton":
        return m_pThis

    # protected:  (we are all consenting adults here)
    #! Callback
    def OnClickItem(self, pComponent) -> "VOID": ...

    self.m_slotClickItem: "gui.CSlot" = None

    #! Variables
    self.m_uiFieldID: "RwUInt32" = None
    self.m_nItemID: "RwInt32" = None  # 위에서 부터 0 ~ 4, GUI No.

    self.m_pTitle: "gui.CStaticBox" = None
    self.m_pGaugeBack: "gui.CPanel" = None
    self.m_pGauge: "gui.CProgressBar" = None

    self.m_pThis: "gui.CButton" = None
    self.m_pBoardGui: "CRBBoardGui" = None

class CRBBoardGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Define
    class AnonymousEnum9978(IntEnum):
        MAX_BOARD_ITEM = 5

    #! Constructor and Destructor
    def __init__(self, arg1): ...
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Init(self, arg1) -> "VOID": ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    #! Attibutes

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def SetBasicUISetting(self, arg1) -> "VOID": ...
    def SetBoardData(self, byBattleType, byArenaCount, pArenaInfo) -> "VOID": ...
    def SetBoardItem(self, nOffset) -> "VOID": ...
    def SetInfoText(self, arg1) -> "VOID": ...

    def StateApplySetting(self, arg1) -> "VOID": ...
    def StateBattleTypeSetting(self, byBattleType) -> "VOID": ...
    def GetFocusItemID(self, arg1) -> "RwInt32": ...
    def GetAppliedID(self, byBattleType) -> "RwUInt32": ...

    def EnableButtons(self, bEnable) -> "VOID": ...
    def ResetItem(self, arg1) -> "VOID": ...

    #! CallBack
    # public:  (we are all consenting adults here)
    def OnClickBoardItem(self, nItemIndex, uiFieldID) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def OnClickIndividual(self, pComponent) -> "VOID": ...
    def OnClickParty(self, pComponent) -> "VOID": ...
    def OnClickRelay(self, pComponent) -> "VOID": ...

    def OnClickChallenge(self, pComponent) -> "VOID": ...
    def OnClickCancel(self, pComponent) -> "VOID": ...
    def OnClickClose(self, pComponent) -> "VOID": ...
    def OnClickHelp(self, pComponent) -> "VOID": ...

    def OnScrollChanged(self, nNewOffset) -> "VOID": ...

    def OnCaptureMouseDown(self, key) -> "VOID": ...
    def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> "VOID": ...

    self.m_slotClickIndividual: "gui.CSlot" = None
    self.m_slotClickParty: "gui.CSlot" = None
    self.m_slotClickRelay: "gui.CSlot" = None

    self.m_slotClickChallenge: "gui.CSlot" = None
    self.m_slotClickCancel: "gui.CSlot" = None
    self.m_slotClickClose: "gui.CSlot" = None
    self.m_slotClickHelp: "gui.CSlot" = None
    self.m_slotScrollChanged: "gui.CSlot" = None
    self.m_slotScrollSliderMoved: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None
    self.m_slotCaptureWheelMove: "gui.CSlot" = None

    #! Variables
    self.m_pstbTitle: "gui.CStaticBox" = None

    self.m_pstbBattleApplyTitle: "gui.CStaticBox" = None
    self.m_pstbBattleFieldTitle: "gui.CStaticBox" = None
    self.m_pstbChallengerCount: "gui.CStaticBox" = None
    self.m_pstbInfo: "gui.CStaticBox" = None

    self.m_pstbRankBattleCount: "gui.CStaticBox" = None
    self.m_ppnlRankBattleType: "gui.CPanel" = None

    self.m_pbtnIndividual: "gui.CButton" = None
    self.m_pbtnParty: "gui.CButton" = None

    self.m_pbtnRelay: "gui.CButton" = None
    self.m_pbtnRequestPartyMatching: "gui.CButton" = None
    self.m_pbtnDirectEnter: "gui.CButton" = None
    self.m_pbtnHelp: "gui.CButton" = None

    self.m_pbtnCancel: "gui.CButton" = None
    self.m_pbtnClose: "gui.CButton" = None

    self.m_ppnlFocusBar: "gui.CPanel" = None
    self.m_pscbScroll: "gui.CScrollBar" = None

    self.m_BoardItem = [None] * MAX_BOARD_ITEM  # was CRBBoardItem[MAX_BOARD_ITEM]
    self.m_vecBoardData: "VEC_RBBOARDDATA" = None

    self.m_hSerial: "RwUInt32" = None  # RankBattle Board Object Handle;

    self.m_byBattleType: "RwUInt8" = None
    self.m_nOffset: "RwInt32" = None
    self.m_uiSelectedItemFieldID: "RwUInt32" = None  # FieldID

    self.m_fCurrentTime: "RwReal" = None  # 리스트 업데이트 체크를 위한 시간.
    self.m_fMatchRemainTime: "RwReal" = None  # 게임이 시작

# #endif//__RB_BOARD_GUI_H__
