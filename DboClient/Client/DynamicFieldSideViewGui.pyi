# -*- coding: utf-8 -*-
"""
DboClient/Client/DynamicFieldSideViewGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/DynamicFieldSideViewGui.h` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Goku would have wanted this.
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
from DboEvent import *  # noqa: F403 (it is fine)

#
# \ingroup Client
# \brief Dynamic Field (World Boss event) side view
#
# Tooltip of CDynamicFieldSideIconGui. Shows the kill counter progress (or the remaining boss event time)
# and whether the avatar already has the world boss quest.
class CDynamicFieldSideViewGui(CSideViewBase, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    def OnPressESC(self) -> "VOID": ...
    def OnSideViewOpen(self, pData) -> "VOID": ...
    def OnSideViewClose(self) -> "VOID": ...
    def OnSideViewLocate(self, rectSideIcon) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...

    def LocateComponent(self) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...

    def CreateStaticBox(self, nY, uiTextStyle, nFontHeight, color, nX=0) -> "gui.CStaticBox": ...

    def RefreshProgressText(self) -> "VOID": ...
    def RefreshQuestText(self) -> "VOID": ...

    def HasDynamicFieldQuest(self) -> "bool": ...

    # protected:  (we are all consenting adults here)
    self.m_BackPanel: "CWindowby3" = None

    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    self.m_pstbTitle: "gui.CStaticBox" = None
    self.m_pstbProgress: "gui.CStaticBox" = None  #/< progress percent
    self.m_pstbMapInfo: "gui.CStaticBox" = None
    self.m_pstbCount: "gui.CStaticBox" = None  #/< cur / max kills, or remaining time while bosses are out
    self.m_pstbInfo1: "gui.CStaticBox" = None
    self.m_pstbInfo2: "gui.CStaticBox" = None
    self.m_pstbQuest: "gui.CStaticBox" = None

    self.m_sCount: "SDboEventDynamicFieldCount" = None  #/< last status received from the server
    self.m_fRemainEventTime: "RwReal" = None  #/< seconds left of the boss event (client side countdown)
    self.m_nShownEventSecs: "RwInt32" = None  #/< last displayed countdown value
