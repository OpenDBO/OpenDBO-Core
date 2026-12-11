# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMEventQueue.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMEventQueue.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlFSMEventQueue.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 2. 14
# Abstract		: FSM event queue class
#
# Desc         :
#


# #ifndef __NTL_FSM_EVENTQUEUE_H__  (preprocessor? i barely know her)
__NTL_FSM_EVENTQUEUE_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)

NLT_FSM_EVENT_DATA_LEN = 1024

class CNtlFSMEventData:
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)

    self.msg: "RWS.CMsg" = None
    self.iDataLen: "RwInt32" = None
    self.chData = [None] * NLT_FSM_EVENT_DATA_LEN  # was RwChar[NLT_FSM_EVENT_DATA_LEN]

#///////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////

class CNtlFSMEventQueue:
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    list m_listEvent

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Push(self, pMsg, pData, iLen) -> None: ...
    def Pop(self) -> "CNtlFSMEventData": ...

    def RemoveAll(self) -> None: ...

    def IsEventExist(self) -> "RwBool": ...

# #endif
