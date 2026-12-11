# -*- coding: utf-8 -*-
"""
DboServer/Server/CharServer/PlayerManager.py

Python module, lovingly hand-ported from `DboServer/Server/CharServer/PlayerManager.cpp` (169 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from CharServer import *  # noqa: F403 (it is fine)
from QueueManager import *  # noqa: F403 (it is fine)
from Player import *  # noqa: F403 (it is fine)


def __init__(self):
    m_map_Player.clear()
    m_vecDeleteAccount.clear()

def __del__(self):
    Release()

def Release(self) -> None:
    pass  # TODO(snake): port the rest of this


def TickProcess(self, dwTickDiff) -> None:
    m_mutex.lock()

    for d in :vector<CPlayer*>.iterator it = m_vecDeleteAccount.begin(); it != m_vecDeleteAccount.end();:
        pPlayer = *it
        if pPlayer:
            if pPlayer.DecreaseDeleteTime(dwTickDiff):
                del pPlayer

                it = m_vecDeleteAccount.erase(it)
            else:
                it += 1
        else:
            it = m_vecDeleteAccount.erase(it)

    m_mutex.unlock()

def DisconnectAll(self) -> None:
    m_mutex.lock()

    for d in :map<ACCOUNTID, CPlayer*>.iterator it = m_map_Player.begin(); it != m_map_Player.end(); it += 1:
        pPlayer = it.second
        if pPlayer and pPlayer.GetSession():
            pPlayer.GetSession().Disconnect(False)

            m_vecDeleteAccount.push_back(it.second)

    m_map_Player.clear()

    m_mutex.unlock()

def RemovePlayer(self, pPlayer) -> None:
    m_mutex.lock()

    dict.iterator it2 = m_map_Player.find(pPlayer.GetAccountID())
    if it2 != m_map_Player.end():
        if it2.second:
            m_vecDeleteAccount.push_back(it2.second)

        m_map_Player.erase(it2)

    m_mutex.unlock()


def GetPlayer(self, AccountID) -> "CPlayer":
    m_mutex.lock()
    dict.iterator it = m_map_Player.find(AccountID)
    if it == m_map_Player.end():
        m_mutex.unlock()
        return None

    m_mutex.unlock()

    return it.second


def CreatePlayer(self, AccountID, pSession) -> "CPlayer":
    m_mutex.lock()

    dict.iterator it = m_map_Player.find(AccountID)  #check if already online
    if it != m_map_Player.end():
        m_mutex.unlock()
        return None

    pPlayer = CPlayer(AccountID, pSession)

    m_map_Player.insert(std.make_pair(AccountID, pPlayer))

    m_mutex.unlock()

    return pPlayer


def SendToAccount(self, pPacket, AccountID) -> None:
    m_mutex.lock()
    dict.iterator it = m_map_Player.find(AccountID)
    if m_map_Player.end() == it:
        NTL_PRINT(PRINT_APP, "PLAYER AccountID %d NOT FOUND m_map_Player.size() %u", AccountID, m_map_Player.size())
        m_mutex.unlock()
        return

    pPlayer = it.second

    if pPlayer and pPlayer.GetSessionHandle() != INVALID_HSESSION:
        g_pApp.Send(it.second.GetSessionHandle(), pPacket)

    m_mutex.unlock()

def SendToAll(self, pPacket) -> None:
    m_mutex.lock()
    for d in :map<ACCOUNTID, CPlayer*>.iterator it = m_map_Player.begin(); it != m_map_Player.end(); it += 1:
        pPlayer = it.second
        if pPlayer and pPlayer.GetSessionHandle() != INVALID_HSESSION:
            g_pApp.Send(pPlayer.GetSessionHandle(), pPacket)
    m_mutex.unlock()

def SendToAll(self, pPacket, serverid) -> None:
    m_mutex.lock()
    for d in :map<ACCOUNTID, CPlayer*>.iterator it = m_map_Player.begin(); it != m_map_Player.end(); it += 1:
        pPlayer = it.second
        if pPlayer and pPlayer.GetSessionHandle() != INVALID_HSESSION:
            if pPlayer.GetServerFarmID() == serverid:
                g_pApp.Send(pPlayer.GetSessionHandle(), pPacket)
    m_mutex.unlock()
