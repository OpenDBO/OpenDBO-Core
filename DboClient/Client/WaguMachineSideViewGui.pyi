# -*- coding: utf-8 -*-
"""
DboClient/Client/WaguMachineSideViewGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/WaguMachineSideViewGui.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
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

# dbo
from Windowby3 import *  # noqa: F403 (it is fine)
from SideIconGui import *  # noqa: F403 (it is fine)
from DBOEvent import *  # noqa: F403 (it is fine)

#
# \ingroup Client
# \brief HLS slot machine (wagu/event) side view
class CWaguMachineSideViewGui(CSideViewBase, RWS.CEventHandler):

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def OnPressESC(self) -> "VOID": ...
    def OnSideViewOpen(self, pData) -> "VOID": ...
    def OnSideViewClose(self) -> "VOID": ...
    def OnSideViewLocate(self, rectSideIcon) -> "VOID": ...

    # protected:  (we are all consenting adults here)

    def HandleEvents(self, msg) -> "VOID": ...
    def LocateComponent(self) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnResize(self, iOldW, iOldH) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)

    self.m_BackPanel: "CWindowby3" = None  #/< background

    self.m_stbViewName: "gui.CStaticBox" = None

    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotResize: "gui.CSlot" = None
