# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/HelpWindowGuiByEvent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/HelpWindowGuiByEvent.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# tw: plays a tutorial flash while the avatar has a buff from one of the flight practice scrolls
# (the flight quests give them), the buff ending or the movie ending closes it
class CHelpWindowGuiByEvent(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...
    def Update(self, fElapsed) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def LoadFlash(self, pcFileName) -> "RwBool": ...
    def LocateComponent(self) -> "VOID": ...
    def CloseFlash(self) -> "VOID": ...

    def OnMovieEnd(self, pComponent) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotMovieEnd: "gui.CSlot" = None

    self.m_pFlash: "gui.CFlash" = None

    self.m_byBuffIndex: "RwUInt8" = None  #/< buff the flash belongs to, our buff drop event has no table index
