# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/GameProcessor.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/GameProcessor.cpp` (214 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from GameProcessor import *  # noqa: F403 (it is fine)
from GameMain import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlPacketGM import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from trade import *  # noqa: F403 (it is fine)
from ScriptAlgoObjectManager import *  # noqa: F403 (it is fine)
from RankBattle import *  # noqa: F403 (it is fine)
from DynamicFieldSystemEvent import *  # noqa: F403 (it is fine)
from DragonballHunt import *  # noqa: F403 (it is fine)
from DragonballScramble import *  # noqa: F403 (it is fine)
from DungeonManager import *  # noqa: F403 (it is fine)
from PacketEvent import *  # noqa: F403 (it is fine)
from Party import *  # noqa: F403 (it is fine)
from DojoManager import *  # noqa: F403 (it is fine)
from BudokaiManager import *  # noqa: F403 (it is fine)
from ExpEvent import *  # noqa: F403 (it is fine)
from BusSystem import *  # noqa: F403 (it is fine)
from HoneyBeeEvent import *  # noqa: F403 (it is fine)
from FairyEvent import *  # noqa: F403 (it is fine)



def __init__(self):
    Init()

def __del__(self):
    m_dwLastTimeGameMainUpdated = 0
    SAFE_DELETE(m_pEventHolder)


def Init(self) -> None:
    m_dwTickOld = GetTickCount()
    m_dwTickCount = m_dwTickOld
    m_dwLastTimeGameMainUpdated = m_dwTickOld
    m_fMultiple = 0.0
    m_dwLogTick = 0


def Create(self, dwTimeTick, pGameMain) -> "bool":
    m_dwTickTime = dwTimeTick
    m_pEventHolder = EventableObjectHolder(-1)
    m_pGameMainRef = pGameMain
    m_pPacketEvent = CPacketEvent

    return True


def Run(self, dwTickCount) -> None:
    app = g_pApp

    m_dwTickCount = dwTickCount
    m_dwTickDiff = m_dwTickCount - m_dwTickOld

    m_dwTickOld = m_dwTickCount

    if m_dwTickDiff > 0:
        m_pEventHolder.Update(m_dwTickDiff)

    m_pPacketEvent.ProcessEventQueue()  #process packets


    if m_dwTickCount - m_dwLastTimeGameMainUpdated >= m_dwTickTime:
        #	ERR_LOG(LOG_FIRST, "m_dwTickCount %u - m_dwLastTimeGameMainUpdated %u >= m_dwTickTime %u\n", m_dwTickCount, m_dwLastTimeGameMainUpdated, m_dwTickTime);
        LARGE_INTEGER m_freq, rStart, rEvent, rWorld, rObject, rEnd, rSpawn, rItem, rShenron, rTrade, rDungeon, rScript, rRankBattle, rDynamicEvent, rDbHunt, rParty

        fMultiple = m_dwTickDiff / m_dwTickTime
        dwTickDiff = m_dwTickCount - m_dwLastTimeGameMainUpdated

        m_dwLastTimeGameMainUpdated = m_dwTickCount

        QueryPerformanceFrequency(m_freq)
        QueryPerformanceCounter(rStart)

        QueryPerformanceCounter(rEvent)

        g_pItemManager.TickProcess(dwTickDiff, fMultiple)
        QueryPerformanceCounter(rItem)

        g_pShenronManager.TickProcess(dwTickDiff, fMultiple)
        QueryPerformanceCounter(rShenron)

        g_pTradeManager.TickProcess(m_dwTickCount)
        QueryPerformanceCounter(rTrade)

        m_pGameMainRef.TickProcess(dwTickDiff, fMultiple, rWorld, rObject, rSpawn)

        if app.IsDojoChannel():
            g_pDojoManager.TickProcess(dwTickDiff)
            g_pBudokaiManager.TickProcess(dwTickDiff)
        else:
            if app.m_config.byChannel == 0:
                g_pDragonballScramble.TickProcess(m_dwTickCount)

            g_pBusSystem.TickProcess(dwTickDiff)

            g_pDungeonManager.TickProcess(dwTickDiff)
            QueryPerformanceCounter(rDungeon)

            g_pScriptAlgoManager.TickProcess(dwTickDiff)
            QueryPerformanceCounter(rScript)

            g_pRankbattleManager.TickProcess(dwTickDiff)  # for some reason it lags the server.. need to be checked
            QueryPerformanceCounter(rRankBattle)

            g_pDynamicFieldSystemEvent.TickProcess(dwTickDiff)
            QueryPerformanceCounter(rDynamicEvent)

            g_pDragonballHuntEvent.TickProcess(m_dwTickCount)
            QueryPerformanceCounter(rDbHunt)

            g_pExpEvent.TickProcess(dwTickDiff)
            g_pHoneyBeeEvent.TickProcess(m_dwTickCount)
            g_pFairyEvent.TickProcess(m_dwTickCount)

        g_pPartyManager.TickProcess(dwTickDiff)
        QueryPerformanceCounter(rParty)

        QueryPerformanceCounter(rEnd)

        m_dwLogTick += dwTickDiff

        #	if (m_dwLogTick >= 1000) //log every 10 seconds
        if True:  # scoped block (python does not have those, so here is an if)
            fTimeDif = ((rEnd.QuadPart - rStart.QuadPart)) * 1000. / (m_freq.QuadPart)
            if fTimeDif > 200.:
                ERR_LOG(LOG_SYSTEM, "LOG-TICK: fTimeDif = %f, Event %f, Item %f, Shenron %f, Trade %f, World %f, Object %f, Spawn %f, Dungeon %f, Script %f, RankBattle %f, DynamicEvent %f, DbHunt %f, rParty %f", fTimeDif, ((rEvent.QuadPart - rStart.QuadPart)) * 1000. / (m_freq.QuadPart), ((rItem.QuadPart - rEvent.QuadPart)) * 1000. / (m_freq.QuadPart), ((rShenron.QuadPart - rItem.QuadPart)) * 1000. / (m_freq.QuadPart), ((rTrade.QuadPart - rShenron.QuadPart)) * 1000. / (m_freq.QuadPart), ((rWorld.QuadPart - rTrade.QuadPart)) * 1000. / (m_freq.QuadPart), ((rObject.QuadPart - rWorld.QuadPart)) * 1000. / (m_freq.QuadPart), ((rSpawn.QuadPart - rObject.QuadPart)) * 1000. / (m_freq.QuadPart), ((rDungeon.QuadPart - rSpawn.QuadPart)) * 1000. / (m_freq.QuadPart), ((rScript.QuadPart - rDungeon.QuadPart)) * 1000. / (m_freq.QuadPart), ((rRankBattle.QuadPart - rScript.QuadPart)) * 1000. / (m_freq.QuadPart), ((rDynamicEvent.QuadPart - rRankBattle.QuadPart)) * 1000. / (m_freq.QuadPart), ((rDbHunt.QuadPart - rDynamicEvent.QuadPart)) * 1000. / (m_freq.QuadPart), ((rParty.QuadPart - rDbHunt.QuadPart)) * 1000. / (m_freq.QuadPart) )

            m_dwLogTick = 0


def PostClientPacketEvent(self, pEvent) -> None:
    m_pPacketEvent.PostEvent(pEvent)


def StartServerShutdownEvent(self) -> None:
    if g_pEventMgr.HasEvent(self, EVENT_SERVER_SHUT_DOWN):
        EndServerShutdownEvent()
        return

    CNtlPacket packet(len(sGU_SHUTDOWN_COUNT_DOWN_START_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_SHUTDOWN_COUNT_DOWN_START_NFY
    res.byMsgType = 1
    packet.SetPacketLen(len(sGU_SHUTDOWN_COUNT_DOWN_START_NFY))
    g_pObjectManager.SendPacketToAll(packet)


    #Send packet to master server so no new people can connect.
    app = g_pApp
    CNtlPacket packet2(len(sGM_SERVER_SHUT_DOWN))
    res2 = packet2.GetPacketData()
    res2.wOpCode = GM_SERVER_SHUT_DOWN
    packet2.SetPacketLen(len(sGM_SERVER_SHUT_DOWN))
    app.SendTo(app.GetMasterServerSession(), packet2)

    g_pEventMgr.AddEvent(self, CGameProcessor.OnEvent_ServerShutdown, EVENT_SERVER_SHUT_DOWN, 30000, 0xFFFFFFFF, 0)

def EndServerShutdownEvent(self) -> None:
    g_pEventMgr.RemoveEvents(self, EVENT_SERVER_SHUT_DOWN)

def OnEvent_ServerShutdown(self) -> None:
    #
    # OnEvent_ServerShutdown is always called multiple times until no more async queries in queue. On first call we dc everyone.
    # Second we let all queries finish and then shut down the server to avoid people lose items etc.

    g_pObjectManager.DisconnectAll()
