# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TutorialConfirmGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TutorialConfirmGui.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: TutorialGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 5. 11
# Abstract		:
#
# Desc			: 튜토리얼중 유저가 목표를 달성했을 때 나온다

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)


class CTutorialConfirmGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sShowHide:
        self.fRemainTime: "RwReal" = None
        self.fElapsedTime: "RwReal" = None
        self.bShow: "RwBool" = None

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

    def LoadFlash(self, acFileName) -> "RwBool": ...
    def LocateComponent(self) -> "VOID": ...
    def FinishFlash(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pflashConfirm: "gui.CFlash" = None

    self.m_ShowHide: "sShowHide" = None
    RwInt32 m_iOffsetX, m_iOffsetY
