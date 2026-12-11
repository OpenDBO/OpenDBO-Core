# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/FlashNotifyGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/FlashNotifyGui.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: FlashNotifyGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2007. 11. 21
# Abstract		:
#
# Desc			: 알림 메세지에 따라 지정된 플래쉬 파일을 읽어들여 표시한다

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

class CFlashNotifyGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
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

    def LoadFlash(self, acFileName, bFrameCallback=False) -> "RwBool": ...
    def LocateComponent(self) -> "VOID": ...
    def FinishFlash(self) -> "VOID": ...

    def OnMovieEnd(self, pComponent) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotMovieEnd: "gui.CSlot" = None

    self.m_pFlashBackground: "gui.CFlash" = None

    self.m_strSecondFile: "str" = None  #/< 두 번째로 플레이 될 파일의 이름
    self.m_bFinishNotify: "RwBool" = None
