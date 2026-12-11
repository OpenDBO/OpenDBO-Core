# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTSCQAgency.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTSCQAgency.h` (269 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCQAGENCY_H_  (preprocessor? i barely know her)
_DBO_TSCQAGENCY_H_ = True


from DboTSCore import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)


CDboTSCQCtrl = object  # forward declaration (python: "what is a forward declaration")
CDboUnifiedQuestNarration = object  # forward declaration (python: "what is a forward declaration")
sMOB_TBLDAT = object  # forward declaration (python: "what is a forward declaration")


#
# Client quest agency


class CDboTSCQAgency(CDboTSQAgency, RWS.CEventHandler):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sAvarPosInfo:
        self.uiWorldIx: "unsigned" = None
        float fPosX, fPosZ

        def __init__(self):
            Clear()

        def Clear(self) -> None:
            uiWorldIx = 0xffffffff
            fPosX = FLT_MAX
            fPosZ = FLT_MAX

    @dataclass  # was a struct
    class sCOL_TRIG_OBJ_INFO:
        def __init__(self, uiStandTime):
            return

        self.uiEraseTime: "int" = None

        self.hHandle: "int" = None
        self.uiStandTime: "int" = None

    mapdef_COL_TRIG_OBJ_LIST = dict

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_QuestInfo: "SGET_QUEST_INFO" = None

    self.m_sAvatarCurPos: "sAvarPosInfo" = None

    self.m_defColTrigObjCache: "mapdef_COL_TRIG_OBJ_LIST" = None

    self.m_pUnifiedQuestNarration: "CDboUnifiedQuestNarration" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetQuestInfoList(self, eEvtGenType, uiOwnerId, pParameter=None) -> "SGET_QUEST_INFO": ...

    def GetQuestInfoList_ForQuestSerarch(self, uiWorldTblIdx, fX, fZ, fRadius) -> "SGET_QUEST_INFO": ...

    def HasEventNPCInProgressQuest(self, uiNPCIdx) -> "bool": ...

    def IsQuestMob(self, pMobTbl) -> "bool": ...

    def HandleEvents(self, Msg) -> None: ...

    def Update(self) -> None: ...

    def IsSameKeyTSKeyWithQMKey(self, sKey, QMKey) -> "bool": ...
    def GetTIDFromQuestMarkKey(self, Key) -> "NTL_TS_T_ID": ...
    def MakeQuestMarkKey(self, byQProgType, tId, tcId, byType=0xff, uiUserData1=0xffffffff, uiUserData2=0xffffffff) -> "QM_KEY": ...
    def SplitQuestMarkKey(self, Key, byQProgType, tId, tcId, byType, uiUserData1, uiUserData2) -> None: ...

    def GetQuestText(self, tID) -> "wchar_t": ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def MakeTriggerController(self, pTrig) -> "CDboTSTCtrl": ...

    def FindColTrigObj(self, hHandle) -> "sCOL_TRIG_OBJ_INFO": ...
    def AttachColTrigObj(self, hHandle) -> None: ...

    def GetStarterOrRewardEventInfo(self, tID, uiEventType, uiEventID, bIsStarter) -> None: ...

    # Message
    # public:  (we are all consenting adults here)
    #////////////////////////////////////////////////////////////////////////
    #
    #	Client <-> Server 메시지들
    #
    #////////////////////////////////////////////////////////////////////////

    # 퀘스트 공유
    def UG_Quest_Share(self, tId) -> None: ...
    def GU_Quest_Share_Nfy(self, wResultCode, hActor, tId) -> None: ...

    # 초기 게임 진입 시 처리 되는 메시지들
    # 퀘스트 전용
    def GU_Avatar_TS_Completed_Info(self, sInfo) -> None: ...
    def GU_Avatar_TS_Progress_Info(self, sInfo) -> None: ...

    # 트리거 시스템 흐름 진행 관련 메시지들
    def UG_Avatar_TS_Confirm_Step(self, tId, tcCurId, tcNextId, uiParam, byEventType, uiEventData) -> None: ...
    def GU_Avatar_TS_Confirm_Step(self, wResultCode, tId, tcCurId, tcNextId) -> None: ...

    # 퀘스트 포기
    def UG_Avatar_TS_GiveUp_Quest(self, tId) -> None: ...
    def GU_Avatar_TS_GiveUp_Quest(self, wResultCode, tId) -> None: ...

    # 서버 이벤트
    def GU_Avatar_TS_SToC_Event_Start_NFY(self, tId, tcId, taId) -> None: ...
    def GU_Avatar_TS_SToC_Event_End_NFY(self, tId, tcId, taId) -> None: ...
    def GU_Avatar_TS_SToC_Event_Update_NFY(self, tId, tcId, taId, bySvrEvtType, bySlot, uEvtData) -> None: ...

    # TS 상태 업데이트 메시지
    def GU_TS_Update_State(self, tId, byType, wTSState, uiParam=0xffffffff) -> None: ...
    def UG_TS_Update_State(self, tId, byType, wTSState, uiParam=0xffffffff) -> None: ...

    # 서버로부터 받는 TS 진행 이벤트
    def GU_TS_Update_Event_Nfy(self, eID) -> None: ...

    # 서버로부터 받는 TS 강제 실행 명령
    def GU_TS_Excute_Trigger(self, tID) -> None: ...

    # 서버로부터 받는 TMQ 관련 완료 및 진행중 퀘스트 제거 이벤트
    def GU_TS_RemoveTMQQuest(self, tMin, tMax) -> None: ...

    def GU_Qeust_Force_Completion(self, tID) -> None: ...

    #////////////////////////////////////////////////////////////////////////
    #
    #	Client <-> Client TS 메시지들
    #
    #////////////////////////////////////////////////////////////////////////

    #////////////////////////////////////////////////////////////////////////
    #
    #	Global
    #
    #////////////////////////////////////////////////////////////////////////

    def TU_RegQuestInfoNfy(self, tId, tcId, taId, bNewRegister, bQuestShare, uiQAreaName, uiQState, uiQTitle, uiQGoal, eQSortType) -> None: ...

    def TU_UnregQuestInfoNfy(self, tId) -> None: ...

    def TU_ShowQuestWindowNfy(self, tId) -> None: ...

    def TU_ShowQuestIndicatorNfy(self, tId, bAuto) -> None: ...

    def TU_UpdateQuestStateNfy(self, tId, bOutStateMsg, uiUpdatedQState, uiQState, uiQuestTitle, eEvtInfoType, uEvtInfoData) -> None: ...

    def TU_UpdateQuestProgressInfoNfy(self, tId, eEvtInfoType, uEvtInfoData, uiTimeLimit) -> None: ...

    def TU_AcceptProposal(self, tId, tgId, tcId) -> None: ...

    def TU_AcceptReward(self, tId, tgId, tcId, uiQTitle, bOutStateMsg) -> None: ...

    def TU_AcceptGiveUp(self, tId, tgId, uiQTitle) -> None: ...

    def UT_GiveUpQuest(self, tId) -> None: ...

    def UT_UpdateAvatarPos(self, uiWorldIdx, fPosX, fPosZ) -> None: ...

    def TU_FinishQuest(self, byTSType, tID) -> None: ...

    #////////////////////////////////////////////////////////////////////////
    #
    #	Event
    #
    #////////////////////////////////////////////////////////////////////////

    def UT_EventDoQuest(self, sQuestInfo, eEvtGenType, uiOwnerId, pParameter=None, bTransCameraCtrlRight=False) -> None: ...

    def UT_DoTutorialQuest(self, tId) -> None: ...

    #////////////////////////////////////////////////////////////////////////
    #
    #	Container
    #
    #////////////////////////////////////////////////////////////////////////

    # 제안 대화 상자
    def TU_ShowProposalDialog(self, sKey, pCont, pContRwd) -> None: ...
    def UT_ShowProposalDialog(self, sKey, bAccept) -> None: ...

    # 사용자 보상 선택 대화 상자
    def TU_ShowRewardDialog(self, sKey, pQCtrl, pContRwd) -> None: ...
    def UT_ShowRewardDialog(self, sKey, nSelIdx, bCancel) -> None: ...

    # 사용자 선택 대화 상자
    def TU_ShowUserSelectionDialog(self, sKey, pQCtrl, pCont) -> None: ...
    def UT_ShowUserSelectionDialog(self, sKey, tcSelId, bCancel) -> None: ...

    # 나래이션 대화 상자
    def TU_ShowNarrationDialog(self, sKey, pCont) -> None: ...
    def UT_ShowNarrationDialog(self, sKey, bCancel) -> None: ...

    # 통합 나래이션 대화 상자
    def TU_ShowUnifiedNarrationDialog(self, sKey, pCont) -> None: ...
    def UT_ShowUnifiedNarrationDialog(self, sKey, bCancel) -> None: ...

    #////////////////////////////////////////////////////////////////////////
    #
    #	Action
    #
    #////////////////////////////////////////////////////////////////////////

    # 서버 이벤트
    def TU_ServerEvent(self, sKey, pQCtrl) -> None: ...
    def UT_ServerEvent(self, sKey) -> None: ...

    # NPC 대화
    def TU_ShowNPCConv(self, sKey, pAct) -> None: ...
    def UT_ShowNPCConv(self, sKey) -> None: ...

    # 퀘스트 정보 등록
    def TU_RegisterQuestInfo(self, sKey, pQCtrl) -> None: ...
    def UT_RegisterQuestInfo(self, sKey) -> None: ...

    # 카메라 연출
    def TU_CameraDirection(self, sKey, pAct) -> None: ...
    def UT_CameraDirection(self, sKey) -> None: ...

    # Object 대화
    def TU_ShowObjConv(self, sKey, pAct) -> None: ...
    def UT_ShowObjConv(self, sKey) -> None: ...

    # Hint
    def TU_Hint(self, sKey, pAct) -> None: ...
    def UT_Hint(self, sKey) -> None: ...

    # Open inventory
    def TU_Open_Window(self, sKey, pAct) -> None: ...
    def UT_Open_Window(self, sKey) -> None: ...

    # PC conversation
    def TU_PC_ConvNfy(self, sKey, pAct) -> None: ...

    # Teleport Mudosa
    def TU_TelMudosa(self, sKey, pAct) -> None: ...
    def UT_TelMudosa(self, sKey, byMudosaIndex, bCancel) -> None: ...

    # Register client timing
    def TU_RegCTiming(self, sKey, pAct) -> None: ...
    def UT_RegCTiming(self, sKey) -> None: ...

    # Execute client group
    def TU_ExcCGroup(self, sKey, pAct) -> None: ...
    def UT_ExcCGroup(self, sKey) -> None: ...


# #endif
