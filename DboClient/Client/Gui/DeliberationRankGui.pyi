# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DeliberationRankGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DeliberationRankGui.h` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DeliberationRankGui.h
# Author		: Hong Sungbock
# Copyright		: (주)NTL
# Date			: 2009. 8. 18
# Abstract		: DBO contract gui.
#
# Desc          : GUI class for displaying the degree of deliberation
#
# 1. Display on title screen
# 2. Displayed for a short period of time during the game

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)


class CDeliberationRankGui(CNtlPLGui):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self, bGameStage) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def HandleEvents(self, msg) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass

    def LocateComponent(self, iWidth, iHeight) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotMove: "gui.CSlot" = None
    self.m_bGameStage: "RwBool" = None



class CDeliberationRankContainer(RWS.CEventHandler):
    @dataclass  # was a struct
    class sALARM_INFO:
        self.bGameStage: "RwBool" = None
        self.fElapsed: "RwReal" = None
        self.fShowTime: "RwReal" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...

    def CreateGui(self) -> "VOID": ...
    def DestroyGui(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pDeliberationRank: "CDeliberationRankGui" = None

    self.m_tALARM_INFO: "sALARM_INFO" = None
