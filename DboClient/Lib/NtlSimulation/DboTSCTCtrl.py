# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTSCTCtrl.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTSCTCtrl.cpp` (1536 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from DboTSCTCtrl import *  # noqa: F403 (it is fine)
from DboTSCTRecv import *  # noqa: F403 (it is fine)
from DboTSCTAgency import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlClock import *  # noqa: F403 (it is fine)
from NTLResultCode import *  # noqa: F403 (it is fine)
from DboTSDefine import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)


#
# Client trigger controller


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Update(self) -> None:
    # 종료 상태인 경우
    if IsExitState():
        return

    # 예외 타이머 업데이트
    UpdateExceptionTimer()

    # 대기 타이머 업데이트
    UpdateTimeWait()

    # 대기 타이머 동작
    if not IsTimeWait():
        # 동기화 큐가 동작 중이면 다음 단계로 진행하지 않는다
        if IsContSyncQueueEmpty():
            # 퀘스트를 진행한다
            UpdateTSStep()

def GetCurTime(self) -> "int":
    if API_GetGameClock():
        return API_GetGameClock().GetTime_AvatarTime()
    return 0

def Cont_GCond(self, pCont) -> "NTL_TSRESULT":
    pContGCond = pCont
    tID = GetTrigger().GetID()
    tgID = (pContGCond.GetParent()).GetID()
    tcID = pContGCond.GetID()

    sParam: "sCTRUN_PARAM" = None
    sParam.SetControl( self )
    sParam.SetAgency( GetParent() )

    # 일반적인 조건 컨테이너는 클라이언트에서 먼저 실행하고 문제 없으면 서버로 검증을 요구한다
    tsResult = GetTrigger().RunTarget( tgID, tcID, GetParent().GetRecv(), sParam )
    if tsResult & NTL_TSRESULT_TYPE_ERROR:
        CNtlTSLog.Log( "Can not progress the trigger container. Info[%d,%d]. [%s]", tID, tcID, TS_CODE_TRACE() )
        return tsResult

    # 조건을 만족함
    if NTL_TSRESULT_TYPE_SUCCESS == tsResult:
        pNextCont = GetTrigger().GetGroup( tgID ).GetChildCont( pContGCond.GetYesLinkID() )
        if 0 == pNextCont:
            CNtlTSLog.Log( "Must have the next container. Info[%d,%d,%d,%d]. [%s]", tID, tgID, tcID, pContGCond.GetYesLinkID(), TS_CODE_TRACE() )
            return NTL_TSRESULT_TYPE_ERROR

        # 서버에게 다음 단계로 진행해도 되는지 물어본다
        uiParam = [ 0xffffffff , 0xffffffff , 0xffffffff , 0xffffffff ]

        UG_Avatar_TS_Confirm_Step( tcID, pNextCont.GetID(), uiParam, GetEventType(), GetEventData() )
    # 현재는 조건을 만족하지는 못하나 다음에는 조건을 만족할 수 있음
    # 현재도 조건을 만족하지는 못하고 다음에도 절대 조건을 만족할 수 없는 경우
    elif (tsResult & NTL_TSRESULT_TYPE_COND_CAN_PROGRESS) or (tsResult & NTL_TSRESULT_TYPE_COND_CANT_PROGRESS):
        # 만약 No에 연결된 링크가 있다면 실행한다
        pNextCont = GetTrigger().GetGroup( tgID ).GetChildCont( pContGCond.GetNoLinkID() )
        if pNextCont:
            # 서버에게 다음 단계로 진행해도 되는지 물어본다
            uiParam = [ 0xffffffff , 0xffffffff , 0xffffffff , 0xffffffff ]

            UG_Avatar_TS_Confirm_Step( tcID, pNextCont.GetID(), uiParam, GetEventType(), GetEventData() )

    return tsResult

def Cont_GAct(self, pCont) -> "NTL_TSRESULT":
    pContGAct = pCont
    tID = GetTrigger().GetID()
    tgID = (pContGAct.GetParent()).GetID()
    tcID = pContGAct.GetID()

    # 일반적인 액션 컨테이너는 서버에게 실행을 요청하고 응답을 받은 시점에서 실행을 한다
    pNextCont = GetTrigger().GetGroup( tgID ).GetChildCont( pContGAct.GetNextLinkID() )
    if 0 == pNextCont:
        CNtlTSLog.Log( "Must have the next container. Info[%d,%d,%d,%d]. [%s]", tID, tgID, tcID, (m_pCurTSP).GetNextLinkID(), TS_CODE_TRACE() )
        return NTL_TSRESULT_TYPE_ERROR

    # 서버에게 다음 단계로 진행해도 되는지 물어본다
    uiParam = [ 0xffffffff , 0xffffffff , 0xffffffff , 0xffffffff ]

    UG_Avatar_TS_Confirm_Step( tcID, pNextCont.GetID(), uiParam, GetEventType(), GetEventData() )

    return NTL_TSRESULT_TYPE_SUCCESS

def Cont_UserSel(self, pCont) -> "NTL_TSRESULT":
    pContUsr = pCont
    tID = GetTrigger().GetID()
    tgID = (pContUsr.GetParent()).GetID()
    tcID = pContUsr.GetID()

    # 유저에게 유저 선택창 출력
    sTS_KEY sKey; sKey.Init()
    sKey.tID = tID
    sKey.tgID = tgID
    sKey.tcID = tcID

    TU_ShowUserSelectionDialog( sKey, pContUsr )

    return NTL_TSRESULT_TYPE_SUCCESS

def Cont_Reward(self, pCont) -> "NTL_TSRESULT":
    pContRwd = pCont
    tID = GetTrigger().GetID()
    tgID = (pContRwd.GetParent()).GetID()
    tcID = pContRwd.GetID()

    sParam: "sCTRUN_PARAM" = None
    sParam.SetControl( self )
    sParam.SetAgency( GetParent() )

    # 보상 컨테이너는 클라이언트에서 먼저 실행하고 문제 없으면 서버로 검증을 요구한다
    tsResult = GetTrigger().RunTarget( tgID, tcID, GetParent().GetRecv(), sParam )
    if tsResult & NTL_TSRESULT_TYPE_ERROR:
        CNtlTSLog.Log( "Can not progress the trigger container. Info[%d,%d,%d]. [%s]", tID, tgID, tcID, TS_CODE_TRACE() )
        return tsResult

    # 조건을 만족함
    if NTL_TSRESULT_TYPE_SUCCESS == tsResult:
        # 유저에게 대화 출력.
        # 그리고, 유저가 주어진 보상중 하나를 선택해서 알려줘야 함
        sTS_KEY sKey; sKey.Init()
        sKey.tID = tID
        sKey.tgID = tgID
        sKey.tcID = tcID

        TU_ShowRewardDialog( sKey, pContRwd )

    return tsResult

def Cont_Start(self, pCont) -> "NTL_TSRESULT":
    pContStart = pCont
    tID = GetTrigger().GetID()
    tgID = (pContStart.GetParent()).GetID()
    tcID = pContStart.GetID()

    sParam: "sCTRUN_PARAM" = None
    sParam.SetControl( self )
    sParam.SetAgency( GetParent() )

    # 시작 컨테이너는 클라이언트에서 먼저 실행하고 문제 없으면 서버로 검증을 요구한다
    tsResult = GetTrigger().RunTarget( tgID, tcID, GetParent().GetRecv(), sParam )
    if tsResult & NTL_TSRESULT_TYPE_ERROR:
        CNtlTSLog.Log( "Can not progress the trigger container. Info[%d,%d,%d]. [%s]", tID, tgID, tcID, TS_CODE_TRACE() )
        return tsResult

    # 조건을 만족함
    if NTL_TSRESULT_TYPE_SUCCESS == tsResult:
        pNextCont = GetTrigger().GetGroup( tgID ).GetChildCont( pContStart.GetYesLinkID() )
        if 0 == pNextCont:
            CNtlTSLog.Log( "Must have the next container. Info[%d,%d,%d,%d]. [%s]", tID, tgID, tcID, pContStart.GetYesLinkID(), TS_CODE_TRACE() )
            return NTL_TSRESULT_TYPE_ERROR

        # 서버에게 다음 단계로 진행해도 되는지 물어본다
        uiParam = [ 0xffffffff , 0xffffffff , 0xffffffff , 0xffffffff ]

        UG_Avatar_TS_Confirm_Step( tcID, pNextCont.GetID(), uiParam, GetEventType(), GetEventData() )
    # 시작 컨테이너에서 시작을 다음으로 진행 할 수 없는 경우는 무조건 No를 실행한다
    elif (tsResult & NTL_TSRESULT_TYPE_COND_CAN_PROGRESS) or (tsResult & NTL_TSRESULT_TYPE_COND_CANT_PROGRESS):
        # 만약 No에 연결된 링크가 있다면 실행한다
        pNextCont = GetTrigger().GetGroup( tgID ).GetChildCont( pContStart.GetNoLinkID() )

        if pNextCont:
            # 서버에게 다음 단계로 진행해도 되는지 물어본다
            uiParam = [ 0xffffffff , 0xffffffff , 0xffffffff , 0xffffffff ]

            UG_Avatar_TS_Confirm_Step( tcID, pNextCont.GetID(), uiParam, GetEventType(), GetEventData() )

    return tsResult

def Cont_End(self, pCont) -> "NTL_TSRESULT":
    pContEnd = pCont
    tID = GetTrigger().GetID()
    tgID = (pContEnd.GetParent()).GetID()
    tcID = pContEnd.GetID()

    # 서버에게 다음 단계로 진행해도 되는지 물어본다
    uiParam = [ 0xffffffff , 0xffffffff , 0xffffffff , 0xffffffff ]

    UG_Avatar_TS_Confirm_Step( tcID, NTL_TS_TC_ID_INVALID, uiParam, GetEventType(), GetEventData() )

    return NTL_TSRESULT_TYPE_SUCCESS

def Cont_Narration(self, pCont) -> "NTL_TSRESULT":
    pContNarration = pCont

    sTS_KEY sKey; sKey.Init()
    sKey.tID = GetTrigger().GetID()
    sKey.tgID = (pContNarration.GetParent()).GetID()
    sKey.tcID = pContNarration.GetID()

    # 유저에게 나래이션 대화 출력.
    TU_ShowNarrationDialog( sKey, pContNarration )

    return NTL_TSRESULT_TYPE_SUCCESS

def Cont_Proposal(self, pCont) -> "NTL_TSRESULT":
    pContProposal = pCont

    sTS_KEY sKey; sKey.Init()
    sKey.tID = GetTrigger().GetID()
    sKey.tgID = (pContProposal.GetParent()).GetID()
    sKey.tcID = pContProposal.GetID()

    pRwd = GetTrigger().GetGroup( sKey.tgID ).GetChildCont( pContProposal.GetReward() )

    if pRwd and pRwd.IsDerivedClass( "CDboTSContReward" ):
        TU_ShowProposalDialog( sKey, pContProposal, pRwd )
    else:
        TU_ShowProposalDialog( sKey, pContProposal, 0 )

    return NTL_TSRESULT_TYPE_SUCCESS

def Cont_Switch(self, pCont) -> "NTL_TSRESULT":
    pContSwitch = pCont
    tcID = pContSwitch.GetID()

    # 서버에게 다음 단계로 진행해도 되는지 물어본다
    uiParam = [ 0xffffffff , 0xffffffff , 0xffffffff , 0xffffffff ]

    UG_Avatar_TS_Confirm_Step( tcID, NTL_TS_TC_ID_INVALID, uiParam, GetEventType(), GetEventData() )

    return NTL_TSRESULT_TYPE_SUCCESS

def Cont_UnifiedNarration(self, pCont) -> "NTL_TSRESULT":
    pContNarration = pCont

    sTS_KEY sKey; sKey.Init()
    sKey.tID = GetTrigger().GetID()
    sKey.tgID = (pContNarration.GetParent()).GetID()
    sKey.tcID = pContNarration.GetID()

    # 유저에게 나래이션 대화 출력.
    TU_ShowUnifiedNarrationDialog( sKey, pContNarration )

    return NTL_TSRESULT_TYPE_SUCCESS

def UpdateTSStep(self) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    # 현재 진행 중인 컨테이너가 없다는 것은 시작을 의미함
    if 0 == m_pCurTSP:
        m_pCurTSP = GetTrigger().GetGroup( NTL_TS_MAIN_GROUP_ID ).GetChildCont( START_CONTAINER_ID )
        if 0 == m_pCurTSP:
            SetError()
            CNtlTSLog.Log( "Can not find the start container id. Info[%d]. [%s]", GetTrigger().GetID(), TS_CODE_TRACE() )
            return

    match m_pCurTSP.GetEntityType():
        case DBO_CONT_TYPE_ID_CONT_GCOND:
            if Cont_GCond( m_pCurTSP ) & NTL_TSRESULT_TYPE_ERROR:
                SetError()
                CNtlTSLog.Log( "The trigger running error. Info[%d,%d]. [%s]", GetTrigger().GetID(), m_pCurTSP.GetID(), TS_CODE_TRACE() )
                return
        break
        case DBO_CONT_TYPE_ID_CONT_GACT:
            if Cont_GAct( m_pCurTSP ) & NTL_TSRESULT_TYPE_ERROR:
                SetError()
                CNtlTSLog.Log( "The trigger running error. Info[%d,%d]. [%s]", GetTrigger().GetID(), m_pCurTSP.GetID(), TS_CODE_TRACE() )
                return
        break
        case DBO_CONT_TYPE_ID_CONT_USERSEL:
            if Cont_UserSel( m_pCurTSP ) & NTL_TSRESULT_TYPE_ERROR:
                SetError()
                CNtlTSLog.Log( "The trigger running error. Info[%d,%d]. [%s]", GetTrigger().GetID(), m_pCurTSP.GetID(), TS_CODE_TRACE() )
                return
        break
        case DBO_CONT_TYPE_ID_CONT_REWARD:
            if Cont_Reward( m_pCurTSP ) & NTL_TSRESULT_TYPE_ERROR:
                SetError()
                CNtlTSLog.Log( "The trigger running error. Info[%d,%d]. [%s]", GetTrigger().GetID(), m_pCurTSP.GetID(), TS_CODE_TRACE() )
                return
        break
        case DBO_CONT_TYPE_ID_CONT_START:
            if Cont_Start( m_pCurTSP ) & NTL_TSRESULT_TYPE_ERROR:
                SetError()
                CNtlTSLog.Log( "The trigger running error. Info[%d,%d]. [%s]", GetTrigger().GetID(), m_pCurTSP.GetID(), TS_CODE_TRACE() )
                return
        break
        case DBO_CONT_TYPE_ID_CONT_END:
            if Cont_End( m_pCurTSP ) & NTL_TSRESULT_TYPE_ERROR:
                SetError()
                CNtlTSLog.Log( "The trigger running error. Info[%d,%d]. [%s]", GetTrigger().GetID(), m_pCurTSP.GetID(), TS_CODE_TRACE() )
                return
        break
        case DBO_CONT_TYPE_ID_CONT_NARRATION:
            if Cont_Narration( m_pCurTSP ) & NTL_TSRESULT_TYPE_ERROR:
                SetError()
                CNtlTSLog.Log( "The trigger running error. Info[%d,%d]. [%s]", GetTrigger().GetID(), m_pCurTSP.GetID(), TS_CODE_TRACE() )
                return
        break
        case DBO_CONT_TYPE_ID_CONT_PROPOSAL:
            if Cont_Proposal( m_pCurTSP ) & NTL_TSRESULT_TYPE_ERROR:
                SetError()
                CNtlTSLog.Log( "The trigger running error. Info[%d,%d]. [%s]", GetTrigger().GetID(), m_pCurTSP.GetID(), TS_CODE_TRACE() )
                return
        break
        case DBO_CONT_TYPE_ID_CONT_SWITCH:
            if Cont_Switch( m_pCurTSP ) & NTL_TSRESULT_TYPE_ERROR:
                SetError()
                CNtlTSLog.Log( "The trigger running error. Info[%d,%d]. [%s]", GetTrigger().GetID(), m_pCurTSP.GetID(), TS_CODE_TRACE() )
                return
        break
        case DBO_CONT_TYPE_ID_CONT_UNIFIED_NARRATION:
            if Cont_UnifiedNarration( m_pCurTSP ) & NTL_TSRESULT_TYPE_ERROR:
                SetError()
                CNtlTSLog.Log( "The trigger running error. Info[%d,%d]. [%s]", GetTrigger().GetID(), m_pCurTSP.GetID(), TS_CODE_TRACE() )
                return
        break

def ChangeTSState(self, uiChangFlag) -> None:
    if eTS_PROG_STATE_PROGRESS_FAILED == uiChangFlag:
        if IsFailed():
            # 서버에게 Failed 설정 상태를 전송한다
            UG_TS_Update_State( eTSSTATE_TYPE_ADD, eTS_SVR_STATE_FAILED )

            # 에러 상태이면 PC 트리거의 경우 강제 종료 상태로 이동한다
            SetExitState()
        else:
            UG_TS_Update_State( eTSSTATE_TYPE_REMOVE, eTS_SVR_STATE_FAILED )
    elif eTS_PROG_STATE_ERROR_BLOCK == uiChangFlag:
        if IsError():
            # 서버에게 에러 설정 상태를 전송한다
            UG_TS_Update_State( eTSSTATE_TYPE_ADD, eTS_SVR_STATE_ERROR )

            # 에러 상태이면 PC 트리거의 경우 강제 종료 상태로 이동한다
            SetExitState()
        else:
            # 서버에게 에러 설정 해재 상태를 전송한다
            UG_TS_Update_State( eTSSTATE_TYPE_REMOVE, eTS_SVR_STATE_ERROR )
    elif eTS_PROG_STATE_EXIT == uiChangFlag:
        if IsExitState():
            # 클라이언트에게 트리거 종료를 알림
            (GetParent()).TU_FinishQuest( TS_TYPE_PC_TRIGGER_CS, GetTrigger().GetID() )

def IfInterestingDoExceptionGroup(self, tgId) -> "bool":
    if NTL_TS_EXCEPT_CLIENT_GROUP_ID_BEGIN <= tgId and tgId <= NTL_TS_EXCEPT_CLIENT_GROUP_ID_END:
        return True
    return False

def UG_Avatar_TS_Confirm_Step(self, tcCurId, tcNextId, uiParam, byEventType, uiEventData) -> None:
    SetCSComunication()

    (GetParent()).UG_Avatar_TS_Confirm_Step( GetTrigger().GetID(), tcCurId, tcNextId, uiParam, byEventType, uiEventData )

def GU_Avatar_TS_Confirm_Step(self, wResultCode, tcCurId, tcNextId) -> None:
    SetCSComunication( False )

    if wResultCode >= GAME_TS_ERROR_RUN_ERROR and wResultCode <= GAME_TS_ERROR_TRIGGER_OBJECT_INVALID_FUNCFLAG:
        SetError()
        CNtlTSLog.Log( "Trigger confirm step error. Info[%d,%d,%d]. [%s]", wResultCode, tcCurId, tcNextId, TS_CODE_TRACE() )
        return
    elif wResultCode >= GAME_TS_WARNING_NOT_SATISFY_REWARD_CONDITIONS and wResultCode <= GAME_TS_WARNING_NOT_YET_PROCESSED:
        pCurCont = GetTrigger().GetGroup( NTL_TS_MAIN_GROUP_ID ).GetChildCont( tcCurId )

        if pCurCont.GetEntityType() == DBO_CONT_TYPE_ID_CONT_GACT:
            pCont = pCurCont
            pErrorCont = GetTrigger().GetGroup( NTL_TS_MAIN_GROUP_ID ).GetChildCont( pCont.GetErrorLinkID() )

            if pErrorCont:
                uiParam = [ 0xffffffff , 0xffffffff , 0xffffffff , 0xffffffff ]

                UG_Avatar_TS_Confirm_Step( tcCurId, pErrorCont.GetID(), uiParam, GetEventType(), GetEventData() )
                return
            else:
                SetError()
                CNtlTSLog.Log( "Trigger confirm step error. Info[%d,%d,%d]. [%s]", wResultCode, tcCurId, tcNextId, TS_CODE_TRACE() )
                return
        else:
            return
    elif RESULT_SUCCESS != wResultCode:
        SetError()
        CNtlTSLog.Log( "Wrong result code. Info[%d,%d,%d]. [%s]", wResultCode, tcCurId, tcNextId, TS_CODE_TRACE() )
        return

    pCurCont = GetTrigger().GetGroup( NTL_TS_MAIN_GROUP_ID ).GetChildCont( tcCurId )
    pNextCont = GetTrigger().GetGroup( NTL_TS_MAIN_GROUP_ID ).GetChildCont( tcNextId )

    if 0 == pCurCont:
        SetError()
        CNtlTSLog.Log( "Can not progress the trigger. Info[%d,%d]. [%s]", GetTrigger().GetID(), pCurCont, TS_CODE_TRACE() )
        return

    # 현재 컨테이너 실행
    sParam: "sCTRUN_PARAM" = None
    sParam.SetControl( self )
    sParam.SetAgency( GetParent() )

    tsResult = 0

    match pCurCont.GetEntityType():
        case DBO_CONT_TYPE_ID_CONT_GCOND:
            pass  # TODO(snake): port the rest of this
            # 선 검사를 하므로 이곳에서 트리거를 Run 할 필요 없음
        break
        case DBO_CONT_TYPE_ID_CONT_GACT:
            # 에러 상태로 분기시에는 액션을 실행하지 않는다
            if pNextCont.GetID() != (pCurCont).GetErrorLinkID():
                tsResult = GetTrigger().RunTarget( NTL_TS_MAIN_GROUP_ID, pCurCont.GetID(), GetParent().GetRecv(), sParam )
        break
        case DBO_CONT_TYPE_ID_CONT_USERSEL:
            pass  # TODO(snake): port the rest of this
            # 실행 시킬 엔티티가 존재하지 않음
        break
        case DBO_CONT_TYPE_ID_CONT_REWARD:
            pass  # TODO(snake): port the rest of this
            # 선 검사를 하므로 이곳에서 트리거를 Run 할 필요 없음
        break
        case DBO_CONT_TYPE_ID_CONT_START:
            pass  # TODO(snake): port the rest of this
            # 선 검사를 하므로 이곳에서 트리거를 Run 할 필요 없음
        break
        case DBO_CONT_TYPE_ID_CONT_END:
            # 실행 시킬 엔티티가 존재하지 않음

            # 종료 처리를 수행한다
            SetExitState()
        break
        case DBO_CONT_TYPE_ID_CONT_NARRATION:
            pass  # TODO(snake): port the rest of this
            # 실행 시킬 엔티티가 존재하지 않음
        break
        case DBO_CONT_TYPE_ID_CONT_PROPOSAL:
            pass  # TODO(snake): port the rest of this
            # 실행 시킬 엔티티가 존재하지 않음
        break

        case DBO_CONT_TYPE_ID_CONT_SWITCH:
            pass  # TODO(snake): port the rest of this
            # 실행 시킬 엔티티가 존재하지 않음
        break

        case DBO_CONT_TYPE_ID_CONT_UNIFIED_NARRATION:
            pass  # TODO(snake): port the rest of this
            # 실행 시킬 엔티티가 존재하지 않음
        break

    if tsResult & NTL_TSRESULT_TYPE_ERROR:
        SetError()
        CNtlTSLog.Log( "The trigger running error. Info[%d,%d]. [%s]", GetTrigger().GetID(), tsResult, TS_CODE_TRACE() )
        return

    # 다음 컨테이너로 TSP를 이동한다
    MoveTSP( pCurCont, pNextCont, False )

def GU_TS_Update_State(self, byType, wTSState, uiParam) -> None:
    match byType:
        case eTSSTATE_TYPE_ADD:
            if wTSState & eTS_SVR_STATE_ERROR:
                SetError( True, False )
            if wTSState & eTS_SVR_STATE_FAILED:
                SetFailed( True, False )
            if wTSState & eTS_SVR_STATE_ESCORT:
                SetEscort( True, False )
            if wTSState & eTS_SVR_STATE_SVR_EVT_WORLD_RANGE:
                SetSvrEvtWorldRange( True, False )
            if wTSState & eTS_SVR_STATE_WPS_MODE:
                SetWPSMode( True, False )
            if wTSState & eTS_SVR_STATE_USER_OUT_FAILED_WPS:
                SetUserOutFailedWPS( True, False )
        break
        case eTSSTATE_TYPE_REMOVE:
            if wTSState & eTS_SVR_STATE_ERROR:
                SetError( False, False )
            if wTSState & eTS_SVR_STATE_FAILED:
                SetFailed( False, False )
            if wTSState & eTS_SVR_STATE_ESCORT:
                SetEscort( False, False )
            if wTSState & eTS_SVR_STATE_SVR_EVT_WORLD_RANGE:
                SetSvrEvtWorldRange( False, False )
            if wTSState & eTS_SVR_STATE_WPS_MODE:
                SetWPSMode( False, False )
            if wTSState & eTS_SVR_STATE_USER_OUT_FAILED_WPS:
                SetUserOutFailedWPS( False, False )
        break

    # 실패나 에러 상태이면 PC 트리거의 경우 강제 종료 상태로 이동한다
    if IsFailed() or IsError():
        SetExitState()

def UG_TS_Update_State(self, byType, wTSState, uiParam) -> None:
    (GetParent()).UG_TS_Update_State( GetTrigger().GetID(), byType, wTSState, uiParam )

def UT_ClickObject(self, uiObjId) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_CLICK_OBJECT )
    SetEventGenId( uiObjId )

    SetEventData( eEVENT_GEN_TYPE_CLICK_OBJECT, uiObjId )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_CollisionObject(self, uiObjId) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_COL_OBJECT )
    SetEventGenId( uiObjId )

    SetEventData( eEVENT_GEN_TYPE_COL_OBJECT, uiObjId )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_ClickNPC(self, uiNPCId) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_CLICK_NPC )
    SetEventGenId( uiNPCId )

    SetEventData( eEVENT_GEN_TYPE_CLICK_NPC, uiNPCId )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_ItemUse(self, uiItemIdx, pdefItemTargetList) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_ITEM_USE )
    SetEventGenId( uiItemIdx )
    SetEventGenItemTargetInfo( pdefItemTargetList )

    SetEventData( eEVENT_GEN_TYPE_ITEM_USE, uiItemIdx )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_ItemGet(self, uiItemIdx) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_ITEM_GET )
    SetEventGenId( uiItemIdx )

    SetEventData( eEVENT_GEN_TYPE_ITEM_GET, uiItemIdx )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_ItemEquip(self, uiItemIdx) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_ITEM_EQUIP )
    SetEventGenId( uiItemIdx )

    SetEventData( eEVENT_GEN_TYPE_ITEM_EQUIP, uiItemIdx )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_ScoutUse(self, uiItemIdx, pTargetInfo) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_SCOUT_USE )
    SetEventGenId( uiItemIdx )
    SetEventGenScouterUseTargetInfo( pTargetInfo )

    SetEventData( eEVENT_GEN_TYPE_SCOUT_USE, uiItemIdx )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_RcvSvrEvt(self, uiEvtID) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_RCV_SVR_EVT )
    SetEventGenId( uiEvtID )

    SetEventData( eEVENT_GEN_TYPE_RCV_SVR_EVT, uiEvtID )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_SkillUse(self, uiSkillIdx, psSkillUseInfo) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_SKILL_USE )
    SetEventGenId( uiSkillIdx )
    SetEventGenSkillUseInfo( psSkillUseInfo )

    SetEventData( eEVENT_GEN_TYPE_SKILL_USE, uiSkillIdx )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_ColRgn(self, pColRgnData) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_COL_REGION )
    SetEventGenColRgnInfo( pColRgnData )

    SetEventData( eEVENT_GEN_TYPE_COL_REGION, 0xffffffff )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_RB(self, uiWorldIdx, pRBData) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_RB )
    SetEventGenId( uiWorldIdx )
    SetEventGenRBData( pRBData )

    SetEventData( eEVENT_GEN_TYPE_RB, 0xffffffff )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_ClickMob(self, uiMobGroupID, pTargetInfo) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_CLICK_MOB )
    SetEventGenId( uiMobGroupID )
    SetEventGenMobTargetData( pTargetInfo )

    SetEventData( eEVENT_GEN_TYPE_CLICK_MOB, pTargetInfo.hTarget )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_BindStone(self) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_BIND_STONE )

    SetEventData( eEVENT_GEN_TYPE_BIND_STONE, 0xffffffff )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_SearchQuest(self) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_SEARCH_QUEST )

    SetEventData( eEVENT_GEN_TYPE_SEARCH_QUEST, 0xffffffff )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_ItemUpgrade(self) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_ITEM_UPGRADE )

    SetEventData( eEVENT_GEN_TYPE_ITEM_UPGRADE, 0xffffffff )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_Teleport(self) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_TELEPORT )

    SetEventData( eEVENT_GEN_TYPE_TELEPORT, 0xffffffff )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_Budokai(self) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_BUDOKAI )

    SetEventData( eEVENT_GEN_TYPE_BUDOKAI, 0xffffffff )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_SlotMachine(self) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_SLOTMACHINE )

    SetEventData( eEVENT_GEN_TYPE_SLOTMACHINE, 0xffffffff )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_HoipoiMix(self) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_HOIPOIMIX )

    SetEventData( eEVENT_GEN_TYPE_HOIPOIMIX, 0xffffffff )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_PrivateShop(self) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_PRIVATESHOP )

    SetEventData( eEVENT_GEN_TYPE_PRIVATESHOP, 0xffffffff )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_FreeBattle(self) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_FREEBATTLE )

    SetEventData( eEVENT_GEN_TYPE_FREEBATTLE, 0xffffffff )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_ItemIdentity(self) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_ITEMIDENTITY )

    SetEventData( eEVENT_GEN_TYPE_ITEMIDENTITY, 0xffffffff )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_UseMail(self) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_USEMAIL )

    SetEventData( eEVENT_GEN_TYPE_USEMAIL, 0xffffffff )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_Party(self) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType( eEVENT_GEN_TYPE_PARTY )

    SetEventData( eEVENT_GEN_TYPE_PARTY, 0xffffffff )

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_ClickSideIcon(self) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType(eEVENT_GEN_TYPE_CLICK_SIDEICON)

    SetEventData(eEVENT_GEN_TYPE_CLICK_SIDEICON, 0xffffffff)

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_LevelCheck(self) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType(eEVENT_GEN_TYPE_LEVELCHECK)

    SetEventData(eEVENT_GEN_TYPE_LEVELCHECK, 0xffffffff)

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_Quest(self) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType(eEVENT_GEN_TYPE_QUEST)

    SetEventData(eEVENT_GEN_TYPE_QUEST, 0xffffffff)

    UpdateTSStep()

    ClearAllEventGenInfo()

def UT_DialogOpen(self, uiDialogOpenType) -> None:
    if IsError():
        return
    if IsFailed():
        return
    if IsCSComunication():
        return
    if IsClientWait():
        return
    if IsSvrComAfterClientWait():
        return

    SetEventGenType(eEVENT_GEN_TYPE_DIALOGOPEN)

    SetEventGenId(uiDialogOpenType)

    SetEventData(eEVENT_GEN_TYPE_DIALOGOPEN, uiDialogOpenType)

    UpdateTSStep()

    ClearAllEventGenInfo()

def TU_ShowProposalDialog(self, sKey, pCont, pContRwd) -> None:
    sKey.byTSType = TS_TYPE_PC_TRIGGER_CS

    SetClientWait()

    (GetParent()).TU_ShowProposalDialog( sKey, pCont, pContRwd )

def UT_ShowProposalDialog(self, sKey, bAccept) -> None:
    SetClientWait( False )

    if 0 == m_pCurTSP or m_pCurTSP.GetID() != sKey.tcID:
        return

    pCont = GetTrigger().GetGroup( sKey.tgID ).GetChildCont( sKey.tcID )
    if 0 == pCont or pCont.GetEntityType() != DBO_CONT_TYPE_ID_CONT_PROPOSAL:
        CNtlTSLog.Log( "Wrong container. Info[%s]. [%s]", pCont ? pCont.GetClassName() : "NULL", TS_CODE_TRACE() )
        SetError()
        return

    tcNextID = bAccept ? (pCont).GetOkLink() : (pCont).GetCancelLink()

    pNextCont = GetTrigger().GetGroup( sKey.tgID ).GetChildCont( tcNextID )
    if 0 == pNextCont:
        CNtlTSLog.Log( "Must have the next container. Info[%d,%d,%d,%d]. [%s]", sKey.tID, sKey.tgID, sKey.tcID, tcNextID, TS_CODE_TRACE() )
        SetError()
        return

    uiParam = [ 0xffffffff , 0xffffffff , 0xffffffff , 0xffffffff ]

    UG_Avatar_TS_Confirm_Step( sKey.tcID, tcNextID, uiParam, GetEventType(), GetEventData() )

def TU_ShowRewardDialog(self, sKey, pCont) -> None:
    sKey.byTSType = TS_TYPE_PC_TRIGGER_CS

    SetClientWait()

    (GetParent()).TU_ShowRewardDialog( sKey, self, pCont )

def UT_ShowRewardDialog(self, sKey, nSelRwdIdx, bCancel) -> None:
    SetClientWait( False )

    if 0 == m_pCurTSP or m_pCurTSP.GetID() != sKey.tcID:
        return

    pCont = GetTrigger().GetGroup( sKey.tgID ).GetChildCont( sKey.tcID )
    if 0 == pCont or pCont.GetEntityType() != DBO_CONT_TYPE_ID_CONT_REWARD:
        CNtlTSLog.Log( "Wrong container. Info[%s]. [%s]", pCont ? pCont.GetClassName() : "NULL", TS_CODE_TRACE() )
        SetError()
        return

    if bCancel:
        pCancCont = GetTrigger().GetGroup( sKey.tgID ).GetChildCont( (pCont).GetCancelLinkID() )
        if pCancCont:
            uiParam = [ 0xffffffff , 0xffffffff , 0xffffffff , 0xffffffff ]

            UG_Avatar_TS_Confirm_Step( m_pCurTSP.GetID(), pCancCont.GetID(), uiParam, GetEventType(), GetEventData() )
    else:
        pNextCont = GetTrigger().GetGroup( sKey.tgID ).GetChildCont( (pCont).GetNextLinkID() )
        if 0 == pNextCont:
            CNtlTSLog.Log( "Must have the next container. Info[%d,%d,%d,%d]. [%s]", sKey.tID, sKey.tgID, sKey.tcID, (m_pCurTSP).GetNextLinkID(), TS_CODE_TRACE() )
            SetError()
            return

        uiParam = [ nSelRwdIdx , 0xffffffff , 0xffffffff , 0xffffffff ]

        UG_Avatar_TS_Confirm_Step( m_pCurTSP.GetID(), pNextCont.GetID(), uiParam, GetEventType(), GetEventData() )

def TU_ShowUserSelectionDialog(self, sKey, pCont) -> None:
    sKey.byTSType = TS_TYPE_PC_TRIGGER_CS

    SetClientWait()

    (GetParent()).TU_ShowUserSelectionDialog( sKey, self, pCont )

def UT_ShowUserSelectionDialog(self, sKey, tcSelId, bCancel) -> None:
    SetClientWait( False )

    if 0 == m_pCurTSP or m_pCurTSP.GetID() != sKey.tcID:
        return

    pCont = GetTrigger().GetGroup( sKey.tgID ).GetChildCont( sKey.tcID )
    if 0 == pCont or pCont.GetEntityType() != DBO_CONT_TYPE_ID_CONT_USERSEL:
        CNtlTSLog.Log( "Wrong container. Info[%s]. [%s]", pCont ? pCont.GetClassName() : "NULL", TS_CODE_TRACE() )
        SetError()
        return

    if bCancel:
        pNextCont = GetTrigger().GetGroup( sKey.tgID ).GetChildCont( (pCont).GetCancelLink() )
        if None == pNextCont:
            CNtlTSLog.Log( "Must have the next container. Info[%d,%d,%d,%d]. [%s]", sKey.tID, sKey.tgID, sKey.tcID, tcSelId, TS_CODE_TRACE() )
            SetError()
            return

        uiParam = [ 0xffffffff , 0xffffffff , 0xffffffff , 0xffffffff ]

        UG_Avatar_TS_Confirm_Step( sKey.tcID, pNextCont.GetID(), uiParam, GetEventType(), GetEventData() )
    elif (m_pCurTSP).IsNextLink( tcSelId ):
        pNextCont = GetTrigger().GetGroup( sKey.tgID ).GetChildCont( tcSelId )
        if 0 == pNextCont:
            CNtlTSLog.Log( "Must have the next container. Info[%d,%d,%d,%d]. [%s]", sKey.tID, sKey.tgID, sKey.tcID, tcSelId, TS_CODE_TRACE() )
            SetError()
            return

        uiParam = [ 0xffffffff , 0xffffffff , 0xffffffff , 0xffffffff ]

        UG_Avatar_TS_Confirm_Step( sKey.tcID, tcSelId, uiParam, GetEventType(), GetEventData() )
    else:
        CNtlTSLog.Log( "Must have the next container. Info[%d,%d,%d,%d]. [%s]", sKey.tID, sKey.tgID, sKey.tcID, tcSelId, TS_CODE_TRACE() )
        SetError()

def TU_ShowNarrationDialog(self, sKey, pCont) -> None:
    sKey.byTSType = TS_TYPE_PC_TRIGGER_CS

    SetClientWait()

    (GetParent()).TU_ShowNarrationDialog( sKey, pCont )

def UT_ShowNarrationDialog(self, sKey, bCancel) -> None:
    SetClientWait( False )

    if 0 == m_pCurTSP or m_pCurTSP.GetID() != sKey.tcID:
        return

    pCont = GetTrigger().GetGroup( sKey.tgID ).GetChildCont( sKey.tcID )
    if 0 == pCont or pCont.GetEntityType() != DBO_CONT_TYPE_ID_CONT_NARRATION:
        CNtlTSLog.Log( "Wrong container. Info[%s]. [%s]", pCont ? pCont.GetClassName() : "NULL", TS_CODE_TRACE() )
        SetError()
        return

    tcNextID = bCancel ? (pCont).GetCancelLink() : (pCont).GetOkLink()

    pNextCont = GetTrigger().GetGroup( sKey.tgID ).GetChildCont( tcNextID )
    if 0 == pNextCont:
        CNtlTSLog.Log( "Must have the next container. Info[%d,%d,%d,%d]. [%s]", sKey.tID, sKey.tgID, sKey.tcID, tcNextID, TS_CODE_TRACE() )
        SetError()
        return

    uiParam = [ 0xffffffff , 0xffffffff , 0xffffffff , 0xffffffff ]

    UG_Avatar_TS_Confirm_Step( sKey.tcID, tcNextID, uiParam, GetEventType(), GetEventData() )

def TU_ShowUnifiedNarrationDialog(self, sKey, pCont) -> None:
    sKey.byTSType = TS_TYPE_PC_TRIGGER_CS

    SetClientWait()

    (GetParent()).TU_ShowUnifiedNarrationDialog( sKey, pCont )

def UT_ShowUnifiedNarrationDialog(self, sKey, bCancel) -> None:
    SetClientWait( False )

    if 0 == m_pCurTSP or m_pCurTSP.GetID() != sKey.tcID:
        return

    pCont = GetTrigger().GetGroup( sKey.tgID ).GetChildCont( sKey.tcID )
    if 0 == pCont or pCont.GetEntityType() != DBO_CONT_TYPE_ID_CONT_UNIFIED_NARRATION:
        CNtlTSLog.Log( "Wrong container. Info[%s]. [%s]", pCont ? pCont.GetClassName() : "NULL", TS_CODE_TRACE() )
        SetError()
        return

    tcNextID = bCancel ? (pCont).GetCancelLink() : (pCont).GetOkLink()

    pNextCont = GetTrigger().GetGroup( sKey.tgID ).GetChildCont( tcNextID )
    if 0 == pNextCont:
        CNtlTSLog.Log( "Must have the next container. Info[%d,%d,%d,%d]. [%s]", sKey.tID, sKey.tgID, sKey.tcID, tcNextID, TS_CODE_TRACE() )
        SetError()
        return

    uiParam = [ 0xffffffff , 0xffffffff , 0xffffffff , 0xffffffff ]

    UG_Avatar_TS_Confirm_Step( sKey.tcID, tcNextID, uiParam, GetEventType(), GetEventData() )

def TG_Avatar_TS_ExceptTimerStartNfy(self, sKey, pAct) -> None:
    sKey.byTSType = TS_TYPE_PC_TRIGGER_CS

    AttachExceptionTimer( sKey.tcID, sKey.taID, GetCurTime(), pAct.GetTime() )

def TG_Avatar_TS_ExceptTimerEndNfy(self, sKey, pAct) -> None:
    sKey.byTSType = TS_TYPE_PC_TRIGGER_CS

    DetachExceptionTimer( pAct.GetTCId(), pAct.GetTAId() )

def TU_ShowNPCConv(self, sKey, pAct) -> None:
    sKey.byTSType = TS_TYPE_PC_TRIGGER_CS

    SYNC_WITH_MIDDLE_BEGIN( sKey.tgID, sKey.tcID, sKey.taID )

    SetSvrComAfterClientWait( True )

    (GetParent()).TU_ShowNPCConv( sKey, pAct )

def UT_ShowNPCConv(self, sKey) -> None:
    SYNC_WITH_MIDDLE_END( sKey.tgID, sKey.tcID, sKey.taID )

    SetSvrComAfterClientWait( False )

def TU_CameraDirection(self, sKey, pAct) -> None:
    sKey.byTSType = TS_TYPE_PC_TRIGGER_CS

    SYNC_WITH_MIDDLE_BEGIN( sKey.tgID, sKey.tcID, sKey.taID )

    (GetParent()).TU_CameraDirection( sKey, pAct )

def UT_CameraDirection(self, sKey) -> None:
    SYNC_WITH_MIDDLE_END( sKey.tgID, sKey.tcID, sKey.taID )

def TG_WaitTSNfy(self, sKey, pAct) -> None:
    sKey.byTSType = TS_TYPE_PC_TRIGGER_CS

    StartTimeWait( pAct.GetWaitTime() )

def TG_InSSMNfy(self, sKey, pAct) -> None:
    sKey.byTSType = TS_TYPE_PC_TRIGGER_CS

    SetSSM( pAct.GetSSMId(), pAct.GetValue() )

def TG_TSStateNfy(self, sKey, pAct) -> None:
    sKey.byTSType = TS_TYPE_PC_TRIGGER_CS

    match pAct.GetType():
        case eTSSTATE_TYPE_ADD:
            if pAct.GetTSState() & eTS_SVR_STATE_FAILED:
                SetFailed()
        break
        case eTSSTATE_TYPE_REMOVE:
            if pAct.GetTSState() & eTS_SVR_STATE_FAILED:
                SetFailed( False )
        break

def TU_ShowObjConv(self, sKey, pAct) -> None:
    sKey.byTSType = TS_TYPE_PC_TRIGGER_CS

    SYNC_WITH_MIDDLE_BEGIN( sKey.tgID, sKey.tcID, sKey.taID )

    SetSvrComAfterClientWait( True )

    (GetParent()).TU_ShowObjConv( sKey, pAct )

def UT_ShowObjConv(self, sKey) -> None:
    SYNC_WITH_MIDDLE_END( sKey.tgID, sKey.tcID, sKey.taID )

    SetSvrComAfterClientWait( False )

def TU_Hint(self, sKey, pAct) -> None:
    sKey.byTSType = TS_TYPE_PC_TRIGGER_CS

    SYNC_WITH_MIDDLE_BEGIN( sKey.tgID, sKey.tcID, sKey.taID )

    (GetParent()).TU_Hint( sKey, pAct )

def UT_Hint(self, sKey) -> None:
    SYNC_WITH_MIDDLE_END( sKey.tgID, sKey.tcID, sKey.taID )

def TU_Open_Window(self, sKey, pAct) -> None:
    sKey.byTSType = TS_TYPE_PC_TRIGGER_CS

    SYNC_WITH_MIDDLE_BEGIN( sKey.tgID, sKey.tcID, sKey.taID )

    (GetParent()).TU_Open_Window( sKey, pAct )

def UT_Open_Window(self, sKey) -> None:
    SYNC_WITH_MIDDLE_END( sKey.tgID, sKey.tcID, sKey.taID )

def TU_PC_ConvNfy(self, sKey, pAct) -> None:
    sKey.byTSType = TS_TYPE_PC_TRIGGER_CS

    (GetParent()).TU_PC_ConvNfy( sKey, pAct )


def TU_TelMudosa(self, sKey, pAct) -> None:
    sKey.byTSType = TS_TYPE_PC_TRIGGER_CS

    SYNC_WITH_MIDDLE_BEGIN( sKey.tgID, sKey.tcID, sKey.taID )

    (GetParent()).TU_TelMudosa( sKey, pAct )

def UT_TelMudosa(self, sKey, byMudosaIndex, bCancel) -> None:
    SYNC_WITH_MIDDLE_END( sKey.tgID, sKey.tcID, sKey.taID )

    if not bCancel:
        API_GetSLPacketGenerator().SendBudokaiMudosaTeleport( byMudosaIndex )
