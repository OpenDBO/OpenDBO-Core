# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/BudokaiTournamentGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/BudokaiTournamentGui.h` (296 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: BudokaiTournamentGui.h
# Desc: 천하제일무도회 대전표
#
# 2008.06.04 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __BUDOKAI_TOURNAMENT_GUI_H__  (preprocessor? i barely know her)
__BUDOKAI_TOURNAMENT_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlBudokai import *  # noqa: F403 (it is fine)
from NtlTimeQuest import *  # noqa: F403 (it is fine)

# 참가자
class CBudokaiTournamentEntry:
    # public:  (we are all consenting adults here)
    #! Constructor & Destructor
    def __init__(self, pParent, byPos, nMark1Left, nMark1Top, nWidth, nHeight, nOffset): ...
    def __del__(self, arg1): ...

    #! Operation
    # 1. 참가자 패킷 받았을때 전부 채워준다.
    def SetEntry(self, pName, wJoinID) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Callback
    # 1. Mouse Enter&Leave시 InfoWnd 띄우기
    self.m_slotMouseEnter: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    def OnMouseEnter(self, pComponent) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...

    #! Variable
    # 0. 본선 참가 번호
    self.m_byPos: "RwUInt8" = None
    self.m_wJoinID: "RwUInt16" = None
    # 1. 참가자 이름.
    self.m_wstrName: "str" = None
    # 2. 참가번호 CPanel.
    self.m_ppnlMark: "gui.CPanel" = None
    # 3. 포커스 Surface
    self.m_surFocus: "CSurfaceGui" = None

# 대전정보
class CBudokaiTournamentFightInfo:
    # public:  (we are all consenting adults here)
    #! Enumuration
    class ANIMATIONSTATE(IntEnum):
        NONE = auto()
        INIT_VERTICAL = auto()
        HORIZONTAL = auto()
        VERTICAL = auto()
        END = auto()
    class CHILDSTATE(IntEnum):
        ENDOFCHILDANIMATION = 2

    @dataclass  # was a struct
    class stENTRYINFO:
        def __init__(self, arg1):
            bEntry = False
            wJoinID = INVALID_WORD
            byScore = INVALID_BYTE

        self.bEntry: "RwBool" = None
        self.wJoinID: "RwUInt16" = None
        self.byScore: "RwUInt8" = None

    #! Constructor & Destructor
    def __init__(self, pAboveNode, pParent, byMatchNumber, byMatchLevel, byServerMatchNumber, byServerMatchLevel, bParty, nOriginLeft, nOriginTop, nWidth, nHeight, nVerticalOffset, nHorizontalOffset, nLineEndY): ...
    def __del__(self, arg1): ...

    #! Operation
    # 0. 업데이트
    def Update(self, fElapsedTime) -> "VOID": ...
    def UpdateInitVertical(self, fElapsedTime) -> "VOID": ...
    def UpdateHorizontal(self, fElapsedTime) -> "VOID": ...
    def UpdateVertical(self, fElapsedTime) -> "VOID": ...

    # 1. 대전 결과 받았을때 Line데이터 채우기, 한번 들어온 결과는 플래그를 켜준다.	애니메이션 플래그도 온~!!
    def SetFightResult(self, wWinnerJoinID, wJoinID1, wJoinID2, byScore1, byScore2) -> "VOID": ...

    # 2. 각 진출했을때, 밑에서 올라온 데이터로 채워준다.
    def SetEntryData(self, byIdx, wJoinID) -> "VOID": ...

    #! Attribute
    def GetServerMatchNumber(self, arg1) -> "RwUInt8":
        return m_byServerMatchNumber
    def GetServerMatchLevel(self, arg1) -> "RwUInt8":
        return m_byServerMatchLevel
    def GetWinnerID(self, arg1) -> "RwUInt16":
        return m_wWinnerTeamJoinID
    def GetLoserID(self, arg1) -> "RwUInt16":
        return m_wLoserTeamJoinID
    def GetLeftEntryID(self, arg1) -> "RwUInt16":
        return m_stEntry[0].wJoinID
    def GetRightEntryID(self, arg1) -> "RwUInt16":
        return m_stEntry[1].wJoinID
    def IsPartyData(self, arg1) -> "RwBool":
        return m_bParty

    # private:  (we are all consenting adults here)
    #! Implements
    def SetAnimationState(self, eAnimationState) -> "VOID": ...

    def GetHorizontalOrigin(self, arg1) -> "RwInt32": ...
    def GetHorizontalOffset(self, arg1) -> "RwInt32": ...
    def IsLeftNode(self, arg1) -> "RwBool": ...

    #! Callback
    # 1. 버튼 클릭시 대전정보 요청패킷 보내기.
    self.m_slotClickInfoBtn: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    def OnClickInfoBtn(self, pComponent) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...

    #! Variable
    # 1. CButton
    self.m_pbtnBattleInfo: "gui.CButton" = None
    # 2. Line Surface 3개, 말단인 경우 5개, 그 만큼의 Rect정보, 말단인 경우
    self.m_surLeftInitVerticalLine: "CSurfaceGui" = None
    self.m_surRightInitVerticalLine: "CSurfaceGui" = None
    self.m_surLeftHorizontalLine: "CSurfaceGui" = None
    self.m_surRightHorizontalLine: "CSurfaceGui" = None
    self.m_surCenterVerticalLine: "CSurfaceGui" = None

    self.m_rtLeftInitVerticalLine: "CRectangle" = None
    self.m_rtRightInitVerticalLine: "CRectangle" = None
    self.m_rtLeftHorizontalLine: "CRectangle" = None
    self.m_rtRightHorizontalLine: "CRectangle" = None
    self.m_rtCenterVerticalLine: "CRectangle" = None

    self.m_nOriginLeft: "RwInt32" = None
    self.m_nHorizontalOffset: "RwInt32" = None

    # 각 라인의 이동 시간( 거리(픽셀) / 속도(픽셀/시간) )
    self.m_fMoveTimeInitVertical: "RwReal" = None
    self.m_fMoveTimeHorizontal: "RwReal" = None
    self.m_fMoveTimeVertical: "RwReal" = None

    # 현재 시간
    self.m_fCurrentTime: "RwReal" = None

    # 3. 위치 정보( 몇강 몇번째 경기 )
    self.m_byMatchNumber: "RwUInt8" = None  # 왼쪽부터 0번
    self.m_byMatchLevel: "RwUInt8" = None  # 아래부터 0번
    self.m_byServerMatchNumber: "RwUInt8" = None  # 왼쪽부터 0번, 서버넘버
    self.m_byServerMatchLevel: "RwUInt8" = None  # 결승부터 0번, 서버넘버
    # 4. 애니메이션되야하는 플래그( 하위 노드 2개로 부터 종료 신호를 받아야함. 즉 2가 되어야 함
    self.m_nEndOfBelowAnimation: "RwInt32" = None
    # 5. 일정 시간이 지날때까지 패킷을 못보내도록 시간저장.
    self.m_uiWaitTime: "RwUInt32" = None
    # 6. 각 대전자의 참가 ID
    self.m_stEntry = [None] * 2  # was stENTRYINFO[2]
    # 7. 대전 결과
    self.m_wWinnerTeamJoinID: "RwUInt16" = None
    self.m_wLoserTeamJoinID: "RwUInt16" = None
    # 8. 애니메이션 상태
    self.m_eAnimationState: "ANIMATIONSTATE" = None  # 결과 받았을때 0이외의 값이 들어옴.
    # 9. 상위 노드
    self.m_pAboveFightInfo: "CBudokaiTournamentFightInfo" = None
    # 10. 부모 컴포넌트
    self.m_pdlgParent: "gui.CComponent" = None
    # 11. 파티 모드인가
    self.m_bParty: "RwBool" = None

class CBudokaiTournamentEntryGroup:
    # public:  (we are all consenting adults here)
    def __init__(self, nPosOffset, nEntryCount, nOriginX, nOriginY, nOffset, pDialog): ...
    def __del__(self, arg1): ...

    def Show(self, bShow) -> "VOID": ...
    def SetData(self, pData, wEntryTeam) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation

    #! Variables
    self.m_pDialog: "gui.CDialog" = None
    self.m_pEntry: "CBudokaiTournamentEntry" = None
    self.m_nEntryCount: "RwInt32" = None
    self.m_nPosOffset: "RwInt32" = None  # ID Offset

class CBudokaiTournamentFightInfoGroup:
    # public:  (we are all consenting adults here)
    def __init__(self, nPosOffset, nEntryCount, nOriginX, nOriginY, nVerticalOffset, nHorizontalOffset, nEndLineY, pDialog): ...
    def __del__(self, arg1): ...

    def CreateData(self, byIndex, pAboveFightInfo, byMatchLevel, byMatchNumber, byServerMatchLevel, byServerMatchNumber, bParty) -> "VOID": ...  # peessitemp : 귀찮다 -_-
    #RwBool	SetEntryData( RwUInt8 byServerMatchLevel, RwUInt8 byServerMatchNumber, RwUInt16 wJoinID1, RwUInt16 wJoinID2 );
    #RwBool	SetResultData( RwUInt8 byServerMatchLevel, RwUInt8 byServerMatchNumber, RwUInt16 wWinnerJoinID );

    def FindFightInfo(self, byServerMatchLevel, byServerMatchNumber) -> "CBudokaiTournamentFightInfo": ...

    def Update(self, fElapsed) -> "VOID": ...
    def Show(self, bShow) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Variables
    self.m_pDialog: "gui.CDialog" = None
    self.m_ppFightInfo: "CBudokaiTournamentFightInfo" = None
    self.m_nFightInfoCount: "RwInt32" = None
    self.m_nPosOffset: "RwInt32" = None

    self.m_posOrigin: "CPos" = None
    self.m_nVerticalOffset: "RwInt32" = None
    self.m_nHorizontalOffset: "RwInt32" = None
    self.m_nEndLineY: "RwInt32" = None

class CBudokaiTournamentGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Enumuration
    class ePage(IntEnum):
        TOURNAMENT_INDIVIDUAL_A = auto()
        TOURNAMENT_INDIVIDUAL_B = auto()
        TOURNAMENT_PARTY = auto()
        NUM_PAGE = auto()
        INVALID_PAGE = 0xFFFFFFFF

    #! Constructor & Destructor
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Init(self, arg1) -> "VOID": ...
    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...
    # private:  (we are all consenting adults here)
    #! Implements
    def CreateDataGroup(self, arg1) -> "VOID": ...
    def SetPage(self, ePageType) -> "VOID": ...

    #! Callback
    self.m_slotClickClose: "gui.CSlot" = None
    self.m_slotClickRightArrow: "gui.CSlot" = None
    self.m_slotClickLeftArrow: "gui.CSlot" = None
    self.m_slotClickPartyBtn: "gui.CSlot" = None
    self.m_slotClickIndividualBtn: "gui.CSlot" = None

    def OnClickClose(self, pComponent) -> "VOID": ...
    def OnClickRightArrow(self, pComponent) -> "VOID": ...
    def OnClickLeftArrow(self, pComponent) -> "VOID": ...
    def OnToggledPartyBtn(self, pComponent, bToggleDown) -> "VOID": ...
    def OnToggledIndividualBtn(self, pComponent, bToggleDown) -> "VOID": ...

    #! Variable
    self.m_pPageDialog = [None] * NUM_PAGE  # was gui.CDialog[NUM_PAGE]

    self.m_pEntryGroup = [None] * NUM_PAGE  # was CBudokaiTournamentEntryGroup[NUM_PAGE]
    self.m_pFightInfoGroup = [None] * NUM_PAGE  # was CBudokaiTournamentFightInfoGroup[NUM_PAGE]

    self.m_byMaxEntry: "RwUInt8" = None  # 최대 몇강.
    self.m_eCurrenctPage: "ePage" = None  # 현재 보이는 페이지.
    self.m_byIndividualFightInfoInputDoneCount: "RwUInt8" = None  # 현재 입력된 FightInfo 갯수.(서버 리퀘스트 용) 개인전
    self.m_byTeamFightInfoInputDoneCount: "RwUInt8" = None  # 현재 입력된 FightInfo 갯수.(서버 리퀘스트 용) 파티전

    self.m_pbtnRightArrow: "gui.CButton" = None
    self.m_pbtnLeftArrow: "gui.CButton" = None
    self.m_pstbIndividualGroupType: "gui.CStaticBox" = None

    self.m_pbtnParty: "gui.CButton" = None  # Toggle형식 버튼. 파티시 위의 세 컴포넌트가 사라지거나, 비활성화
    self.m_pbtnIndividual: "gui.CButton" = None

    self.m_ppnlLineBack: "gui.CPanel" = None  # 라인.
    self.m_ppnlQuestionMark: "gui.CPanel" = None  # -_-;;

    self.m_pstbTitle: "gui.CStaticBox" = None
    self.m_pstbInfomation: "gui.CStaticBox" = None  # 설명.

    self.m_pbtnClose: "gui.CButton" = None

    # public:  (we are all consenting adults here)
    self.m_mapIndividualEntryData: "dict" = None
    self.m_mapTeamEntryData: "dict" = None

    def FindIndividualEntryData(self, wJoinID) -> "sBUDOKAI_TOURNAMENT_INDIVIDUAL_ENTRY_DATA": ...
    def FindTeamEntryData(self, wJoinID) -> "sBUDOKAI_TOURNAMENT_TEAM_ENTRY_DATA": ...


# #endif//__BUDOKAI_TOURNAMENT_GUI_H__
