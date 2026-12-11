# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/HelpMeListManager.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/HelpMeListManager.cpp` (118 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from HelpMeListManager import *  # noqa: F403 (it is fine)
from Npc import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)


def __init__(self):
    m_bIsDestroy = False
    m_pBotNpc = None

def __del__(self):
    if not m_bIsDestroy:
        AllDeleteHelpMeObj()
        m_bIsDestroy = True



def Create(self, pNpc) -> "bool":
    if pNpc:
        m_pBotNpc = pNpc
        return True

    ERR_LOG(LOG_SYSTEM, "fail : NULL == pBotNpc")
    return False


def AddHelpMeObj(self, hTarget, hCallMe) -> None:
    it = m_mapHelpMeList.find(hTarget)
    if it == m_mapHelpMeList.end():
        sHelpMe = sHELPMEDATA
        sHelpMe.hTarget = hTarget
        sHelpMe.hCallMe = hCallMe
        sHelpMe.bSend = False

        m_mapHelpMeList.insert(HELPME_VAL(hTarget, sHelpMe))


def SendBotCautionHelpMe(self, hTarget, bIsRequester) -> None:
    if m_pBotNpc:
        if FindHelpMeObj(hTarget) != INVALID_HOBJECT:
            CNtlPacket packet(len(sGU_BOT_BOTCAUTION_HELPME_NFY))
            res = packet.GetPacketData()
            res.wOpCode = GU_BOT_BOTCAUTION_HELPME_NFY
            res.hBot = m_pBotNpc.GetID()
            res.bIsRequester = bIsRequester
            packet.SetPacketLen(len(sGU_BOT_BOTCAUTION_HELPME_NFY))
            m_pBotNpc.Broadcast(packet)

            SetSend(hTarget)


def SetSend(self, hTarget) -> None:
    it = m_mapHelpMeList.find(hTarget)
    if it != m_mapHelpMeList.end():
        it.second.bSend = True


def FindHelpMeObj(self, hTarget) -> "HOBJECT":
    it = m_mapHelpMeList.find(hTarget)
    if it != m_mapHelpMeList.end():
        if not it.second.bSend:
            return it.second.hCallMe

    return INVALID_HOBJECT


def DeleteHelpMeObj(self, hTarget) -> None:
    it = m_mapHelpMeList.find(hTarget)
    if it != m_mapHelpMeList.end():
        sData = it.second
        m_mapHelpMeList.erase(hTarget)
        SAFE_DELETE(sData)


def AllDeleteHelpMeObj(self) -> None:
    for P in :iterator it = m_mapHelpMeList.begin(); it != m_mapHelpMeList.end(); it += 1:
        sData = it.second
        SAFE_DELETE(sData)

    m_mapHelpMeList.clear()
