# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/GameObject.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/GameObject.cpp` (115 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from GameObject import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)


def __init__(self, eObjType):
    m_objType = eObjType
    m_handle = INVALID_HOBJECT
    m_bIsDeleted = False
    m_bIsInitialized = False

    m_ClientSession = None
    hSessionID = INVALID_HSESSION

    Init()

def __del__(self):
    if not m_bIsDeleted:
        self.Destroy()

    m_bIsDeleted = True



def Create(self) -> "bool":
    m_pObjectController = CreateObjectController()
    return True


def Destroy(self) -> None:
    SAFE_DELETE(m_pObjectController)


def Init(self) -> None:
    m_pObjectController = None


def TickProcess(self, dwTickDiff, fMultiple) -> None:
    m_objectMsgQueue.UpdateTick(dwTickDiff)

    dwProcessTime = dwTickDiff

    nInfiniteLoop = 0

    while True:  # was: for(CObjectMsg* pObjectMsg = m_objectMsgQueue.Pop(dwTickDiff); pObjectMsg; pObjectMsg = m_objectMsgQueue.Pop(dwProcessTime))  TODO(snake): figure out what this loop does
        nInfiniteLoop += 1
        if nInfiniteLoop > 10000:
            ERR_LOG(LOG_SYSTEM, "INFINITE LOOP DETECTED")

        OnObjectMsg(pObjectMsg)

        dwProcessTime = UnsignedSafeDecrease<DWORD>(dwProcessTime, pObjectMsg.GetTime())

        pObjectMsg.Release(pObjectMsg)


def OnObjectMsg(self, pObjectMsg) -> "int":
    if m_pObjectController:
        return m_pObjectController.OnObjectMsg(pObjectMsg)

    return False


def GetObjType(self) -> "eOBJTYPE":
    return m_objType


def IsObjType(self, type) -> "bool":
    return (m_objType == type ? True : False)


def SendPacket(self, pPacket) -> None:
    if GetClientSession() and GetClientSessionID() != INVALID_HSESSION:
        g_pApp.Send(GetClientSessionID(), pPacket)


def SendObjectMsg(self, pObjectMsg) -> "int":
    return OnObjectMsg(pObjectMsg)


def PostObjectMsg(self, pObjectMsg, dwDelayTime) -> None:
    m_objectMsgQueue.Push(pObjectMsg, dwDelayTime)
