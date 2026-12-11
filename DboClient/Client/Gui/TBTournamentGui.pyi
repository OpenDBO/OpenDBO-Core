# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBTournamentGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TBTournamentGui.h` (232 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: TBTournamentGui.h
# Desc: 천하제일무도회 대전표
#
# 2008.09.25 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __TB_TOURNAMENT_GUI_H__  (preprocessor? i barely know her)
__TB_TOURNAMENT_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlBudokai import *  # noqa: F403 (it is fine)
from NtlTimeQuest import *  # noqa: F403 (it is fine)

# 대전정보
class CTBTournamentFightInfo:
    # public:  (we are all consenting adults here)
    #! Enumuration
    class CHILDSTATE(IntEnum):
        LEFT_ANIMATION_END = 0x01
        RIGHT_ANIMATION_END = 0x02
        ENDOFCHILDANIMATION = 0x03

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
    def __init__(self, pAboveNode, byMatchNumber, byMatchLevel, bParty): ...
    def __del__(self, arg1): ...

    #! Operation
    # 1. 대전 결과 받았을때 Line데이터 채우기, 한번 들어온 결과는 플래그를 켜준다.	애니메이션 플래그도 온~!!
    def SetFightResult(self, byMatchResult, wWinnerJoinID, wJoinID1, wJoinID2, byScore1, byScore2) -> "VOID": ...

    # 2. 각 진출했을때, 밑에서 올라온 데이터로 채워준다.
    def SetEntryData(self, byIdx, wJoinID) -> "VOID": ...

    # 3. 정보보기 버튼 눌렀을 때 동작
    def ClickFightInfo(self, arg1) -> "VOID": ...

    # 4. 이름 출력
    def ShowNameToInfoWnd(self, byTeamPos) -> "VOID": ...

    # 4. 애니메이션이 끝났을때.
    def EndOfAnimation(self, arg1) -> "VOID": ...

    #! Attribute
    def GetMatchNumber(self, arg1) -> "RwUInt8":
        return m_byMatchNumber
    def GetMatchLevel(self, arg1) -> "RwUInt8":
        return m_byMatchLevel
    def GetWinnerID(self, arg1) -> "RwUInt16":
        return m_wWinnerTeamJoinID
    def GetLeftEntryID(self, arg1) -> "RwUInt16":
        return m_stEntry[0].wJoinID
    def GetRightEntryID(self, arg1) -> "RwUInt16":
        return m_stEntry[1].wJoinID
    def GetWinnerPosition(self, arg1) -> "RwUInt8": ...
    def IsPartyData(self, arg1) -> "RwBool":
        return m_bParty
    def IsEnableToStartAnimation(self, arg1) -> "RwBool":
        return m_stEntry[0].bEntry and m_stEntry[1].bEntry

    def GetAboveFightInfo(self, arg1) -> "CTBTournamentFightInfo":
        return m_pAboveFightInfo

    # private:  (we are all consenting adults here)
    #! Variable
    # 위치 정보( 몇강 몇번째 경기 )
    self.m_byMatchNumber: "RwUInt8" = None  # 왼쪽부터 0번, 서버넘버
    self.m_byMatchLevel: "RwUInt8" = None  # 결승부터 0번, 서버넘버
    # 애니메이션되야하는 플래그( 하위 노드 2개로 부터 종료 신호를 받아야함. 즉 2가 되어야 함
    self.m_nEndOfBelowAnimation: "RwInt32" = None
    # 각 대전자의 참가 ID
    self.m_stEntry = [None] * 2  # was stENTRYINFO[2]
    # 대전 결과
    self.m_byMatchResult: "RwUInt8" = None  # eMATCH_RESULT
    self.m_wWinnerTeamJoinID: "RwUInt16" = None
    # 상위 노드
    self.m_pAboveFightInfo: "CTBTournamentFightInfo" = None
    # 파티 모드인가
    self.m_bParty: "RwBool" = None

class CTBTournamentInfoGroup:
    # public:  (we are all consenting adults here)
    def __init__(self, byPosOffset, nEntryCount, byTopOfDepth, byEndOfDepth, bParty, pFlash, pWinnerName, pWinnerEmblem): ...
    def __del__(self, arg1): ...

    def Update(self, fElapsed) -> "VOID": ...
    def Show(self, bShow) -> "VOID": ...

    def CreateFightData(self, byIndex, pAboveFightInfo, byMatchLevel, byMatchNumber) -> "VOID": ...
    def SetEntryData(self, byIndex, wJoinID) -> "VOID": ...
    def SetFightResultData(self, byMatchLevel, byMatchNumber, wJoinID1, wJoinID2, byMatchResult, wWinnerTeam, byScore1, byScore2) -> "RwBool": ...

    def FindFightInfo(self, byMatchLevel, byMatchNumber) -> "CTBTournamentFightInfo": ...

    def GetDepthNumberFromFlashArgs(self, szArgs, pDepth, pNumber) -> "CTBTournamentFightInfo": ...
    def GetDepthNumberTeamFromFlashArgs(self, szArgs, pDepth, pNumber, pTeam) -> "CTBTournamentFightInfo": ...
    def IsMyTeamInThisGroup(self, wjoinID) -> "RwBool": ...
    def DrawLine(self, byDepth, byNumber, byPos) -> "VOID": ...
    def FocusMyEntry(self, byDepth, byNumber, byPos) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    #! CallBack
    def OnFSCallBack(self, szCommand, szArgs) -> "VOID": ...

    self.m_slotFSCallBack: "gui.CSlot" = None

    #! Variable
    self.m_ppFightInfo: "CTBTournamentFightInfo" = None
    self.m_nFightInfoCount: "RwInt32" = None
    self.m_nEntryCount: "RwInt32" = None

    self.m_byPosOffset: "RwUInt8" = None
    self.m_byEndOfDepth: "RwUInt8" = None
    self.m_byTopOfDepth: "RwUInt8" = None
    self.m_bParty: "RwBool" = None

    self.m_pFlash: "gui.CFlash" = None
    self.m_pWinnerName: "gui.CStaticBox" = None
    self.m_pWinnerEmblem: "gui.CStaticBox" = None

class CTBTournamentFinalInfoGroup(CTBTournamentInfoGroup):
    # public:  (we are all consenting adults here)
    class NAMEINDEX(IntEnum):
        SEMIFINAL1_LEFT = auto()
        SEMIFINAL1_RIGHT = auto()
        SEMIFINAL2_LEFT = auto()
        SEMIFINAL2_RIGHT = auto()
        FINAL_LEFT = auto()
        FINAL_RIGHT = auto()
        NUM_NAME = auto()
    def __init__(self, byPosOffset, nEntryCount, byTopOfDepth, byEndOfDepth, bParty, pFlash, pWinnerName, pWinnerEmblem): ...
    def __del__(self, arg1): ...

    def CreateFightData(self, byIndex, pAboveFightInfo, byMatchLevel, byMatchNumber) -> "VOID": ...
    def SetEntryData(self, byIndex, wJoinID) -> "VOID":
        /* Do Nothing */
    def SetFightResultData(self, byMatchLevel, byMatchNumber, wJoinID1, wJoinID2, byMatchResult, wWinnerTeam, byScore1, byScore2) -> "RwBool": ...
    def SetFinalEntryData(self, eNameIndex, szName) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    #! CallBack
    def OnFinalFSCallBack(self, szCommand, szArgs) -> "VOID": ...

    self.m_slotFinalFSCallBack: "gui.CSlot" = None

    #! Variable
    self.m_pName = [None] * NUM_NAME  # was gui.CStaticBox[NUM_NAME]
    self.m_pEmblem = [None] * NUM_NAME  # was gui.CStaticBox[NUM_NAME]

class CTBTournamentGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Enumuration
    class ePage(IntEnum):
        TOURNAMENT_INDIVIDUAL_A = auto()
        TOURNAMENT_INDIVIDUAL_B = auto()
        TOURNAMENT_INDIVIDUAL_FINAL = auto()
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
    def CreateFightDataGroup(self, arg1) -> "VOID": ...
    def DeleteFightDataGroup(self, arg1) -> "VOID": ...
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
    def OnClickPartyBtn(self, pComponent) -> "VOID": ...
    def OnClickIndividualBtn(self, pComponent) -> "VOID": ...

    #! Variable
    self.m_pInfoGroup = [None] * NUM_PAGE  # was CTBTournamentInfoGroup[NUM_PAGE]

    self.m_byMaxEntry: "RwUInt8" = None  # 최대 몇강.
    self.m_eCurrentPage: "ePage" = None  # 현재 보이는 페이지.
    self.m_byIndividualFightInfoInputDoneCount: "RwUInt8" = None  # 현재 입력된 FightInfo 갯수.(서버 리퀘스트 용) 개인전
    self.m_byTeamFightInfoInputDoneCount: "RwUInt8" = None  # 현재 입력된 FightInfo 갯수.(서버 리퀘스트 용) 파티전

    self.m_pbtnRightArrow: "gui.CButton" = None
    self.m_pbtnLeftArrow: "gui.CButton" = None
    self.m_pstbIndividualGroupType: "gui.CStaticBox" = None

    self.m_pbtnParty: "gui.CButton" = None  # Toggle형식 버튼. 파티시 위의 세 컴포넌트가 사라지거나, 비활성화
    self.m_pbtnIndividual: "gui.CButton" = None

    self.m_pstbTitle: "gui.CStaticBox" = None
    self.m_pstbInfomation: "gui.CStaticBox" = None  # 설명.
    self.m_pbtnNextInfomation: "gui.CButton" = None  # 다음 설명 버튼.

    self.m_pbtnClose: "gui.CButton" = None

    # public:  (we are all consenting adults here)
    self.m_mapIndividualEntryInfo: "dict" = None
    self.m_mapTeamEntryInfo: "dict" = None
    self.m_mapIndividualEntryData: "dict" = None
    self.m_mapTeamEntryData: "dict" = None

    def FindIndividualEntryInfo(self, wJoinID) -> "sBUDOKAI_TOURNAMENT_ENTRY_TEAM_INFO": ...
    def FindTeamEntryInfo(self, wJoinID) -> "sBUDOKAI_TOURNAMENT_ENTRY_TEAM_INFO": ...
    def FindIndividualEntryData(self, wJoinID) -> "sBUDOKAI_TOURNAMENT_INDIVIDUAL_ENTRY_DATA": ...
    def FindTeamEntryData(self, wJoinID) -> "sBUDOKAI_TOURNAMENT_TEAM_ENTRY_DATA": ...


# #endif//__BUDOKAI_TOURNAMENT_GUI_H__
