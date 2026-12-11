# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TMQBoard.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TMQBoard.h` (197 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: TMQBoard.h
# Author		: Cho Hae sung
# Copyright		: (주)NTL
# Date			: 2008. 4. 13
# Abstract		:
#
# Desc			: TMQ의 순위 게시판

# #ifndef __TMQBOARD_H__  (preprocessor? i barely know her)
__TMQBOARD_H__ = True

from RankBoardCommon import *  # noqa: F403 (it is fine)
from NtlTimeQuest import *  # noqa: F403 (it is fine)

dRANKBOARD_TMQ_PARTYITEM_UNDERLINE_NUMS = 5
dRANKBOARD_TMQ_PARTYITEM_NUMS = 6
dRANKBOARD_TMQ_PARTYMEMBERITEM_NUMS = 5

dRANKBOARD_TMQ_PARTYITEM_FONT_HEIGHT = 90
dRANKBOARD_TMQ_PARTYMEMBERITEM_FONT_HEIGHT = 90

dRANKBOARD_TMQ_PARTYTIEM_HEIGHT = 33

CTMQBoard = object  # forward declaration (python: "what is a forward declaration")

#
# \ingroup client
# \brief 파티 리스트 아이템
class CTMQPartyListItem:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pBoard, pParentGui, byIndex, nTop) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    # Set Subject
    def SetItem(self, nRank, pwcPartyName, uiClearTime) -> "VOID": ...
    def ClearItem(self) -> "VOID": ...

    def Enable(self, bEnable) -> "VOID": ...

    # Callback
    def OnMouseUp(self, key) -> "VOID": ...

    def GetClientRect(self) -> "CRectangle":
        return m_pDlgPartyListItem.GetClientRect()
    def GetScreenRect(self) -> "CRectangle":
        return m_pDlgPartyListItem.GetScreenRect()

    # protected:  (we are all consenting adults here)
    self.m_pTMQBoard: "CTMQBoard" = None

    self.m_byIndex: "RwUInt8" = None
    self.m_bEnable: "RwBool" = None

    self.m_pDlgPartyListItem: "gui.CDialog" = None
    self.m_pStbPartyName: "gui.CStaticBox" = None
    self.m_pStbClearTime: "gui.CStaticBox" = None
    self.m_pPanUnderLine: "gui.CPanel" = None

    self.m_slotMouseUp: "gui.CSlot" = None

#
# \ingroup client
# \brief TMQ Party Member 리스트의 아이템
class CTMQPartyMemberItem:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pParentGui, nTop) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    # Set Subject
    def SetItem(self, pwcMemberName, nLevel, byClass) -> "VOID": ...
    def ClearItem(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pDlgPartyMemberItem: "gui.CDialog" = None

    self.m_pStbPartyMemberName: "gui.CStaticBox" = None
    self.m_pStbLevel: "gui.CStaticBox" = None
    self.m_pPanClass: "gui.CPanel" = None

    self.m_byClass: "RwUInt8" = None

#
# \ingroup client
# \brief TMQ Board
class CTMQBoard(CBoard):
    # public:  (we are all consenting adults here)
    class eDataResult(IntEnum):
        eDATA_OK = 0
        eDATA_NONE = 1
        eDATA_NOMEMBER = 2

        eDATA_NUMS = auto()
        eDATA_INVALID = eDATA_NUMS

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # abstract
    def Create(self, eType, pParentGui) -> None: ...
    def Destroy(self) -> None: ...

    def Show(self, bShow=True) -> None: ...
    def Enable(self, bEnable=True) -> None: ...

    def MessageProc(self, msg) -> None: ...

    def CurrentPage(self) -> None: ...

    # User Interface
    def ClearInterface(self) -> "VOID": ...
    def ClearPartyList(self) -> "VOID": ...
    def ClearMemberList(self) -> "VOID": ...
    def SelectMemberList(self, byPartyIndex) -> "VOID": ...
    def SelectDifficult(self, byDifficult) -> "VOID": ...

    def SetDifficultButton(self, byDifficult) -> "VOID": ...
    def SetDataResult(self, byDataResult) -> "VOID": ...

    def ApplyData(self) -> "VOID": ...

    # Callback
    def OnClickedBtnPrev(self, pComponent) -> "VOID": ...
    def OnClickedBtnNext(self, pComponent) -> "VOID": ...
    def OnListToggled(self, bToggled, pComponent) -> "VOID": ...
    def OnClickedBtnEasy(self, pComponent) -> "VOID": ...
    def OnClickedBtnNormal(self, pComponent) -> "VOID": ...
    def OnClickedBtnHard(self, pComponent) -> "VOID": ...
    def OnItemSelect(self, nIndex) -> "VOID": ...

    # Gui
    # protected:  (we are all consenting adults here)
    self.m_pParentGui: "CRankBoardGui" = None

    self.m_pTMQBoardDlg: "gui.CDialog" = None
    self.m_pBtnPrev: "gui.CButton" = None
    self.m_pBtnNext: "gui.CButton" = None
    self.m_pBtnNormal: "gui.CButton" = None
    self.m_pBtnHard: "gui.CButton" = None
    self.m_pCbbTitle: "gui.CComboBox" = None
    self.m_pStbTMQRank: "gui.CStaticBox" = None
    self.m_pStbTMQPartyName: "gui.CStaticBox" = None
    self.m_pStbTMQClearTime: "gui.CStaticBox" = None
    self.m_pStbPartyMemberInfo: "gui.CStaticBox" = None
    self.m_pStbPartyMember: "gui.CStaticBox" = None
    self.m_pStbPartyLevel: "gui.CStaticBox" = None
    self.m_pStbPartyClass: "gui.CStaticBox" = None
    # gui::CComboBox*		m_pCbbTMQScenarioList;
    self.m_pPanTMQHighLight: "gui.CPanel" = None

    self.m_slotClickedBtnPrev: "gui.CSlot" = None
    self.m_slotClickedBtnNext: "gui.CSlot" = None
    self.m_slotListToggled: "gui.CSlot" = None
    self.m_slotClickedScenario: "gui.CSlot" = None
    self.m_slotClickedBtnEasy: "gui.CSlot" = None
    self.m_slotClickedBtnNormal: "gui.CSlot" = None
    self.m_slotClickedBtnHard: "gui.CSlot" = None
    self.m_slotOnItemSelect: "gui.CSlot" = None

    # Data
    # protected:  (we are all consenting adults here)
    VECTBLIDX = list
    self.m_vecTblIdx: "VECTBLIDX" = None

    self.m_nCurrentScenario: "RwUInt32" = None
    self.m_nCurrentDifficulty: "RwUInt8" = None

    self.m_itemPartyList = [None] * dRANKBOARD_TMQ_PARTYITEM_NUMS  # was CTMQPartyListItem[dRANKBOARD_TMQ_PARTYITEM_NUMS]
    self.m_itemPartyMember = [None] * dRANKBOARD_TMQ_PARTYMEMBERITEM_NUMS  # was CTMQPartyMemberItem[dRANKBOARD_TMQ_PARTYMEMBERITEM_NUMS]

    # 서버에서 받은 정보를 GUI에서 가지고 있기 위하여 패킷과 똑같은 구조체를 BOARD에서 가지고 있는다.
    self.m_byTeamCount: "RwUInt8" = None
    self.m_byMemberCount: "RwUInt8" = None
    self.m_sTeamRankData = [None] * dRANKBOARD_TMQ_PARTYITEM_NUMS  # was sTIMEQUEST_TEAM_RANK_DATA[dRANKBOARD_TMQ_PARTYITEM_NUMS]
    self.m_sMemberData = [None] * dRANKBOARD_TMQ_PARTYMEMBERITEM_NUMS  # was sTIMEQUEST_PARTY_MEMBER_DATA[dRANKBOARD_TMQ_PARTYMEMBERITEM_NUMS]

    self.m_byDataResult: "RwUInt8" = None

# #endif//__TMQBOARD_H__
