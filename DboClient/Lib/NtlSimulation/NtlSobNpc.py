# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobNpc.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobNpc.cpp` (307 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobNpc import *  # noqa: F403 (it is fine)

# shared
from NpcTable import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentation
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLPlayerName import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from TableContainer import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobAttrFactory import *  # noqa: F403 (it is fine)
from NtlSobNpcAttr import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlFSMCharActLayer import *  # noqa: F403 (it is fine)
from NtlBehaviorData import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from DboTSCQAgency import *  # noqa: F403 (it is fine)
from DboTSCTAgency import *  # noqa: F403 (it is fine)


def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_fTime = 0.0
        m_byQuestMark = EQuestMarkNone
        m_bActiveQuestMark = True
        m_tID = NTL_TS_T_ID_INVALID

        SetFlags(SLFLAG_ADD_UPDATE | SLFLAG_CAN_SKILLUSE | SLFLAG_LUA_INTERLOCKING | SLFLAG_LUA_TRANSFORM_ENABLE | SLFLAG_TARGET_SELECT_GUI_UPDATE | SLFLAG_TARGET_NEAR_APPROACH)
        SetActorFlags(SLFLAG_ACTOR_HAVE_LIFE | SLFLAG_ACTOR_HAVE_MOVEABLE | SLFLAG_ACTOR_HAVE_BATTLE)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlSobNpc::Create")

    # proxy 설정
    m_pSobProxy = NTL_NEW CNtlSobCharProxy
    m_pSobProxy.Create(0)
    m_pSobProxy.SetSobObj(self)

    # control data create
    m_pBeData = NTL_NEW CNtlBeCharData

    if not CNtlSobFeelingActor.Create():
        NTL_RETURN(False)

    # class name 설정.
    SetClassName(SLCLASS_NAME_NPC)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlSobNpc::Destroy")

    # behavior data
    NTL_DELETE( m_pBeData )

    # actor destroy
    CNtlSobFeelingActor.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> None:
    QeustMarkCheck(fElapsed)

    CNtlSobFeelingActor.Update(fElapsed)

def CreateFSM(self) -> "CNtlFSMLayer":
    pFSMLayer = NTL_NEW CNtlFSMCharActLayer
    pFSMLayer.SetActor(self)
    pFSMLayer.Create(SLCONTROLLER_SERVER)

    return pFSMLayer

def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CNtlSobNpc::HandleEvents")

    if pMsg.Id == g_EventSobCreate:
        pSobCreate = SNtlEventSobNpcCreate(pMsg.pData)

        # game attribute data setting.
        GetSobAttr().HandleEvents(pMsg)

        # proxy setting
        GetSobProxy().HandleEvents(pMsg)

        # 좌표와 방향 세팅.
        RwV3d vLoc, vDir
        RwV3dAssignMacro(vLoc, pSobCreate.vLoc)
        RwV3dAssignMacro(vDir, pSobCreate.vDir)

        if fabs(vDir.x) < NTL_EPSILON and fabs(vDir.y) < NTL_EPSILON and fabs(vDir.z) < NTL_EPSILON:
            NtlLogFilePrintArgs("CNtlSobNpc create is direction error - table(%d) ", pSobCreate.pNpcBrief.tblidx)
            CNtlMath.MathRwV3dAssign(vDir, 0.0, 0.0, 1.0)

        sHStuff: "SWorldHeightStuff" = None
        Logic_GetWorldHeight(self, vLoc, sHStuff)
        vLoc.y = sHStuff.fFinialHeight

        SetPosition(vLoc)
        SetDirection(vDir)

        pSobNpcAttr = CNtlSobNpcAttr( GetSobAttr() )
        fScale = pSobNpcAttr.GetScale()
        GetSobProxy().SetScale(fScale)

        if pSobCreate.pCharState.sCharStateBase.dwConditionFlag & CHARCOND_FLAG_CLIENT_UI_DISABLE:
            ActiveQuestMark( False )
        else:
            ActiveQuestMark( True )

        # 공격을 당할 때 heading을 change 해야 하는지 판단.
        pNpcAttr = CNtlSobNpcAttr( GetSobAttr() )
        pNpcTable = pNpcAttr.GetNpcTbl()
        if pNpcTable:
            if pNpcTable.dwFunc_Bit_Flag & NPC_FUNC_FLAG_TURN_OFF:
                SetFlags(GetFlags() | SLFLAG_HURT_NOT_HEADING_CHANGE)
    elif pMsg.Id == g_EventSobServerUpdateCondition:
        pSobServerState = SNtlEventSobServerUpdateCondition( pMsg.pData )
        if pSobServerState.dwCondition & CHARCOND_FLAG_CLIENT_UI_DISABLE:
            ActiveQuestMark( False )
        else:
            ActiveQuestMark( True )
    elif pMsg.Id == g_EventQuestMark:
        GetSobProxy().HandleEvents(pMsg)
    elif pMsg.Id == g_EventChangeNickName:
        GetSobAttr().HandleEvents(pMsg)
    elif pMsg.Id == g_EventAnimEnd:
        # 상점 이용시 이벤트 애니메이션 재생후 루프로 변경
        pData = pMsg.pData
        if pData.uiSerialId == GetSerialID() and (pData.uiBaseAnimKey == SOC_NO or pData.uiBaseAnimKey == SOC_BYE or pData.uiBaseAnimKey == SOC_AGREE):
            GetSobProxy().SetBaseAnimation(NML_IDLE_LOOP, True)

    CNtlSobFeelingActor.HandleEvents(pMsg)

    NTL_RETURNVOID()

def QeustMarkCheck(self, fElapsed) -> None:
    if not m_bActiveQuestMark:
        return

    m_fTime += fElapsed
    if m_fTime < 1.0:
        return

    pSobNpcAttr = CNtlSobNpcAttr( GetSobAttr() )
    pNpcTblData = pSobNpcAttr.GetNpcTbl()
    if pNpcTblData.dwFunc_Bit_Flag & NPC_FUNC_FLAG_QUEST_GRANTER:
        byQuestMark = EQuestMarkNone

        pQuestAgency = API_GetQuestAgency()
        pQuestInfoList = None

        pQuestInfo = None
        bFirstNewQuest = True
        tID = NTL_TS_T_ID_INVALID

        if pQuestAgency:
            it: "vecdef_QUEST_INFO_LIST.iterator" = None
            pGetQuestInfoList = pQuestAgency.GetQuestInfoList(eEVENT_GEN_TYPE_CLICK_NPC, Logic_GetNPCTriggerId(self))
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
                    byQuestMark = byQuestMark | (1 << EQuestMarkProgress)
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
