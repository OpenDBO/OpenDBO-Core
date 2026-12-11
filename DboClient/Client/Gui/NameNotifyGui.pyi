# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/NameNotifyGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/NameNotifyGui.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NameNotifyGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 11. 5
# Abstract		:
#
# Desc			: 어떠한 대화중에 아바타의 이름이 포함되어 있음을 알려준다

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# trigger
from DboTSCoreDefine import *  # noqa: F403 (it is fine)

# dbo
from NumberGui import *  # noqa: F403 (it is fine)


class CNameNotifyGui(CNtlPLGui, RWS.CEventHandler):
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
