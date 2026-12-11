# -*- coding: utf-8 -*-
"""
DboServer/Server/CharServer/QueueManager.py

Python module, lovingly hand-ported from `DboServer/Server/CharServer/QueueManager.cpp` (146 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from CharServer import *  # noqa: F403 (it is fine)
from NtlPacketCU import *  # noqa: F403 (it is fine)
from Utils import *  # noqa: F403 (it is fine)
from Player import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def TickProcess(self, dwTickTime) -> None:
    m_mutex.lock()

    dwQueuePos = 0

    for d in :map<ACCOUNTID, sCHAR_LOGIN_QUEUE>.iterator it = m_mapQueue.begin(); it != m_mapQueue.end();:
        dwQueuePos += 1

        pQueue = &it.second

        pPlayer = g_PlrMgr.GetPlayer(pQueue.accountId)
        if pPlayer == None or pPlayer.GetSession() == None:
            it = m_mapQueue.erase(it)
            dwQueuePos -= 1
            continue

        if pPlayer.GetServerFarmID() >= INVALID_SERVERFARMID or pPlayer.GetServerChannelID() >= INVALID_SERVERCHANNELID:
            CNtlPacket packet(len(sCU_CONNECT_WAIT_CHECK_RES))
            res = packet.GetPacketData()
            res.wOpCode = CU_CONNECT_WAIT_CHECK_RES
            res.wResultCode = 215  #CHARACTER_WRONG_SERVER_FARM_SELECTED
            packet.SetPacketLen( len(sCU_CONNECT_WAIT_CHECK_RES) )
            g_pApp.Send(pPlayer.GetSessionHandle(), packet)

            pPlayer.SetQueue(False)

            it = m_mapQueue.erase(it)
            dwQueuePos -= 1
            continue

        pQueue.dwQueueTimeLeft = UnsignedSafeDecrease<DWORD>(pQueue.dwQueueTimeLeft, dwTickTime)

        if pQueue.dwQueueTimeLeft == 0 and dwQueuePos == 1:
            resultcode = 200  #CHARACTER_SUCCESS

            pChannelInfo = g_pServerInfoManager.GetServerChannelInfo(pPlayer.GetServerFarmID(), pPlayer.GetServerChannelID())
            if pChannelInfo:
                if pChannelInfo.byServerStatus != DBO_SERVER_STATUS_UP:
                    resultcode = 506  # GAME_SERVER_LOCKED
                elif pChannelInfo.dwLoad >= pChannelInfo.dwMaxLoad:
                    resultcode = 593  #GAME_CANNOT_CONNECT_TARGET_CHANNEL_FULL
            else:  # GAME_SERVER_LOCKED
                resultcode = 506

            if resultcode == 200:
                CNtlPacket packet(len(sCU_CONNECT_WAIT_COUNT_NFY))
                res = packet.GetPacketData()
                res.wOpCode = CU_CONNECT_WAIT_COUNT_NFY
                res.dwCountWaiting = 0
                packet.SetPacketLen(len(sCU_CONNECT_WAIT_COUNT_NFY))
                g_pApp.Send(pPlayer.GetSessionHandle(), packet)
            else:
                CNtlPacket packet(len(sCU_CONNECT_WAIT_CHECK_RES))
                res = packet.GetPacketData()
                res.wOpCode = CU_CONNECT_WAIT_CHECK_RES
                res.wResultCode = resultcode
                packet.SetPacketLen(len(sCU_CONNECT_WAIT_CHECK_RES))
                g_pApp.Send(pPlayer.GetSessionHandle(), packet)

            ERR_LOG(LOG_SYSTEM, "<QUEUE>User %u finished queue. Target Server %u, Channel %u, Result %u", pQueue.accountId, pPlayer.GetServerFarmID(), pPlayer.GetServerChannelID(), resultcode)

            pPlayer.SetQueue(False)

            it = m_mapQueue.erase(it)
            dwQueuePos -= 1
            continue
        else:  # else update his queue place
            if dwQueuePos > 1:  #if not first in queue then reset time
                pQueue.dwQueueTimeLeft = 1000

            pQueue.dwLastQueueUpdate = UnsignedSafeDecrease<DWORD>(pQueue.dwLastQueueUpdate, dwTickTime)

            if pQueue.dwLastQueueUpdate == 0:
                CNtlPacket packet(len(sCU_CONNECT_WAIT_COUNT_NFY))
                res = packet.GetPacketData()
                res.wOpCode = CU_CONNECT_WAIT_COUNT_NFY
                res.dwCountWaiting = dwQueuePos
                packet.SetPacketLen(len(sCU_CONNECT_WAIT_COUNT_NFY))
                g_pApp.Send(pPlayer.GetSessionHandle(), packet)

                pQueue.dwLastQueueUpdate = 1000  #update again in one second


        it += 1

    m_mutex.unlock()

def InsertIntoQueue(self, pPlayer) -> None:
    m_mutex.lock()

    queue: "sCHAR_LOGIN_QUEUE" = None
    queue.accountId = pPlayer.GetAccountID()
    queue.dwLastQueueUpdate = 1000
    queue.dwQueueTimeLeft = 1000

    m_mapQueue.insert(std.make_pair(queue.accountId, queue))

    m_mutex.unlock()

def RemoveFromQueue(self, accountId) -> None:
    m_mutex.lock()

    m_mapQueue.erase(accountId)

    m_mutex.unlock()
