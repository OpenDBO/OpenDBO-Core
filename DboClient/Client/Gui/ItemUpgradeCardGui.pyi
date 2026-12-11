# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ItemUpgradeCardGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/ItemUpgradeCardGui.h` (111 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: ItemUpgradeCardGui.h
# Desc: Card selection window shown while upgrading an item (retail ItemUpgradeSubExGui).
#		 Three cards are dealt when the upgrade can fail, a single one when it
#		 is guaranteed. The result is decided by the server, the cards are cosmetic.
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __ITEM_UPGRADE_CARD_GUI_H__  (preprocessor? i barely know her)
__ITEM_UPGRADE_CARD_GUI_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)

CItemUpgradeGui = object  # forward declaration (python: "what is a forward declaration")
CBackboardGui = object  # forward declaration (python: "what is a forward declaration")

class CItemUpgradeCardGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Enum
    # card button index == the result its disabled surface shows (see ItemUpgradeSubEx.frm)
    class eCARD(IntEnum):
        CARD_SUCCESS = auto()
        CARD_FAIL = auto()
        CARD_BROKEN = auto()
        NUM_CARD = auto()
    class eSTATE(IntEnum):
        STATE_NONE = auto()
        STATE_DROP = auto()
        STATE_SELECT = auto()
        STATE_PACKETWAIT = auto()
        STATE_RESULT = auto()
        STATE_REVEALED = auto()
        STATE_FINISH = auto()

    #! Constructor & Destructor
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, pOwner) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    def Open(self, bThreeCards) -> "VOID": ...
    def Close(self, arg1) -> "VOID": ...
    def IsOpen(self, arg1) -> "RwBool":
        return m_eState != STATE_NONE

    def SetResult(self, wResultMessageCode, byPrevGrade, byGrade, pwszItemName, bGuardStoneUsed) -> "VOID": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def PositionAlign(self, nScreenWidth, nScreenHeight) -> "VOID": ...
    def ResetCards(self, arg1) -> "VOID": ...

    def PlayFlash(self, pFlash, pFileName, nIndex, nX, nY) -> "VOID": ...
    def StopFlash(self, pFlash) -> "VOID": ...

    def OnDropEnd(self, nCardIdx) -> "VOID": ...
    def OnResultEnd(self, nResultCard) -> "VOID": ...
    def SelectCard(self, nSlot) -> "VOID": ...
    def ShowResultMessage(self, arg1) -> "VOID": ...

    def GetCardOnSlot(self, nSlot) -> "RwInt32": ...

    #! Callback
    def OnClickCard1(self, pComponent) -> "VOID": ...
    def OnClickCard2(self, pComponent) -> "VOID": ...
    def OnClickCard3(self, pComponent) -> "VOID": ...
    def OnClickCancel(self, pComponent) -> "VOID": ...
    def OnClickReSelect(self, pComponent) -> "VOID": ...

    def OnDropEnd1(self, pComponent) -> "VOID": ...
    def OnDropEnd2(self, pComponent) -> "VOID": ...
    def OnDropEnd3(self, pComponent) -> "VOID": ...
    def OnSuccessEnd(self, pComponent) -> "VOID": ...
    def OnFailEnd(self, pComponent) -> "VOID": ...
    def OnBrokenEnd(self, pComponent) -> "VOID": ...

    self.m_slotClickCard = [None] * NUM_CARD  # was gui.CSlot[NUM_CARD]
    self.m_slotClickCancel: "gui.CSlot" = None
    self.m_slotClickReSelect: "gui.CSlot" = None
    self.m_slotDropEnd = [None] * NUM_CARD  # was gui.CSlot[NUM_CARD]
    self.m_slotResultEnd = [None] * NUM_CARD  # was gui.CSlot[NUM_CARD]

    #! Variable
    self.m_pOwner: "CItemUpgradeGui" = None
    self.m_pBackboard: "CBackboardGui" = None  # darkens the screen behind the cards

    self.m_pbtnCard = [None] * NUM_CARD  # was gui.CButton[NUM_CARD]
    self.m_pbtnCancel: "gui.CButton" = None
    self.m_pbtnReSelect: "gui.CButton" = None
    self.m_ppnlResult = [None] * NUM_CARD  # was gui.CPanel[NUM_CARD]
    self.m_ppnlSelectEffect: "gui.CPanel" = None
    self.m_pflsDrop = [None] * NUM_CARD  # was gui.CFlash[NUM_CARD]
    self.m_pflsResult = [None] * NUM_CARD  # was gui.CFlash[NUM_CARD]

    self.m_pflsSkipped: "gui.CFlash" = None  # flash that failed to load, ended on the next update
    self.m_nSkippedIdx: "RwInt32" = None

    self.m_eState: "eSTATE" = None
    self.m_bThreeCards: "RwBool" = None
    self.m_nSelectedSlot: "RwInt32" = None
    self.m_anCardSlot = [None] * NUM_CARD  # was RwInt32[NUM_CARD]  # slot each card button sits on

    self.m_nResultCard: "RwInt32" = None
    self.m_wResultMessageCode: "WORD" = None
    self.m_byPrevGrade: "BYTE" = None
    self.m_byGrade: "BYTE" = None
    self.m_wstrItemName: "str" = None
    self.m_bGuardStoneUsed: "RwBool" = None

    self.m_fFinishTime: "RwReal" = None

# #endif//__ITEM_UPGRADE_CARD_GUI_H__
