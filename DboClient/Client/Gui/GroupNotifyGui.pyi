# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GroupNotifyGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/GroupNotifyGui.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: GroupNotifyGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 11. 5
# Abstract		:
#
# Desc			: 어떠한 커뮤니티 그룹 안에서 일정 권한 이상을 가진 사람이
# 다른 그룹원에게 알림 메세지를 보낼 때 사용

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

class CGroupNotifyGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def Update_FadeIn(self) -> "VOID": ...
    def Update_Idle(self) -> "VOID": ...
    def Update_FadeOut(self) -> "VOID": ...

    def PositionAlign(self, iScreenWidth, iScreenHeight) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pMessageStatic: "gui.CStaticBox" = None

    self.m_fElapsedTime: "RwReal" = None
    def VOID(self, m_pStateUpdate): ...
