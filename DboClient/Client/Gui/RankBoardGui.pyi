# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/RankBoardGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/RankBoardGui.h` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: RankBoardGui.h
# Author		: Haesung, Cho
# Copyright	: (주)NTL
# Date			: 2007. 12. 11
# Abstract		: DBO Rank Board Gui
#
# Desc         :
# 랭킹 보드
# 현재는 랭크배틀의 PVP 순위만 표시되지만, 후에 TMQ나 각종 순위에 관련된 게시판
# 추가 예정

# #ifndef __RANK_BOARD_H__  (preprocessor? i barely know her)
__RANK_BOARD_H__ = True

from RankBoardCommon import *  # noqa: F403 (it is fine)

#
# \ingroup client
# \brief RankBoard
class CRankBoardGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    # Create & Destroy
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    # HandleEvents & SwitchDialog
    def HandleEvents(self, msg) -> "VOID": ...
    def SwitchDialog(self, bOpen) -> "RwInt32": ...  #/< DialogManager에서의 Open/Close

    def IsEnableButton(self) -> "RwBool": ...
    def EnableAllButton(self) -> "VOID": ...
    def DisableAllButton(self) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    # Callback
    def OnClickedBtnClose(self, pComponent) -> "VOID": ...
    def OnListToggledCbbTitle(self, bToggled, pComponent) -> "VOID": ...
    def OnClickedBtnTitle(self, pComponent) -> "VOID": ...
    def OnSelectBoard(self, nIndex) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pBoard = [None] * eBOARD_NUMS  # was CBoard[eBOARD_NUMS]
    self.m_eCurrentBoard: "eBoardType" = None

    self.m_pstbTitle: "gui.CStaticBox" = None
    self.m_pBtnClose: "gui.CButton" = None
    self.m_pCbbTitle: "gui.CComboBox" = None
    self.m_pStbDataLoading: "gui.CStaticBox" = None

    self.m_slotClickedBtnClose: "gui.CSlot" = None
    self.m_slotClickedBtnTitle: "gui.CSlot" = None
    self.m_slotToggledTitle: "gui.CSlot" = None
    self.m_slotSelectBoard: "gui.CSlot" = None

    self.m_fElapsedTime: "RwReal" = None
    self.m_bEnableButton: "RwBool" = None

# #endif
