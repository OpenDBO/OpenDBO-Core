# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ExpEvent.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ExpEvent.cpp` (142 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from .........NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from ExpEvent import *  # noqa: F403 (it is fine)
from GameObject import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from NtlAdmin import *  # noqa: F403 (it is fine)
from NtlPacketGT import *  # noqa: F403 (it is fine)
from NtlStringW import *  # noqa: F403 (it is fine)


def __init__(self):
    Init()


def __del__(self):
    Destroy()


def Init(self) -> None:
    m_bOnOff = False
    m_dwWaitTickCount = 10000


def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this


def Create(self) -> None:
    pass  # TODO(snake): port the rest of this


def TickProcess(self, dwTickDiff) -> None:
    m_dwWaitTickCount = UnsignedSafeDecrease<DWORD>(m_dwWaitTickCount, dwTickDiff)
    if m_dwWaitTickCount > 0:
        return

    app = g_pApp

    curTime = app.GetTime()

    timeStruct = []
    localtime_s(timeStruct, curTime)

    if m_bOnOff == False:
        if timeStruct.tm_wday == 6 or timeStruct.tm_wday == 0:  #check if its saturday or sunday -> start event
            m_bOnOff = True

            StartEvent(False)
    else:
        if timeStruct.tm_wday == 1:  # check if its monday -> end event
            EndEvent()

    m_dwWaitTickCount = 300000  #update again in 5 minutes


def StartEvent(self, bStartByCommand=True*/) -> None:
    app = g_pApp

    ERR_LOG(LOG_GENERAL, "<Weekend EXP Event> Started")

    msg: "CNtlStringW" = None

    CNtlPacket packet(len(sGU_SYSTEM_DISPLAY_TEXT))
    res = packet.GetPacketData()
    res.wOpCode = GU_SYSTEM_DISPLAY_TEXT
    res.wMessageLengthInUnicode = msg.Format(NTL_W("Weekend EXP Event Started! Bonus Exp = %i Percent"), EXP_BONUS)
    res.byDisplayType = SERVER_TEXT_EMERGENCY
    NTL_SAFE_WCSCPY(res.awchMessage, msg.c_str())
    packet.SetPacketLen(len(sGU_SYSTEM_DISPLAY_TEXT))
    g_pObjectManager.SendPacketToAll(packet)


def EndEvent(self) -> None:
    if m_bOnOff == False:
        return

    app = g_pApp

    ERR_LOG(LOG_GENERAL, "<Weekend EXP Event> End.")

    wMsg = NTL_W("Weekend EXP Event End!")

    Init()

    CNtlPacket packet(len(sGU_SYSTEM_DISPLAY_TEXT))
    res = packet.GetPacketData()
    res.wOpCode = GU_SYSTEM_DISPLAY_TEXT
    res.wMessageLengthInUnicode = wcslen(wMsg)
    res.byDisplayType = SERVER_TEXT_EMERGENCY
    NTL_SAFE_WCSCPY(res.awchMessage, wMsg)
    packet.SetPacketLen(len(sGU_SYSTEM_DISPLAY_TEXT))
    g_pObjectManager.SendPacketToAll(packet)

def LoadEvent(self, pChar) -> None:
    if m_bOnOff == False:
        return

    msg: "CNtlStringW" = None

    CNtlPacket packetMsg(len(sGU_SYSTEM_DISPLAY_TEXT))
    resMsg = packetMsg.GetPacketData()
    resMsg.wOpCode = GU_SYSTEM_DISPLAY_TEXT
    resMsg.byDisplayType = SERVER_TEXT_EMERGENCY
    resMsg.wMessageLengthInUnicode = msg.Format(NTL_W("Weekend EXP Event is Live! Bonus Exp = %i Percent"), EXP_BONUS)
    NTL_SAFE_WCSCPY(resMsg.awchMessage, msg.c_str())
    pChar.SendPacket(packetMsg)

def GetExpBonus(self) -> "float":
    if m_bOnOff:
        return EXP_BONUS

    return 0.0
