# -*- coding: utf-8 -*-
"""
DboClient/Client/EventMachineSideViewGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/EventMachineSideViewGui.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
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
# \brief HLS event slot machine side view
class CEventMachineSideViewGui(CSideViewBase, RWS.CEventHandler):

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

    def SetText(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)

    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotResize: "gui.CSlot" = None

    self.m_stbViewName: "gui.CStaticBox" = None

    self.m_BackPanel: "CWindowby3" = None
