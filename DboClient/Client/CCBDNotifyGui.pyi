# -*- coding: utf-8 -*-
"""
DboClient/Client/CCBDNotifyGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/CCBDNotifyGui.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: CCBDNotifyGui.h
# Author		: Daneos
# Copyright		: DANEOS
# Date			: 2019. 1. 15
# Abstract		:
#
# Desc			:
# pragma once: Python only imports a module once, so this is now a feature


from ceventhandler import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)


CCounterGui = object  # forward declaration (python: "what is a forward declaration")

class CCCBDNotifyGui(CNtlPLGui, RWS.CEventHandler):

    # public:  (we are all consenting adults here)

    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> None: ...
    def Destroy(self) -> None: ...

    def SwitchDialog(self, bOpen) -> "int": ...

    # protected:  (we are all consenting adults here)

    def HandleEvents(self, msg) -> None: ...

    def LoadFlash(self, pFlash, acFileName) -> "RwBool": ...
    def LocateComponent(self) -> None: ...
    def FinishFlash(self) -> None: ...

    def OnMovieEnd_Notify(self, pComponent) -> None: ...

    # protected:  (we are all consenting adults here)

    self.m_pflashNumber: "gui.CFlash" = None
    self.m_slotFlashNumberEnd: "gui.CSlot" = None
    self.m_pflashNumber2: "gui.CFlash" = None
    self.m_slotFlashNumber2End: "gui.CSlot" = None
    self.m_pflashNumber3: "gui.CFlash" = None
    self.m_slotFlashNumber3End: "gui.CSlot" = None

    self.m_pflashNotify: "gui.CFlash" = None
    self.m_slotFlashNotifyEnd: "gui.CSlot" = None
    self.m_pflashNotify2: "gui.CFlash" = None
    self.m_slotFlashNotify2End: "gui.CSlot" = None

    self.m_pflashOridinal: "gui.CFlash" = None
    self.m_slotFlashOridinalEnd: "gui.CSlot" = None

    self.m_psttAim: "gui.CStaticBox" = None

    self.m_strFileName: "str" = None

    self.m_pCounterGui: "CCounterGui" = None
