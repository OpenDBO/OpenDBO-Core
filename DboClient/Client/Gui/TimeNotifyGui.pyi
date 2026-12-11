# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TimeNotifyGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TimeNotifyGui.h` (85 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: TimeNotifyGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 1. 2
# Abstract		:
#
# Desc			: 시간에 관련된 사항을 알린다

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# trigger
from DboTSCoreDefine import *  # noqa: F403 (it is fine)

# dbo
from NumberGui import *  # noqa: F403 (it is fine)


class CTimeNotifyGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class eTimeNotifyType(IntEnum):
        TIME_TYPE_TMQ_QUEST_LIMIT_TIME = auto()
        TIME_TYPE_RANK_BATTLE_LIMIT_TIME = auto()
        TIME_TYPE_BUDOKAI_LIMIT_TIME = auto()

        TIME_TYPE_INVALID = auto()

    class eDisplayType(IntEnum):
        DISPLAY_TYPE_NORMAL = auto()
        DISPLAY_TYPE_WARNING = auto()

        NUM_DISPLAY_TYPE = auto()

    @dataclass  # was a struct
    class sTimeInfo:
        self.byType: "RwUInt8" = None
        self.fElapsed: "RwReal" = None

        self.sTSKey: "sTS_KEY" = None  #/< TSŰ
        self.uiSortType: "RwUInt32" = None  #/< 퀘스트 타입

    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def SetDisplayType(self) -> "VOID": ...
    def LocateComponent(self) -> "VOID": ...

    def OnPaint(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotPaint: "gui.CSlot" = None

    self.m_MinuteNumber = [None] * NUM_DISPLAY_TYPE  # was CNumberGui[NUM_DISPLAY_TYPE]
    self.m_SecondNumber = [None] * NUM_DISPLAY_TYPE  # was CNumberGui[NUM_DISPLAY_TYPE]

    self.m_srfColon = [None] * NUM_DISPLAY_TYPE  # was CSurfaceGui[NUM_DISPLAY_TYPE]

    self.m_TimeInfo: "sTimeInfo" = None

    self.m_byDisplayType: "RwUInt8" = None
