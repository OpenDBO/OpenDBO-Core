# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DoRepairSideIconGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DoRepairSideIconGui.h` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: DoRepairSideIconGui.h
# Desc: Rank Battle Side Icon
#
# 2007.8.14 Peessi@hitel.net
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __DO_REPAIR_SIDE_ICON_GUI_H__  (preprocessor? i barely know her)
__DO_REPAIR_SIDE_ICON_GUI_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)
from SideIconGui import *  # noqa: F403 (it is fine)

class DoRepairSideState(IntEnum):
    DOREPAIR_STATE_NONE = 0x00
    DOREPAIR_STATE_FIX = 0x01
    DOREPAIR_STATE_EXTEND = 0x02

class CDoRepairSideIconGui(CSideIconBase, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...
    def Update(self, fElapsedTime) -> "VOID": ...

    def OnSideViewClosed(self, arg1) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...

    def OnIconButtonClicked(self, pComponent) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...

    self.m_slotIconButtonClicked: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    self.m_pbtnIcon: "gui.CButton" = None
    self.m_feEffect: "gui.CFlickerEffect" = None

class CDoRepairSideViewGui(CSideViewBase):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def OnPressESC(self, arg1) -> "VOID": ...
    def OnSideViewOpen(self, pData) -> "VOID": ...
    def OnSideViewClose(self, arg1) -> "VOID": ...
    def OnSideViewLocate(self, rtSideIcon) -> "VOID": ...

    # private:  (we are all consenting adults here)

    def OnClickClose(self, pComponent) -> "VOID": ...

    self.m_slotClose: "gui.CSlot" = None

    self.m_pbtnClose: "gui.CButton" = None
    self.m_pstbInfo: "gui.CStaticBox" = None

# #endif//__DO_REPAIR_SIDE_ICON_GUI_H__
