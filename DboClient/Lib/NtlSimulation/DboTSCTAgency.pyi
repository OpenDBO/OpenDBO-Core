# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTSCTAgency.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTSCTAgency.h` (189 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCTAGENCY_H_  (preprocessor? i barely know her)
_DBO_TSCTAGENCY_H_ = True


from DboTSCore import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)


CDboTSCTCtrl = object  # forward declaration (python: "what is a forward declaration")
CDboUnifiedQuestNarration = object  # forward declaration (python: "what is a forward declaration")


#
# Client trigger agency


class CDboTSCTAgency(CDboTSTAgency, RWS.CEventHandler):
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
    self.m_TriggerInfo: "SGET_QUEST_INFO" = None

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

    def Update(self) -> None: ...

    def HandleEvents(self, Msg) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def MakeTriggerController(self, pTrig) -> "CDboTSTCtrl": ...

    def FindColTrigObj(self, hHandle) -> "sCOL_TRIG_OBJ_INFO": ...
    def AttachColTrigObj(self, hHandle) -> None: ...

    # Message
    # public:  (we are all consenting adults here)
    #////////////////////////////////////////////////////////////////////////
    #
    #	Client <-> Server 메시지들
    #
    #////////////////////////////////////////////////////////////////////////

    # 트리거 시스템 흐름 진행 관련 메시지들
    def UG_Avatar_TS_Confirm_Step(self, tId, tcCurId, tcNextId, uiParam, byEventType, uiEventData) -> None: ...
    def GU_Avatar_TS_Confirm_Step(self, wResultCode, tId, tcCurId, tcNextId) -> None: ...

    # TS 상태 업데이트 메시지
    def GU_TS_Update_State(self, tId, byType, wTSState, uiParam=0xffffffff) -> None: ...
    def UG_TS_Update_State(self, tId, byType, wTSState, uiParam=0xffffffff) -> None: ...

    # 서버로부터 받는 TS 진행 이벤트
    def GU_TS_Update_Event_Nfy(self, eID) -> None: ...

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

    def UT_UpdateAvatarPos(self, uiWorldIdx, fPosX, fPosZ) -> None: ...

    def TU_FinishQuest(self, byTSType, tID) -> None: ...

    #////////////////////////////////////////////////////////////////////////
    #
    #	Event
    #
    #////////////////////////////////////////////////////////////////////////

    def UT_EventDoTrigger(self, sQuestInfo, eEvtGenType, uiOwnerId, pParameter=None) -> None: ...

    #////////////////////////////////////////////////////////////////////////
    #
    #	Container
    #
    #////////////////////////////////////////////////////////////////////////

    # 제안 대화 상자
    def TU_ShowProposalDialog(self, sKey, pCont, pContRwd) -> None: ...
    def UT_ShowProposalDialog(self, sKey, bAccept) -> None: ...

    # 사용자 보상 선택 대화 상자
    def TU_ShowRewardDialog(self, sKey, pTCtrl, pContRwd) -> None: ...
    def UT_ShowRewardDialog(self, sKey, nSelIdx, bCancel) -> None: ...

    # 사용자 선택 대화 상자
    def TU_ShowUserSelectionDialog(self, sKey, pTCtrl, pCont) -> None: ...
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

    # NPC 대화
    def TU_ShowNPCConv(self, sKey, pAct) -> None: ...
    def UT_ShowNPCConv(self, sKey) -> None: ...

    # 카메라 연출
    def TU_CameraDirection(self, sKey, pAct) -> None: ...
    def UT_CameraDirection(self, sKey) -> None: ...

    # Object 대화
    def TU_ShowObjConv(self, sKey, pAct) -> None: ...
    def UT_ShowObjConv(self, sKey) -> None: ...

    # Hint
    def TU_Hint(self, sKey, pAct) -> None: ...
    def UT_Hint(self, sKey) -> None: ...

    # Open Window
    def TU_Open_Window(self, sKey, pAct) -> None: ...
    def UT_Open_Window(self, sKey) -> None: ...

    # PC conversation
    def TU_PC_ConvNfy(self, sKey, pAct) -> None: ...

    # Teleport Mudosa
    def TU_TelMudosa(self, sKey, pAct) -> None: ...
    def UT_TelMudosa(self, sKey, byMudosaIndex, bCancel) -> None: ...


# #endif
