# -*- coding: utf-8 -*-
"""
DboClient/Tool/PatchServerManager/EventSys.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/PatchServerManager/EventSys.h` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: EventSys.h
# Author		:
# Copyright		: (주) NTL
# Date			:
# Abstract		:
#
# Desc          :
#


# pragma once: Python only imports a module once, so this is now a feature


from EventDef import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CEventBase
#
#////////////////////////////////////////////////////////////////////////


class CEventBase:
    # public:  (we are all consenting adults here)
    def __del__(self):
        return

    # public:  (we are all consenting adults here)
    @abstractmethod
    def MessageProc(self, eMsg, pData) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
# CEventSys
#
#////////////////////////////////////////////////////////////////////////


class CEventSys:
    # public:  (we are all consenting adults here)
    listdef_CalleeList = list

    @dataclass  # was a struct
    class sPOST_MSG_DATA:
        self.eMsg: "eEVENT" = None
        self.pData: "sEVENT_DATA_BASE" = None
    listdef_PostMsgList = list

    # protected:  (we are all consenting adults here)
    self.m_defCalleeList: "listdef_CalleeList" = None
    self.m_defPostMsgDataList: "listdef_PostMsgList" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Create(self) -> "bool": ...
    def Delete(self) -> None: ...
    def Update(self) -> None: ...

    def Attach(self, pCallee) -> None: ...
    def Detach(self, pCallee) -> None: ...

    def SendEvent(self, eMsg, pData) -> None: ...
    def PostEvent(self, eMsg, pData) -> None: ...
