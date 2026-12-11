# -*- coding: utf-8 -*-
"""
DboClient/Client/DwcSideIconGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/DwcSideIconGui.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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
from SideIconGui import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)

#
# \ingroup Client
# \brief Dragon World Challenge side icon (tw CDwcSideIconGui, DWC_SideIcon.frm)
# tells about a new card or a new admission condition, opens the challenge
class CDwcSideIconGui(CSideIconBase, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def OnIconButtonClicked(self, pComponent) -> "VOID": ...
    def OnSideViewClosed(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...
    def OnMouseEnter(self, pComponent) -> None: ...
    def OnMouseLeave(self, pComponent) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_slotIconButton: "gui.CSlot" = None
    self.m_slotMouseEnter: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_pbtnIcon: "gui.CButton" = None

#
# \ingroup Client
# \brief Dragon World Challenge side view (tw CDwcSideViewGui, DWCsideView.frm)
class CDwcSideViewGui(CSideViewBase):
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
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    self.m_BackPanel: "CWindowby3" = None
    self.m_pstbViewName: "gui.CStaticBox" = None
