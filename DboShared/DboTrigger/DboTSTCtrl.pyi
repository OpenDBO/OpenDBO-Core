# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSTCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSTCtrl.h` (536 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSTCTRL_H_  (preprocessor? i barely know her)
_DBO_TSTCTRL_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


CDboTSTAgency = object  # forward declaration (python: "what is a forward declaration")
CDboTSActETimerS = object  # forward declaration (python: "what is a forward declaration")


#
# Trigger controller
# Is responsible to process the data and that the operation routine of the trigger


MAKE_EXCEPTION_TIMER_KEY = lambda  tcId, taId : (((((tcId) & 0xff)) | ((((taId) & 0xff))) << 8))
GET_TC_ID = lambda  EKey : (((EKey) & 0xff))
GET_TA_ID = lambda  EKey : (((EKey) >> 8))


class CDboTSTCtrl(CNtlTSController):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)
    deqdef_PARAMETER = list
    hashdef_ENTITY_LIST = dict

    @dataclass  # was a struct
    class sEXCEPTION_TIMER:
        def __init__(self):
            tcId = NTL_TS_TC_ID_INVALID
            taId = NTL_TS_TA_ID_INVALID

            uiCurTime = 0
            uiRemainTime = 0

            pActExceptTimer = 0

        self.tcId: "NTL_TS_TC_ID" = None
        self.taId: "NTL_TS_TA_ID" = None

        self.uiCurTime: "int" = None
        self.uiRemainTime: "int" = None

        self.pActExceptTimer: "CDboTSActETimerS" = None
    mapdef_EXCEPT_TIMER_SLOT = dict

    @dataclass  # was a struct
    class sGROPU_UPDATE_INFO:
        self.pCurGroup: "CNtlTSGroup" = None
        self.pCurCont: "CNtlTSCont" = None
        self.nActionRef: "int" = None
    mapdef_GROUP_UPDATE_INFO = dict

    @dataclass  # was a struct
    class sCONT_SYNC_QUEUE:
        self.defContSyncQueue: "hashdef_ENTITY_LIST" = None  # 동기화 컨테이너 액션 리스트

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pParent: "CDboTSTAgency" = None  # 부모 ( Agency )

    self.m_uiCurState: "int" = None  # 트리거 시스템의 현재 상태
    self.m_pCurTSP: "CNtlTSCont" = None  # 현재 진행중인 TSP
    self.m_defExceptTimerSlot: "mapdef_EXCEPT_TIMER_SLOT" = None  # 예외 타이머
    self.m_sSSM: "sSTORAGE_SLOT_MEMORY" = None  # 저장 슬롯 메모리
    self.m_sSyncQueue: "sCONT_SYNC_QUEUE" = None  # 동기화 컨테이너 큐

    # TSP Waiting progress
    self.m_uiTWPeriod: "int" = None
    self.m_uiTWStart: "int" = None

    # Event data
    self.m_byEventType: "char" = None
    self.m_uiEventData: "int" = None

    # Event-related temporary variables
    self.m_eEvtGenType: "eEVENT_GEN_TYPE" = None
    self.m_uiEvtGenId: "int" = None
    self.m_sScouterUseTargetInfo: "SScouterUseTargetInfo" = None
    self.m_sSkillUserInfo: "SSkillUseInfo" = None
    self.m_defItemTargetList: "vecdef_ItemTargetList" = None
    self.m_sColRgnData: "sCOL_RGN_DATA" = None
    self.m_sRBData: "SRB_DATA" = None
    self.m_sMobTargetData: "SMobTargetInfo" = None

    # Group update Related variables
    self.m_defGroupUpdateList: "mapdef_GROUP_UPDATE_INFO" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    # TS Renewal
    def Update(self) -> None: ...

    # Check whether you can proceed with the trigger
    def CanProgressClickObject(self, uiObjId) -> "bool": ...
    def CanProgressCollisionObject(self, uiObjId) -> "bool": ...
    def CanProgressClickNPC(self, uiNPCId) -> "bool": ...
    def CanProgressItemUse(self, uiItemIdx, pdefItemTargetList) -> "bool": ...
    def CanProgressItemGet(self, uiItemIdx) -> "bool": ...
    def CanProgressItemEquip(self, uiItemIdx) -> "bool": ...
    def CanProgressScoutUse(self, uiItemIdx, pTargetInfo) -> "bool": ...
    def CanProgressRcvSvrEvt(self, uiEvtID) -> "bool": ...
    def CanProgressSkillUse(self, uiSkillIdx, psSkillUseInfo) -> "bool": ...
    def CanProgressColRgn(self, pColRgnData) -> "bool": ...
    def CanProgressRB(self, uiRBTblIdx, psRBData) -> "bool": ...
    def CanProgressClickMob(self, uiMobGroupID, pMobTargetData) -> "bool": ...
    def CanProgressBindStone(self) -> "bool": ...
    def CanProgressSearchQuest(self) -> "bool": ...
    def CanProgressItemUpgrade(self) -> "bool": ...
    def CanProgressTeleport(self) -> "bool": ...
    def CanProgressBudokai(self) -> "bool": ...
    def CanProgressSlotMachine(self) -> "bool": ...
    def CanProgressHoipoiMix(self) -> "bool": ...
    def CanProgressPrivateShop(self) -> "bool": ...
    def CanProgressFreeBattle(self) -> "bool": ...
    def CanProgressItemIdentity(self) -> "bool": ...
    def CanProgressUseMail(self) -> "bool": ...
    def CanProgressParty(self) -> "bool": ...

    def CanProgressFLink(self) -> "bool": ...
    def CanProgressClickSideIcon(self) -> "bool": ...
    def CanProgressLevelCheck(self) -> "bool": ...
    def CanProgressQuest(self) -> "bool": ...
    def CanProgressDialogOpen(self, uiDialogOpenType=0xffffffff) -> "bool": ...


    # Parents ( Agency )
    def GetParent(self) -> "CDboTSTAgency": ...
    def SetParent(self, pParent) -> None: ...

    def GetCurTSP(self) -> "CNtlTSCont": ...

    # Current state of the trigger system
    def GetCurState(self) -> "int": ...
    def SetCurState(self, uiState) -> None: ...

    def IsError(self) -> "bool": ...  # TS 에러
    def IsFailed(self) -> "bool": ...  # TS 진행 실패 ( 게임적인 실패 )
    def IsCleared(self) -> "bool": ...  # 퀘스트 클리어 상태
    def IsCSComunication(self) -> "bool": ...  # 클라이언트와 서버의 통신중
    def IsClientWait(self) -> "bool": ...  # 클라이언트와 통신중
    def IsSvrWait(self) -> "bool": ...  # 서버와 통신중
    def IsExitState(self) -> "bool": ...  # 종료 상태
    def IsUIProgress(self) -> "bool": ...  # UI 쪽에 진행 상태를 알려주기 위한 플래그
    def IsSvrComAfterClientWait(self) -> "bool": ...  # 서버와 통신후 클라이언트 진행 대기
    def IsEscort(self) -> "bool": ...  # 호위
    def IsSvrEvtWorldRange(self) -> "bool": ...  # 서버이벤트(몹킬...)의 적용 대상이 월드 ( 이 플래그가 켜져 있지 않으면 파티 기준으로 처리됨 )
    def IsWPSMode(self) -> "bool": ...  # World play script 액션이 동작중
    def IsUserOutFailedWPS(self) -> "bool": ...  # World play script가 동작중 유저가 로그 아웃 한 경우 Failed 처리 되어야 하는 경우를 저장하는 플래그
    def IsSuccess(self) -> "bool": ...  # Success
    def IsComplete(self) -> "bool": ...  # Complete

    def SetError(self, bOn=True, bUpdate=True) -> None: ...
    def SetFailed(self, bOn=True, bUpdate=True) -> None: ...
    def SetCleared(self, bOn=True, bUpdate=True) -> None: ...
    def SetCSComunication(self, bOn=True, bUpdate=True) -> None: ...
    def SetClientWait(self, bOn=True, bUpdate=True) -> None: ...
    def SetSvrWait(self, bOn=True, bUpdate=True) -> None: ...
    def SetExitState(self, bOn=True, bUpdate=True) -> None: ...
    def SetSvrComAfterClientWait(self, bOn=True, bUpdate=True) -> None: ...
    def SetEscort(self, bOn=True, bUpdate=True) -> None: ...
    def SetSvrEvtWorldRange(self, bOn=True, bUpdate=True) -> None: ...
    def SetWPSMode(self, bOn=True, bUpdate=True) -> None: ...
    def SetUserOutFailedWPS(self, bOn=True, bUpdate=True) -> None: ...
    def SetSuccess(self, bOn=True, bUpdate=True) -> None: ...
    def SetComplete(self, bOn=True, bUpdate=True) -> None: ...

    # Exceptions timer
    def AttachExceptionTimer(self, tcId, taId, uiCurTime, uiRemainTime) -> None: ...
    def DetachExceptionTimer(self, tcId, taId) -> None: ...
    def UpdateExceptionTimer(self) -> None: ...

    def GetTimeLimitInfo(self) -> "sEXCEPTION_TIMER": ...

    # Storage slot Memory
    def GetSSM(self, eSSMId) -> "int": ...
    def SetSSM(self, eSSMId, uiVal) -> None: ...

    # Synchronization queue container
    # Synchronization queue is a container with only the main target group
    def IsContSyncQueueEmpty(self) -> "bool": ...
    def AddContSyncQueue(self, tcId, taId) -> None: ...
    def DelContSyncQueue(self, tcId, taId) -> None: ...

    # TSP Waiting progress
    def IsTimeWait(self) -> "bool": ...
    def StartTimeWait(self, uiTime) -> None: ...

    # Event data
    def GetEventType(self) -> "char": ...
    def GetEventData(self) -> "int": ...
    def SetEventData(self, byEventType, uiEventData) -> None: ...
    def InitEventData(self) -> None: ...

    # Event-related temporary use functions
    def GetEventGenType(self) -> "eEVENT_GEN_TYPE": ...
    def SetEventGenType(self, eEvtGenType) -> None: ...

    def GetEventGenId(self) -> "int": ...
    def SetEventGenId(self, uiEvtGenId) -> None: ...

    def GetEventGenScouterUseTargetInfo(self) -> "SScouterUseTargetInfo": ...
    def SetEventGenScouterUseTargetInfo(self, psTargetInfo) -> None: ...

    def GetEventGenSkillUseInfo(self) -> "SSkillUseInfo": ...
    def SetEventGenSkillUseInfo(self, psSkillUseInfo) -> None: ...

    def GetEventGenItemTargetInfo(self) -> "vecdef_ItemTargetList": ...
    def SetEventGenItemTargetInfo(self, pdefItemTargetList) -> None: ...

    def GetEventGenColRgnInfo(self) -> "sCOL_RGN_DATA": ...
    def SetEventGenColRgnInfo(self, pColRgnData) -> None: ...

    def GetEventGenRBData(self) -> "SRB_DATA": ...
    def SetEventGenRBData(self, pRBData) -> None: ...

    def GetEventGenMobTargetData(self) -> "SMobTargetInfo": ...
    def SetEventGenMobTargetData(self, pMobTargetData) -> None: ...

    def ClearAllEventGenInfo(self) -> None: ...

    def GetCurTime(self) -> "int": ...

    def AttachUpdateExceptionGroup(self, tgId) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # Trigger step progress update
    def UpdateTSStep(self) -> None: ...

    # Exception group updates
    def IfInterestingDoExceptionGroup(self, arg1) -> "bool":
        return True
    def UpdateExceptionGroup(self) -> None: ...
    def AutoDetachedUpdateExceptionGroup(self, pAutoDetachedGroup) -> None: ...

    def BeginExceptionAction(self, sKey) -> None:
        UNREFERENCED_PARAMETER( sKey )
    def EndExceptionAction(self, sKey) -> None:
        UNREFERENCED_PARAMETER( sKey )

    def AddUpdateExceptionGroupActRef(self, tgId) -> None: ...
    def ReleaseUpdateExceptionGroupActRef(self, tgId) -> None: ...

    # Proceeding in accordance with the updated TSP waiting time
    def UpdateTimeWait(self) -> None: ...

    # TSP processing function in accordance with the trigger in progress
    def MoveTSP(self, pCurCont, pNextCont, bSave) -> None: ...

    def ChangeTSState(self, uiChangFlag) -> None:
        UNREFERENCED_PARAMETER( uiChangFlag )
        return


def GetParent(self) -> "CDboTSTAgency":
    return m_pParent

def GetCurTSP(self) -> "CNtlTSCont":
    return m_pCurTSP

def GetCurState(self) -> "int":
    return m_uiCurState

def IsError(self) -> "bool":
    return m_uiCurState & eTS_PROG_STATE_ERROR_BLOCK ? True : False

def IsFailed(self) -> "bool":
    return m_uiCurState & eTS_PROG_STATE_PROGRESS_FAILED ? True : False

def IsCleared(self) -> "bool":
    return m_uiCurState & eTS_PROG_STATE_CLEARED ? True : False

def IsCSComunication(self) -> "bool":
    return m_uiCurState & eTS_PROG_STATE_CS_COM_WAIT ? True : False

def IsClientWait(self) -> "bool":
    return m_uiCurState & eTS_PROG_STATE_CLIENT_COM_WAIT ? True : False

def IsSvrWait(self) -> "bool":
    return m_uiCurState & eTS_PROG_STATE_SVR_COM_WAIT ? True : False

def IsExitState(self) -> "bool":
    return m_uiCurState & eTS_PROG_STATE_EXIT ? True : False

def IsUIProgress(self) -> "bool":
    return m_uiCurState & eTS_PROG_STATE_UI_PROGRESS ? True : False

def IsSvrComAfterClientWait(self) -> "bool":
    return m_uiCurState & eTS_PROG_STATE_SVR_COM_AFTER_CLIENT_WAIT ? True : False

def IsEscort(self) -> "bool":
    return m_uiCurState & eTS_PROG_STATE_ESCORT ? True : False

def IsSvrEvtWorldRange(self) -> "bool":
    return m_uiCurState & eTS_PROG_STATE_SVR_EVT_WORLD_RANGE ? True : False

def IsWPSMode(self) -> "bool":
    return m_uiCurState & eTS_PROG_STATE_WPS_MODE ? True : False

def IsUserOutFailedWPS(self) -> "bool":
    return m_uiCurState & eTS_PROG_STATE_USER_OUT_FAILED_WPS ? True : False

def IsSuccess(self) -> "bool":
    return m_uiCurState & eTS_PROG_STATE_SUCCESS ? True : False

def IsComplete(self) -> "bool":
    return m_uiCurState & eTS_PROG_STATE_COMPLETE ? True : False

def SetError(self, bOn, bUpdate) -> None:
    if bOn:
        m_uiCurState |= eTS_PROG_STATE_ERROR_BLOCK
    else:
        m_uiCurState &= ~eTS_PROG_STATE_ERROR_BLOCK

    if bUpdate:
        ChangeTSState( eTS_PROG_STATE_ERROR_BLOCK )

def SetFailed(self, bOn, bUpdate) -> None:
    if bOn:
        m_uiCurState |= eTS_PROG_STATE_PROGRESS_FAILED
    else:
        m_uiCurState &= ~eTS_PROG_STATE_PROGRESS_FAILED

    if bUpdate:
        ChangeTSState( eTS_PROG_STATE_PROGRESS_FAILED )

def SetCleared(self, bOn, bUpdate) -> None:
    if bOn:
        m_uiCurState |= eTS_PROG_STATE_CLEARED
        m_uiCurState &= ~eTS_PROG_STATE_UI_PROGRESS
    else:
        m_uiCurState &= ~eTS_PROG_STATE_CLEARED
        m_uiCurState |= eTS_PROG_STATE_UI_PROGRESS

    if bUpdate:
        ChangeTSState( eTS_PROG_STATE_CLEARED )

def SetCSComunication(self, bOn, bUpdate) -> None:
    if bOn:
        m_uiCurState |= eTS_PROG_STATE_CS_COM_WAIT
    else:
        m_uiCurState &= ~eTS_PROG_STATE_CS_COM_WAIT

    if bUpdate:
        ChangeTSState( eTS_PROG_STATE_CS_COM_WAIT )

def SetClientWait(self, bOn, bUpdate) -> None:
    if bOn:
        m_uiCurState |= eTS_PROG_STATE_CLIENT_COM_WAIT
    else:
        m_uiCurState &= ~eTS_PROG_STATE_CLIENT_COM_WAIT

    if bUpdate:
        ChangeTSState( eTS_PROG_STATE_CLIENT_COM_WAIT )

def SetSvrWait(self, bOn, bUpdate) -> None:
    if bOn:
        m_uiCurState |= eTS_PROG_STATE_SVR_COM_WAIT
    else:
        m_uiCurState &= ~eTS_PROG_STATE_SVR_COM_WAIT

    if bUpdate:
        ChangeTSState( eTS_PROG_STATE_SVR_COM_WAIT )

def SetExitState(self, bOn, bUpdate) -> None:
    if bOn:
        m_uiCurState |= eTS_PROG_STATE_EXIT
    else:
        m_uiCurState &= ~eTS_PROG_STATE_EXIT

    if bUpdate:
        ChangeTSState( eTS_PROG_STATE_EXIT )

def SetSvrComAfterClientWait(self, bOn, bUpdate) -> None:
    if bOn:
        m_uiCurState |= eTS_PROG_STATE_SVR_COM_AFTER_CLIENT_WAIT
    else:
        m_uiCurState &= ~eTS_PROG_STATE_SVR_COM_AFTER_CLIENT_WAIT

    if bUpdate:
        ChangeTSState( eTS_PROG_STATE_SVR_COM_AFTER_CLIENT_WAIT )

def SetEscort(self, bOn, bUpdate) -> None:
    if bOn:
        m_uiCurState |= eTS_PROG_STATE_ESCORT
    else:
        m_uiCurState &= ~eTS_PROG_STATE_ESCORT

    if bUpdate:
        ChangeTSState( eTS_PROG_STATE_ESCORT )

def SetSvrEvtWorldRange(self, bOn, bUpdate) -> None:
    if bOn:
        m_uiCurState |= eTS_PROG_STATE_SVR_EVT_WORLD_RANGE
    else:
        m_uiCurState &= ~eTS_PROG_STATE_SVR_EVT_WORLD_RANGE

    if bUpdate:
        ChangeTSState( eTS_PROG_STATE_SVR_EVT_WORLD_RANGE )

def SetWPSMode(self, bOn, bUpdate) -> None:
    if bOn:
        m_uiCurState |= eTS_PROG_STATE_WPS_MODE
    else:
        m_uiCurState &= ~eTS_PROG_STATE_WPS_MODE

    if bUpdate:
        ChangeTSState( eTS_PROG_STATE_WPS_MODE )

def SetUserOutFailedWPS(self, bOn, bUpdate) -> None:
    if bOn:
        m_uiCurState |= eTS_PROG_STATE_USER_OUT_FAILED_WPS
    else:
        m_uiCurState &= ~eTS_PROG_STATE_USER_OUT_FAILED_WPS

    if bUpdate:
        ChangeTSState( eTS_PROG_STATE_USER_OUT_FAILED_WPS )

def SetSuccess(self, bOn, bUpdate) -> None:
    if bOn:
        m_uiCurState |= eTS_PROG_STATE_SUCCESS
    else:
        m_uiCurState &= ~eTS_PROG_STATE_SUCCESS

    if bUpdate:
        ChangeTSState( eTS_PROG_STATE_SUCCESS )

def SetComplete(self, bOn, bUpdate) -> None:
    if bOn:
        m_uiCurState |= eTS_PROG_STATE_COMPLETE
    else:
        m_uiCurState &= ~eTS_PROG_STATE_COMPLETE

    if bUpdate:
        ChangeTSState( eTS_PROG_STATE_COMPLETE )

def GetSSM(self, eSSMId) -> "int":
    if eSSMId < eSSM_ID_0 or eSSMId >= eSSM_ID_MAX:
        return 0xffffffff
    return m_sSSM.auiSSM[eSSMId]

def IsContSyncQueueEmpty(self) -> "bool":
    return m_sSyncQueue.defContSyncQueue.empty()

def IsTimeWait(self) -> "bool":
    return m_uiTWPeriod ? True : False

def GetEventGenType(self) -> "eEVENT_GEN_TYPE":
    return m_eEvtGenType

def GetEventGenId(self) -> "int":
    return m_uiEvtGenId

def GetEventGenScouterUseTargetInfo(self) -> "SScouterUseTargetInfo":
    return m_sScouterUseTargetInfo

def GetEventGenSkillUseInfo(self) -> "SSkillUseInfo":
    return m_sSkillUserInfo

def GetEventGenItemTargetInfo(self) -> "vecdef_ItemTargetList":
    return m_defItemTargetList

def GetEventGenColRgnInfo(self) -> "sCOL_RGN_DATA":
    return m_sColRgnData


def GetEventGenRBData(self) -> "SRB_DATA":
    return m_sRBData


def GetEventGenMobTargetData(self) -> "SMobTargetInfo":
    return m_sMobTargetData


# #endif
