# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlEventQueue.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/NtlEventQueue.cpp` (183 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlcore import *  # noqa: F403 (it is fine)
from NtlEventQueue import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

RwFreeList* CNtlEventQueueSlot.m_pFreeList = 0


def __init__(self, Msg, pData, iDataLen, fDelayTime):
    NTL_PRE(pData)
    NTL_ASSERT( iDataLen < MAX_EVENT_DATA_LEN, "iDataLen >= Event Queue MAX_EVENT_DATA_LEN")

    m_fCurrTime = 0.0
    m_fDelayTime = fDelayTime
    m_Msg = Msg
    m_iDataLen = iDataLen
    memcpy(m_chData, pData, iDataLen)
    m_Msg.pData = m_chData

def AllocFreeList(self) -> "RwBool":
    NTL_FUNCTION("CNtlEventQueueSlot::AllocFreeList")

    NTL_PRE(m_pFreeList == 0)

    iBlockSize = 50

    m_pFreeList = RwFreeListCreate(len(CNtlEventQueueSlot), iBlockSize, 16, rwMEMHINTDUR_GLOBAL)

    RWS_ASSERT(m_pFreeList, "failed to allocate free list")

    NTL_RETURN(True)

def FreeFreeList(self) -> None:
    NTL_FUNCTION("CNtlEventQueueSlot::FreeFreeList")

    if m_pFreeList:
        RwFreeListDestroy(m_pFreeList)
        m_pFreeList = 0

    NTL_RETURNVOID()

def new(size) -> "void* CNtlEventQueueSlot.operator":
    NTL_FUNCTION("CNtlEventQueueSlot::operator new")

    NTL_ASSERT(m_pFreeList, "System not initialized, need to call 'AllocFreeList'")

    NTL_RETURN(RwFreeListAlloc(m_pFreeList, rwMEMHINTDUR_GLOBAL))

def delete(pObj) -> "void CNtlEventQueueSlot.operator":
    NTL_ASSERT(m_pFreeList, "System not initialized, need to call 'AllocFreeList'")

    if pObj:
        RwFreeListFree(m_pFreeList, pObj)

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_iFilterNum = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetInstance(self) -> "CNtlEventQueue":
    EventQueue: "CNtlEventQueue" = None
    return &EventQueue

def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlEventQueue::Create")

    if not CNtlEventQueueSlot.AllocFreeList():
        NTL_RETURN(False)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlEventQueue::Destroy")

    CNtlEventQueueSlot.FreeFreeList()

    NTL_RETURNVOID()

def Push(self, Msg, pData, iDataLen, fDelayTime) -> "RwBool":
    NTL_FUNCTION("CNtlEventQueue::Push" )

    pEventSlot = NTL_NEW CNtlEventQueueSlot(Msg, pData, iDataLen, fDelayTime)

    m_listBuffer.push_back(pEventSlot)

    NTL_RETURN(True )

def Process(self, fElapsed) -> None:
    NTL_FUNCTION("CNtlEventQueue::Process" )

    list.iterator it
    while True:  # was: for(it = m_listBuffer.begin(); it != m_listBuffer.end();)  TODO(snake): figure out what this loop does
        pEventSlot = (*it)
        pEventSlot.m_fCurrTime += fElapsed

        if pEventSlot.m_fCurrTime >= pEventSlot.m_fDelayTime:
            if not IsFilterMsg(pEventSlot.m_Msg):
                SendMsg(pEventSlot.m_Msg)

            it = m_listBuffer.erase(it)

            NTL_DELETE( pEventSlot )
        else:
            it += 1

    m_iFilterNum = 0

    NTL_RETURNVOID()


def CurrentProcessFilterMsg(self, id) -> None:
    NTL_ASSERT(m_iFilterNum < 10, "CNtlEventQueue::CurrentProcessFilterMsg")

    m_msgFileter[m_iFilterNum].Id = id
    m_iFilterNum += 1

def IsFilterMsg(self, msg) -> "RwBool":
    if m_iFilterNum == 0:
        return False

    for i in range(0, m_iFilterNum):
        if m_msgFileter[i].Id == msg.Id:
            return True

    return False


def PostMsg(Msg, pData, iDataLen, fDelayTime=0.0*/) -> None:
    CNtlEventQueue.GetInstance().Push(Msg, pData, iDataLen, fDelayTime)

def EventQueueCurrentProcessFilterMsg(id) -> None:
    CNtlEventQueue.GetInstance().CurrentProcessFilterMsg(id)
