# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ObjectMsg.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ObjectMsg.cpp` (121 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ObjectMsg import *  # noqa: F403 (it is fine)



def __init__(self, msgID):
    m_msgID = msgID
    m_refCount = 1

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Release(self, pObjMsg) -> "int":
    if pObjMsg -= 1.m_refCount > 0:
        return pObjMsg.m_refCount

    SAFE_DELETE(pObjMsg)
    return 0




def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Clear(self) -> None:
    while True:  # was: for(CObjectMsgLinker* j = (CObjectMsgLinker*)m_queue.GetFirst(); j; j = (CObjectMsgLinker*)j->GetNext())  TODO(snake): figure out what this loop does
        pObjectMsg = j.m_pObjectMsg
        if pObjectMsg:
            pObjectMsg.Release(pObjectMsg)

        SAFE_DELETE(j)

def Push(self, pObjectMsg, dwDelayTime) -> None:
    pObjectMsg.m_dwTime = dwDelayTime

    bInsertAfter = True
    pExistLinker = None

    while True:  # was: for(pExistLinker = (CObjectMsgLinker*)m_queue.GetFirst(); pExistLinker; pExistLinker = (CObjectMsgLinker*)pExistLinker->GetNext())  TODO(snake): figure out what this loop does
        pExistMsg = pExistLinker.m_pObjectMsg

        if pExistMsg.m_dwTime >= pObjectMsg.m_dwTime:
            if pExistMsg.m_dwTime != pObjectMsg.m_dwTime:
                pExistMsg.m_dwTime -= pObjectMsg.m_dwTime
                bInsertAfter = False
                break

            pObjectMsg.m_dwTime = 0
        else:
            pObjectMsg.m_dwTime -= pObjectMsg.m_dwTime

    pNewObjectLinker = CObjectMsgLinker
    pNewObjectLinker.m_pObjectMsg = pObjectMsg

    if bInsertAfter:
        m_queue.InsertAfter(pExistLinker, pNewObjectLinker)
    else:
        m_queue.InsertBefore(pExistLinker, pNewObjectLinker)

def Pop(self, dwProcessTime) -> "CObjectMsg":
    pExistLinker = m_queue.GetFirst()
    if pExistLinker == None:
        return None

    pObjectMsg = pExistLinker.m_pObjectMsg
    if pObjectMsg == None:
        return None

    if pObjectMsg.m_dwTime < dwProcessTime:
        m_queue.PopFront()
        SAFE_DELETE(pExistLinker)

        return pObjectMsg

    return None

def UpdateTick(self, dwTickDiff) -> None:
    pExistLinker = m_queue.GetFirst()
    if pExistLinker == None:
        return

    pObjectMsg = pExistLinker.m_pObjectMsg
    if pObjectMsg == None:
        return

    pObjectMsg.m_dwTime = UnsignedSafeDecrease<DWORD>(pObjectMsg.m_dwTime, dwTickDiff)
