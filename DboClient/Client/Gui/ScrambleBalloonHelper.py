# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ScrambleBalloonHelper.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/ScrambleBalloonHelper.cpp` (231 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from ScrambleBalloonHelper import *  # noqa: F403 (it is fine)


# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlWorldConcept import *  # noqa: F403 (it is fine)
from NtlSobPlayerAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)

# client
from DboEventGenerator import *  # noqa: F403 (it is fine)
from ChatBalloonManager import *  # noqa: F403 (it is fine)


dSAFETY_CREATE_BATTLE_BALLOON_TICK_COUNT = (2)



def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION( "ScrambleBalloonHelper::Create" )

    LinkMsg(g_EventSobCreate)
    LinkMsg(g_EventSobDelete)
    LinkMsg(g_EventEndterWorld)
    LinkMsg(g_EventChangeWorldConceptState)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("ScrambleBalloonHelper::Destroy")

    ClearBalloon()

    UnLinkMsg(g_EventSobCreate)
    UnLinkMsg(g_EventSobDelete)
    UnLinkMsg(g_EventEndterWorld)
    UnLinkMsg(g_EventChangeWorldConceptState)

    NTL_RETURNVOID()

def ClearBalloon(self) -> "VOID":
    it_playerBalloon = m_mapPlayerBalloon.begin()
    while True:  # was: for(; it_playerBalloon != m_mapPlayerBalloon.end() ; ++it_playerBalloon)  TODO(snake): figure out what this loop does
        tBALLOON_INFO = it_playerBalloon.second
        if BATTLE_BALLOON_STATE_CREATED == tBALLOON_INFO.eBattleBalloonState:
            pSob = GetNtlSobManager().GetSobObject(it_playerBalloon.first)
            if pSob:
                GetBalloonManager().FadeOutBalloon(pSob, CBalloonGui.TYPE_BATTLEGAUGE)
    m_mapPlayerBalloon.clear()

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pAvatar:
        GetBalloonManager().FadeOutBalloon(pAvatar, CBalloonGui.TYPE_BATTLEGAUGE)

def Update(self, fElapsed) -> "VOID":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return

    pGuild = pAvatar.GetGuild()
    pwcAvatarGuildName = pGuild.GetGuildName()


    it_playerBalloon = m_mapPlayerBalloon.begin()
    while it_playerBalloon != m_mapPlayerBalloon.end():
        tBALLOON_INFO = it_playerBalloon.second

        if BATTLE_BALLOON_STATE_NOT_CREATE == tBALLOON_INFO.eBattleBalloonState:
            if tBALLOON_INFO.byTickCount < dSAFETY_CREATE_BATTLE_BALLOON_TICK_COUNT:
                tBALLOON_INFO += 1.byTickCount
                it_playerBalloon += 1
                continue

            hHandle = it_playerBalloon.first
            pSob = GetNtlSobManager().GetSobObject(hHandle)
            if not pSob:
                DBO_FAIL("Not exist sob player of handle : " << hHandle)
                tBALLOON_INFO.eBattleBalloonState = BATTLE_BALLOON_STATE_FAIL_CREATE
            else:
                if SLCLASS_PLAYER != pSob.GetClassID():
                    it_playerBalloon = m_mapPlayerBalloon.erase(it_playerBalloon)
                    continue

                # 모습이 안 보이면 말풍선 생성에 실패한다

                if not pSob.IsVisible():
                    it_playerBalloon += 1
                    continue

                bMyTeam = False
                pSobPlayer = CNtlSobPlayer( pSob )
                pSobPlayerAttr = CNtlSobPlayerAttr( pSobPlayer.GetSobAttr() )


                if _wcsicmp(pSobPlayer.GetGuildName(), pwcAvatarGuildName) == 0:
                    bMyTeam = True

                GetBalloonManager().AddBattleGauge(pSobPlayer, pSobPlayerAttr.GetName(), pSobPlayerAttr.GetMaxLp(), pSobPlayerAttr.GetMaxLp(), bMyTeam)

                tBALLOON_INFO.eBattleBalloonState = BATTLE_BALLOON_STATE_CREATED

        it_playerBalloon += 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("ScrambleBalloonHelper::HandleEvents")

    if msg.Id == g_EventSobCreate:
        if False == GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_DOJO_SCRAMBLE):
            NTL_RETURNVOID()

        # avooo's comment : 바로 배틀 말풍선을 생성하지 않는 이유
        #					 g_EventSobCreate 이벤트가 발생되고 Sob 객체가 만들어진 후 별도의 Notify가 없다
        #					 일단 이벤트 발생 후 몇 Tick이 지나고 Sob 데이터가 확실히 있음이 보장될 때
        #					 배틀 말풍선을 생성한다
        pEvent = SNtlEventSob( msg.pData )

        if INVALID_SERIAL_ID == pEvent.hSerialId:
            NTL_RETURNVOID()


        it_playerBalloon = m_mapPlayerBalloon.find(pEvent.hSerialId)
        if it_playerBalloon != m_mapPlayerBalloon.end():
            NTL_RETURNVOID()

        tBALLOON_INFO: "sBALLOON_INFO" = None
        tBALLOON_INFO.eBattleBalloonState = BATTLE_BALLOON_STATE_NOT_CREATE
        tBALLOON_INFO.byTickCount = 0

        m_mapPlayerBalloon[pEvent.hSerialId] = tBALLOON_INFO
    elif msg.Id == g_EventSobDelete:
        pEvent = SNtlEventSobDelete( msg.pData )

        it_playerBalloon = m_mapPlayerBalloon.find(pEvent.hSerialId)
        if it_playerBalloon == m_mapPlayerBalloon.end():
            NTL_RETURNVOID()


        tBALLOON_INFO = it_playerBalloon.second
        if BATTLE_BALLOON_STATE_CREATED == tBALLOON_INFO.eBattleBalloonState:
            pSob = GetNtlSobManager().GetSobObject(pEvent.hSerialId)
            if pSob:
                GetBalloonManager().FadeOutBalloon(pSob, CBalloonGui.TYPE_BATTLEGAUGE)

        m_mapPlayerBalloon.erase(it_playerBalloon)
    elif msg.Id == g_EventEndterWorld:
        # 아바타는 기본적으로 도장쟁탈전용 말풍선을 보여준다
        if False == GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_DOJO_SCRAMBLE):
            NTL_RETURNVOID()

        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        if not pAvatar:
            DBO_FAIL("Not exist avatar instance")
            NTL_RETURNVOID()

        pAvatarAttr = CNtlSobAvatarAttr( pAvatar.GetSobAttr() )

        GetBalloonManager().AddBattleGauge(pAvatar, pAvatarAttr.GetName(), pAvatarAttr.GetMaxLp(), pAvatarAttr.GetMaxLp(), True)
    elif msg.Id == g_EventChangeWorldConceptState:
        pEvent = SNtlEventWorldConceptState( msg.pData )

        if pEvent.eWorldConcept != WORLD_PLAY_DOJO_SCRAMBLE:
            NTL_RETURNVOID()

        if WORLD_STATE_EXIT == pEvent.uiState:
            ClearBalloon()

    NTL_RETURNVOID()
