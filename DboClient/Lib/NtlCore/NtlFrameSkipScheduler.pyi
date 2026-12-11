# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlFrameSkipScheduler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlFrameSkipScheduler.h` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlFrameSkipShceduler.h
# Author		: HyungSuk,Jang
# Copyright	: (주)NTL
# Date			: 2009. 6. 09
# Abstract		:
#
# Desc         :
#
# #ifndef __NTL_FRAMESKIP_SCHEDULER_H_  (preprocessor? i barely know her)
__NTL_FRAMESKIP_SCHEDULER_H_ = True

MAX_FRAME_SKIP_GROUP_NUM = 30
INVAID_HFRAMESKIPID = -1

HFRAMESKIPID = RwInt32
ListFrameSkipHandle = list

class CNtlFrameSkipGroup:
    # private:  (we are all consenting adults here)

    self.m_iNum: "RwInt32" = None
    self.m_iGroupId: "RwInt32" = None
    self.m_hStartId: "HFRAMESKIPID" = None
    self.m_arrMark = [None] * MAX_FRAME_SKIP_GROUP_NUM  # was RwChar[MAX_FRAME_SKIP_GROUP_NUM]


    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def SetGroupId(self, iGroupId, hStartId) -> None: ...
    def GetGroupId(self) -> "RwInt32": ...

    def AddHandle(self, h) -> None: ...
    def RemoevHandle(self, h) -> None: ...
    def GetCount(self) -> "RwInt32": ...


class CNtlFrameSkipScheduler:
    # private:  (we are all consenting adults here)

    MapFrameSkipGroup = dict>
    MapFrameUpdateGroup = dict

    self.m_iMaxId: "RwInt32" = None
    self.m_iScheduleCount: "RwInt32" = None
    self.m_hQueue: "ListFrameSkipHandle" = None
    self.m_mapSkipGroup: "MapFrameSkipGroup" = None
    self.m_itCurr: "MapFrameSkipGroup.iterator" = None
    self.m_mapUpdateGroup: "MapFrameUpdateGroup" = None

    # private:  (we are all consenting adults here)

    def MakeGroupId(self, h) -> "RwInt32": ...
    def GetStartFrameSkipId(self, iGroupId) -> "RwInt32": ...
    def FindSkipGroup(self, h) -> "CNtlFrameSkipGroup": ...
    def RemoveGroup(self, pGroup) -> None: ...
    def GetFpsScheduleCount(self, fFps) -> "RwInt32": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fFps) -> None: ...
    def AddScheduler(self) -> "HFRAMESKIPID": ...
    def RemoveFrameSkip(self, h) -> None: ...

    def SetFpsScheduleCount(self, iCount) -> None: ...
    def IsFrameSkip(self, h) -> "RwBool": ...

# #endif
