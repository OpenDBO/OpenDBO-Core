# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/RankBattleBoard.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/RankBattleBoard.h` (214 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: RankBattleBoard.h
# Author		: Cho Hae sung
# Copyright		: (주)NTL
# Date			: 2007. 12. 14
# Abstract		:
#
# Desc			: 랭크배틀의 순위 게시판

# #ifndef __RANKBATTLE_H__  (preprocessor? i barely know her)
__RANKBATTLE_H__ = True

from RankBoardCommon import *  # noqa: F403 (it is fine)

# RankBattle Define

dRANKBOARD_RANKBATTLE_ROWITEM_Y = 67
dRANKBOARD_RANKBATTLE_ROWITEM_NUMS = 10
dRANKBOARD_RANKBATTLE_ROWITEM_MARGIN_Y = 0
dRANKBOARD_RANKBATTLE_ROWITEM_FONT_HEIGHT = 90

dRANKBOARD_RANKBATTLE_FIRST_PAGE = 0
dRANKBOARD_RANKBATTLE_FIRST_COMPARE = 1

dRANKBOARD_RANKBATTLE_UNDERLINE_NUMS = 9
dRANKBOARD_RANKBATTLE_UNDERLINE_WIDTH = 612

@dataclass  # was a struct
class sRANKBATTLE_ITEM:
    self.nRank: "RwInt32" = None  #/< 순위
    self.awcName = [None] * NTL_MAX_SIZE_CHAR_NAME+1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME+1]  #/< 캐릭터 이름
    self.nLevel: "RwInt32" = None  #/< 레벨
    self.byClass: "RwUInt8" = None  #/< 클래스
    self.awcGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME+1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME+1]  #/< 길드 이름
    self.nPoint: "RwInt32" = None  #/< 점수
    self.wStraightWin: "RwUInt16" = None  #/< 연승
    self.nCompare: "RwUInt32" = None  #/< 비교날짜

#
# \ingroup client
# \brief 랭크배틀의 항목들
class CRankBattleRowItem:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pParentGui, nTop) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def Show(self, bShow=True) -> "VOID": ...

    # Set Subject
    def SetItem(self, nRank, pwcName, nLevel, byClass, pwcGuildName, nPoint, nStraightWin, nCompare, bHightLight=False) -> "VOID": ...
    def SetCompareInfo(self, nCompare) -> "VOID": ...
    def ClearItem(self) -> "VOID": ...

    # Set ToolTip
    def OnMouseEnterFromClass(self, pComponent) -> "VOID": ...
    def OnMouseLeaveFromClass(self, pComponent) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pStbRank: "gui.CStaticBox" = None  #/< 순위
    self.m_pStbName: "gui.CStaticBox" = None  #/< 이름
    self.m_pStbLevel: "gui.CStaticBox" = None  #/< 레벨
    self.m_pPanClass: "gui.CPanel" = None  #/< 직업
    self.m_pStbGuildName: "gui.CStaticBox" = None  #/< 길드이름
    self.m_pStbPoint: "gui.CStaticBox" = None  #/< 점수
    self.m_pStbStraightWin: "gui.CStaticBox" = None  #/< 연승
    self.m_pStbCompare: "gui.CStaticBox" = None  #/< 비교
    self.m_pPanCompareMark: "gui.CPanel" = None  #/< 비교마크
    self.m_pDlgItem: "gui.CDialog" = None

    self.m_slotMouseEnterFromClass: "gui.CSlot" = None
    self.m_slotMouseLeaveFromClass: "gui.CSlot" = None

    self.m_nRank: "RwInt32" = None  #/< 순위

    self.m_byClass: "RwUInt8" = None  #/< 직업



#
# \ingroup client
# \brief 랭크배틀 순위 게시판
class CRankBattleBoard(CBoard):
    # public:  (we are all consenting adults here)
    # 서버에서 받은 데이타의 유효값
    class eDataResult(IntEnum):
        eDATA_OK = 0
        eDATA_ONLYCOMPARE = auto()
        eDATA_NONE = auto()
        eDATA_NOTPAGE = auto()
        eDATA_NOTFIND = auto()

        eDATA_NUMS = auto()
        eDATA_INVALID = 0xFF

    # 검색 모드
    class eSearchMode(IntEnum):
        eSEARCH_RANK = 0  # 랭크로 검색
        eSEARCH_NAME = auto()

        eSEARCH_NUMS = auto()
        eSEARCH_INVALID = 0xFF

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # abstract
    def Create(self, eType, pParent) -> None: ...
    def Destroy(self) -> None: ...

    def Show(self, bShow=True) -> None: ...
    def Enable(self, bEnable=True) -> None: ...

    def MessageProc(self, msg) -> None: ...

    def CurrentPage(self) -> None: ...

    # Interface
    def ApplyData(self) -> "VOID": ...
    def RowItemClear(self) -> "VOID": ...
    def SetDataResult(self, byDataResult) -> "VOID": ...

    # Callback
    def OnClickedBtnPrev(self, pComponent) -> "VOID": ...
    def OnClickedBtnNext(self, pComponent) -> "VOID": ...

    def OnInputReturnSearch(self) -> None: ...
    def OnClickedBtnSearch(self, pComponent) -> None: ...

    # 서치 관련 콤보박스
    def OnSearchItemSelect(self, nIndex) -> "VOID": ...
    def OnSearchListToggled(self, bToggled, pComponent) -> "VOID": ...

    # Compare 관련 콤보박스
    def OnItemSelect(self, nIndex) -> "VOID": ...
    def OnListToggled(self, bToggled, pComponent) -> "VOID": ...
    def OnClickedCompare(self, pComponent) -> "VOID": ...

    def OnIpbSearchGotFocus(self) -> "VOID": ...
    def OnIpbSearchLostFocus(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pParentGui: "CRankBoardGui" = None

    self.m_RankBattleRowItem = [None] * dRANKBOARD_RANKBATTLE_ROWITEM_NUMS  # was CRankBattleRowItem[dRANKBOARD_RANKBATTLE_ROWITEM_NUMS]

    self.m_pRankBattleBoardDlg: "gui.CDialog" = None
    self.m_pPanUnderLine = [None] * dRANKBOARD_RANKBATTLE_UNDERLINE_NUMS  # was gui.CPanel[dRANKBOARD_RANKBATTLE_UNDERLINE_NUMS]

    self.m_pBtnPrev: "gui.CButton" = None
    self.m_pBtnNext: "gui.CButton" = None
    self.m_pCbbSearchTitle: "gui.CComboBox" = None

    self.m_slotSearchItemSelect: "gui.CSlot" = None
    self.m_slotSearchListToggled: "gui.CSlot" = None

    self.m_nSearchMode: "RwInt32" = None
    self.m_bSearchRank: "RwBool" = None  #/< 순위 모드임

    self.m_nSearchRankPage: "RwInt32" = None  #/< 순위 모드일때의 페이지
    self.m_nSearchRankIndex: "RwInt32" = None  #/< 순위 모드일때 하이라이트 해줄 위치

    self.m_pIpbSearch: "gui.CInputBox" = None
    self.m_pBtnSearch: "gui.CButton" = None

    self.m_slotClickedBtnPrev: "gui.CSlot" = None
    self.m_slotClickedBtnNext: "gui.CSlot" = None
    self.m_slotReturnIptSearch: "gui.CSlot" = None
    self.m_slotClickedBtnSearch: "gui.CSlot" = None

    self.m_slotIpbSearchGotFocus: "gui.CSlot" = None
    self.m_slotIpbSearchLostFocus: "gui.CSlot" = None

    self.m_pStbRank: "gui.CStaticBox" = None  #/< 순위
    self.m_pStbName: "gui.CStaticBox" = None  #/< 이름
    self.m_pStbLevel: "gui.CStaticBox" = None  #/< 레벨
    self.m_pStbClass: "gui.CStaticBox" = None  #/< 직업
    self.m_pStbGuildName: "gui.CStaticBox" = None  #/< 길드이름
    self.m_pStbPoint: "gui.CStaticBox" = None  #/< 점수
    self.m_pStbStraightWin: "gui.CStaticBox" = None  #/< 연승
    # gui::CComboBox*		m_pCbbCompare;				///< 비교날짜( 콤보박스 )
    self.m_pStbRankBattleCompare: "gui.CStaticBox" = None  #/< 변동 사항

    self.m_slotItemSelect: "gui.CSlot" = None  #/< 아이템 셀렉트
    self.m_slotListToggled: "gui.CSlot" = None  #/< 리스트박스 토글
    self.m_slotClickedCompare: "gui.CSlot" = None  #/< 리스트박스의 컴페어 버튼 클릭

    self.m_nCurrentPage: "RwInt32" = None
    self.m_nCurrentCompareDay: "RwInt32" = None

    self.m_byDataResult: "RwUInt8" = None

    self.m_nRankBattleItemCount: "RwInt32" = None
    self.m_sRankBattleItem = [None] * dRANKBOARD_RANKBATTLE_ROWITEM_NUMS  # was sRANKBATTLE_ITEM[dRANKBOARD_RANKBATTLE_ROWITEM_NUMS]
    self.m_awcSearchName = [None] * NTL_MAX_SIZE_CHAR_NAME+1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME+1]


# #endif//__RANKBATTLE_H__
