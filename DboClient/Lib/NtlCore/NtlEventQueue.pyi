# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlEventQueue.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlEventQueue.h` (141 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlEventQueue.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 08. 09
# Abstract		: Simulation layer event queue.
#
# Desc         :
#

# #ifndef __NTL_EVENT_QUEUE_H__  (preprocessor? i barely know her)
__NTL_EVENT_QUEUE_H__ = True

import list  # surely this is on PyPI
from ceventhandler import *  # noqa: F403 (it is fine)

#
# \ingroup Client
# simulation layer event queue slot.
#
class CNtlEventQueueSlot:
    # private:  (we are all consenting adults here)

    class AnonymousEnum2100(IntEnum):
        MAX_EVENT_DATA_LEN = 4096

    # public:  (we are all consenting adults here)

    self.m_fDelayTime: "RwReal" = None
    /**< event delay time */
    self.m_fCurrTime: "RwReal" = None
    /**< event current time */
    self.m_Msg: "RWS.CMsg" = None
    /**< event message */
    self.m_iDataLen: "RwInt32" = None
    /**< event data length */
    self.m_chData = [None] * MAX_EVENT_DATA_LEN  # was RwChar[MAX_EVENT_DATA_LEN]
    /**< event data buffer */

    self.m_pFreeList: "RwFreeList" = None

    # public:  (we are all consenting adults here)

    def __init__(self, Msg, pData, iDataLen, fDelayTime): ...
    #
    # memory pool을 사용하여 SEventData 메모리를 할당하는 함수.
    # renerware의 RwFreeList를 사용하고 있다.
    def AllocFreeList(self) -> "RwBool": ...
    def FreeFreeList(self) -> None: ...

    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

#
# \ingroup Client
# simulation layer event queue.
#

class CNtlEventQueue:
    # public:  (we are all consenting adults here)

    class AnonymousEnum1731(IntEnum):
        MAX_EVENT_QUEUE_FILTER = 10

    # private:  (we are all consenting adults here)

    list m_listBuffer
    /**< event list */
    self.m_msgFileter = [None] * MAX_EVENT_QUEUE_FILTER  # was RWS.CMsg[MAX_EVENT_QUEUE_FILTER]
    self.m_iFilterNum: "RwUInt32" = None

    self.m_pFreeList: "RwFreeList" = None
    /**< event data memory pool */

    # public:  (we are all consenting adults here)

    #
    # Default constructor for event queue
    #
    def __init__(self): ...

    #
    # Virtual destructor for event queue
    #
    def __del__(self): ...

    #
    # class의 멤버 접근은 이 함수를 사용한다.
    #
    def GetInstance(self) -> "CNtlEventQueue": ...

    #
    # create 함수.
    # \return create에 성공하면 TRUE, 실패하면 FALSE
    # \see Destroy
    def Create(self) -> "RwBool": ...

    #
    # destroy 함수.
    # \see Create
    def Destroy(self) -> None: ...

    #
    # event를 queue에 push하는 함수.
    # \return push에 성공하면 TRUE, 실패하면 FALSE
    # \param &Msg event message data
    # \param *pData event data data
    # \param iDataLen event data length
    # \param fDelayTime event process delay time
    def Push(self, Msg, pData, iDataLen, fDelayTime) -> "RwBool": ...

    #
    # queue에 쌓인 event를 처리하는 함수.
    # \param fElapsed delta time
    def Process(self, fElapsed) -> None: ...

    #
    # queue에 쌓인 event를 filtering 한다.
    # \param fElapsed delta time
    def CurrentProcessFilterMsg(self, id) -> None: ...

    #
    # queue에 쌓인 event를 filtering 한다.
    # \param fElapsed delta time
    def IsFilterMsg(self, msg) -> "RwBool": ...


def PostMsg(Msg, pData, iDataLen, fDelayTime=0.0) -> None: ...
def EventQueueCurrentProcessFilterMsg(id) -> None: ...

# #endif
