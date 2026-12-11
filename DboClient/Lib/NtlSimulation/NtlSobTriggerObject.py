# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobTriggerObject.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobTriggerObject.cpp` (507 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobTriggerObject import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# Sound
from NtlSoundManager import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from ObjectTable import *  # noqa: F403 (it is fine)
from NtlSobTriggerObjectAttr import *  # noqa: F403 (it is fine)
from NtlSobTriggerObjectProxy import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobAttr import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from DboTSCQAgency import *  # noqa: F403 (it is fine)
from DboTSCTAgency import *  # noqa: F403 (it is fine)


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self, arg1):
        m_fTime = 0.0
        m_byQuestMark = EQuestMarkNone
        m_bActiveQuestMark = True
        m_tID = NTL_TS_T_ID_INVALID

        m_byStateType = INVALID_TOBJECT_STATE_TYPE
        m_sCurState.byMainState = TOBJECT_STATE_NONE
        m_sCurState.bySubState = 0

        m_sPreState = m_sCurState

        SetFlags(SLFLAG_ADD_UPDATE | SLFLAG_TARGET_NEAR_APPROACH | SLFLAG_TARGET_SELECT_GUI_UPDATE)
        SetActorFlags(SLFLAG_ACTOR_HAVE_LIFE)


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION("CNtlSobTriggerObject::Create")

    # proxy 설정
    m_pSobProxy = NTL_NEW CNtlSobTriggerObjectProxy
    m_pSobProxy.Create(0)
    m_pSobProxy.SetSobObj(self)

    if not CNtlSobActor.Create():
        NTL_RETURN(False)

    # class name 설정.
    SetClassName(SLCLASS_NAME_TRIGGER_OBJECT)

    NTL_RETURN(True)

def Destroy(self, arg1) -> None:
    NTL_FUNCTION("CNtlSobTriggerObject::Destroy")

    CNtlSobActor.Destroy()

    NTL_RETURNVOID()

def CreateFSM(self) -> "CNtlFSMLayer":
    return None

def CreateSobInfluence(self) -> "CNtlSobInfluence":
    return None

def Update(self, fElapsed) -> None:
    QeustMarkCheck(fElapsed)

    CNtlSobActor.Update(fElapsed)

def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CNtlSobTriggerObject::HandleEvents")

    if pMsg.Id == g_EventSobCreate:
        pSobCreate = SNtlEventSobTriggerObjectCreate(pMsg.pData)

        # trigger object attribute events.

        GetSobAttr().HandleEvents(pMsg)

        # 초기 Trigger object의 상태를 설정한다
        InitState()

        # proxy setting
        GetSobProxy().HandleEvents(pMsg)

        # 좌표와 방향 세팅.
        RwV3dAssignMacro(m_vPos, pSobCreate.vLoc)
        vDir = GetSobProxy().GetDirection()
        RwV3dAssignMacro(m_vDirection, vDir)

        pTriggerObjectAttr = CNtlSobTriggerObjectAttr( GetSobAttr() )
        if pTriggerObjectAttr.IsHaveOperating():
            SetFlags( GetFlags() | SLFLAG_TARGET_TRIGGER_OPERATION)

    elif pMsg.Id == g_EventSobDelete:
        pass  # TODO(snake): port the rest of this

    elif pMsg.Id == g_EventSobTargetSelect:
        pSobProxy = GetSobProxy()
        if pSobProxy == None:
            return

        pSobProxy.HandleEvents(pMsg)

        if GetFlags() & SLFLAG_TARGET_SELECT_GUI_UPDATE:
            pSobTargetSelect = SNtlEventSobTargetSelect( pMsg.pData )
            if GetSerialID() == pSobTargetSelect.hSerialId:
                CNtlSLEventGenerator.SobTargetUpdate(GetSerialID(), True)

        PlayClickSound()

    elif pMsg.Id == g_EventSobAttackSelect:
        PlayClickSound()

    elif pMsg.Id == g_EventSobServerUpdateCondition:
        pSobServerState = SNtlEventSobServerUpdateCondition( pMsg.pData )
        if pSobServerState.dwCondition & CHARCOND_FLAG_CLIENT_UI_DISABLE:
            ActiveQuestMark( False )
        else:
            ActiveQuestMark( True )

    elif pMsg.Id == g_EventAnimEnd:
        GetSobProxy().HandleEvents(pMsg)
        NTL_RETURNVOID()

    elif pMsg.Id == g_EventQuestMark:
        GetSobProxy().HandleEvents(pMsg)
        NTL_RETURNVOID()

    elif pMsg.Id == g_EventTObjectUpdateState:
        pSobTObjUpdateState = SNtlEventTObjectUpdateState(pMsg.pData)

        # Trigger object의 상태를 업데이트 한다
        UpdateState(pSobTObjUpdateState)

        GetSobProxy().HandleEvents(pMsg)

        NTL_RETURNVOID()

    CNtlSobActor.HandleEvents(pMsg)

    NTL_RETURNVOID()

def SetDirection(self, pDir) -> None:
    RwV3dAssignMacro(m_vDirection, pDir)

def QeustMarkCheck(self, fElapsed) -> None:
    if not m_bActiveQuestMark:
        return

    m_fTime += fElapsed
    if m_fTime < 1.5:
        return

    byQuestMark = EQuestMarkNone

    pQuestAgency = API_GetQuestAgency()
    pQuestInfoList = None

    pQuestInfo = None
    bFirstNewQuest = True
    tID = NTL_TS_T_ID_INVALID

    if pQuestAgency:
        it: "vecdef_QUEST_INFO_LIST.iterator" = None
        pGetQuestInfoList = pQuestAgency.GetQuestInfoList(eEVENT_GEN_TYPE_CLICK_OBJECT, Logic_GetTriggerObjectId(self))
        pQuestInfoList = pGetQuestInfoList.QuestInfoList

        for it in range(pQuestInfoList.begin(), pQuestInfoList.end()):
            if (*it).bVisitOP:
                byQuestMark = byQuestMark | (1 << EQuestMarkVisit )

            if (*it).eProgType == eQUEST_PROGRESS_TYPE_NEW:
                byQuestMark = byQuestMark | (1 << EQuestMarkNew)
                if bFirstNewQuest:
                    tID = (*it).sKey.tID
                    pQuestInfo = &(*it)
                    bFirstNewQuest = False
            elif (*it).eProgType == eQUEST_PROGRESS_TYPE_PROGRESS:
                byQuestMark = byQuestMark | (1 << EQuestMarkReward)
            else:
                byQuestMark = byQuestMark | (1 << EQuestMarkReward)

        if byQuestMark & EQuestMarkFlagReward:
            byQuestMark = EQuestMarkReward
        elif byQuestMark & EQuestMarkFlagProgress:
            byQuestMark = EQuestMarkProgress
        elif byQuestMark & EQuestMarkFlagNew:
            fDist = Logic_GetQuestNpcDistanceFromAvatar(self)
            if fDist >= NTL_QUEST_MARK_BALLOON_DIST or pQuestInfo.dwQuestStartDialog == INVALID_TBLIDX:
                byQuestMark = EQuestMarkNew
            else:
                byQuestMark = EQuestMarkBalloonNew
        elif byQuestMark & EQuestMarkFlagVisit:
            byQuestMark = EQuestMarkVisit
        else:
            byQuestMark = EQuestMarkNone

        if ( m_byQuestMark != byQuestMark ) or ( byQuestMark == EQuestMarkBalloonNew and m_tID != tID ):
            # event 발생.
            m_byQuestMark = byQuestMark
            m_tID = tID
            CNtlSLEventGenerator.QuestMark(GetSerialID(), m_byQuestMark, pQuestInfo)

    m_fTime = 0.0

def CanClicked(self) -> "RwBool":
    pAttrTObj = CNtlSobTriggerObjectAttr( GetSobAttr() )
    if None == pAttrTObj:
        return False

    pProxyTObj = CNtlSobTriggerObjectProxy( GetSobProxy() )
    if None == pProxyTObj:
        return False

    # Trigger object table의 선택 가능 플래그가 꺼저 있는 경우는 클릭 불가능.
    if (pAttrTObj.m_pTriggerObjTbl.dwFunction & eDBO_TRIGGER_OBJECT_FUNC_SELECTION) != eDBO_TRIGGER_OBJECT_FUNC_SELECTION:
        return False

    # 상태가 존재하는 경우만 클릭 검사를 수행하고
    # 그렇지 않은 경우는 무조건 클릭 가능 상태로 처리한다
    if INVALID_TOBJECT_STATE_TYPE != m_byStateType and TOBJECT_STATE_NONE != m_sCurState.byMainState:
        # 현재 트리거 오브젝트의 상태가 보이는 상태인지 검사
        if (m_sCurState.bySubState & (1<<TOBJECT_SUBSTATE_SHOW)) != (1<<TOBJECT_SUBSTATE_SHOW):
            return False

        # 현재 트리거 오브젝트의 상태가 클릭 불가능 상태인지 검사
        if (m_sCurState.bySubState & (1<<TOBJECT_SUBSTATE_UNSELECT)) == (1<<TOBJECT_SUBSTATE_UNSELECT):
            return False

    return True

def IsScouterObject(self) -> "RwBool":
    return ((GetSobAttr()).GetTriggerObjectTbl().dwFunction & eDBO_TRIGGER_OBJECT_FUNC_SCOUTER) ? True : False

def IsTLQObject(self) -> "RwBool":
    return ((GetSobAttr()).GetTriggerObjectTbl().dwFunction & eDBO_TRIGGER_OBJECT_FUNC_TIME_LEAP_QUEST) ? True : False

def IsPIDObject(self) -> "RwBool":
    return ((GetSobAttr()).GetTriggerObjectTbl().dwFunction & eDBO_TRIGGER_OBJECT_FUNC_PARTY_INSTANCE_DUNGEON) ? True : False

def IsDojoSealObject(self) -> "RwBool":
    return ((GetSobAttr()).GetTriggerObjectTbl().dwFunction & eDBO_TRIGGER_OBJECT_FUNC_DOJO_SEAL) ? True : False

def ActiveQuestMark(self, bQuestMark) -> None:
    if m_bActiveQuestMark and not bQuestMark:
        if m_byQuestMark != EQuestMarkNone:
            # none을 보낸다.
            m_byQuestMark = EQuestMarkNone
            CNtlSLEventGenerator.QuestMark(GetSerialID(), m_byQuestMark, None)
    elif not m_bActiveQuestMark and bQuestMark:
        pass  # TODO(snake): port the rest of this

    m_fTime = 0.0
    m_bActiveQuestMark = bQuestMark

def ShowTOForSCT(self, bShow) -> "RwBool":
    if IsScouterObject():
        (GetSobProxy()).EnableVisible( bShow )

        return True
    else:
        return False

def InitState(self) -> None:
    pAttr = GetSobAttr()
    if None == pAttr or None == pAttr.GetTriggerObjectTbl():
        NTL_ASSERTFAIL( "Failed initializing the trigger object.\n" )
        NTL_RETURNVOID()

    pTbl = pAttr.GetTriggerObjectTbl()

    m_byStateType = pTbl.byStateType
    m_sCurState.byMainState = pTbl.byDefMainState
    m_sCurState.bySubState = pTbl.byDefSubState

    m_sPreState = m_sCurState

    if CanClicked():
        uiFlags = GetFlags()
        uiFlags &= ~SLFLAG_NOT_HIGHLIGHTED
        uiFlags &= ~SLFLAG_NOT_TARGETED
        SetFlags( uiFlags )
    else:
        SetFlags( GetFlags() | SLFLAG_NOT_HIGHLIGHTED | SLFLAG_NOT_TARGETED )


def UpdateState(self, pSobTObjUpdateState) -> None:
    # 상태 저장
    m_sPreState = m_sCurState

    # 새로운 상태로 업데이트
    m_sCurState.byMainState = pSobTObjUpdateState.byMainState
    m_sCurState.bySubState = pSobTObjUpdateState.bySubState

    if CanClicked():
        uiFlags = GetFlags()
        uiFlags &= ~SLFLAG_NOT_HIGHLIGHTED
        uiFlags &= ~SLFLAG_NOT_TARGETED
        SetFlags( uiFlags )
    else:
        SetFlags( GetFlags() | SLFLAG_NOT_HIGHLIGHTED | SLFLAG_NOT_TARGETED )


def PlayClickSound(self) -> None:
    pTriggerObjectAttr = CNtlSobTriggerObjectAttr( GetSobAttr() )
    if None == pTriggerObjectAttr:
        return

    v3Pos: "RwV3d" = None
    v3Pos.x = pTriggerObjectAttr.m_pTriggerObjTbl.vLoc.x
    v3Pos.y = pTriggerObjectAttr.m_pTriggerObjTbl.vLoc.y
    v3Pos.z = pTriggerObjectAttr.m_pTriggerObjTbl.vLoc.z

    # 트리거 오브젝트의 상태가 존재하지 않는 경우
    if INVALID_TOBJECT_STATE_TYPE != m_byStateType and TOBJECT_STATE_NONE != m_sCurState.byMainState:
        tSoundParam: "sNtlSoundPlayParameta" = None
        tSoundParam.iChannelGroup = CHANNEL_GROUP_AVATAR_EFFECT_SOUND
        tSoundParam.pcFileName = GSD_SYSTEM_TRIGGER_OBJECT_CLICK
        tSoundParam.fXPos = v3Pos.x
        tSoundParam.fYPos = v3Pos.y
        tSoundParam.fZPos = v3Pos.z

        GetSoundManager().Play(tSoundParam)
    # 트리거 오브젝트의 상태가 존재하는 경우
    else:
        # 트리거 오브젝트를 클릭 가능 한 경우만 소리를 낸다
        if CanClicked():
            # 서버로 부터 상태가 잘못 내려온 경우
            if MAX_TOBJECT_STATE <= m_sCurState.byMainState:
                tSoundParam: "sNtlSoundPlayParameta" = None
                tSoundParam.iChannelGroup = CHANNEL_GROUP_AVATAR_EFFECT_SOUND
                tSoundParam.pcFileName = GSD_SYSTEM_TRIGGER_OBJECT_CLICK
                tSoundParam.fXPos = v3Pos.x
                tSoundParam.fYPos = v3Pos.y
                tSoundParam.fZPos = v3Pos.z

                GetSoundManager().Play(tSoundParam)
            else:
                strSoundName = pTriggerObjectAttr.m_pTriggerObjTbl.achClickSound[m_sCurState.byMainState]

                # 상태에 따른 클릭 사운드가 존재하는 경우
                if not strSoundName.empty():
                    tSoundParam: "sNtlSoundPlayParameta" = None
                    tSoundParam.iChannelGroup = CHANNEL_GROUP_AVATAR_EFFECT_SOUND
                    tSoundParam.pcFileName = strSoundName.c_str()
                    tSoundParam.fXPos = v3Pos.x
                    tSoundParam.fYPos = v3Pos.y
                    tSoundParam.fZPos = v3Pos.z

                    GetSoundManager().Play(tSoundParam)
                # If there is no click sound for the state
                else:
                    tSoundParam: "sNtlSoundPlayParameta" = None
                    tSoundParam.iChannelGroup = CHANNEL_GROUP_AVATAR_EFFECT_SOUND
                    tSoundParam.pcFileName = GSD_SYSTEM_TRIGGER_OBJECT_CLICK
                    tSoundParam.fXPos = v3Pos.x
                    tSoundParam.fYPos = v3Pos.y
                    tSoundParam.fZPos = v3Pos.z

                    GetSoundManager().Play(tSoundParam)
