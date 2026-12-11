# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ESCMenuGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/ESCMenuGui.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: ESCMenuGui.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 9. 28
# Abstract		: DBO MessageBox gui.
#
# Desc         :
#

# #ifndef __ESCMENU_GUI_H__  (preprocessor? i barely know her)
__ESCMENU_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)

class CESCMenuGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def OnClickedHelp(self, pComponent) -> "VOID": ...
    def OnClickedOption(self, pComponent) -> "VOID": ...
    def OnClickedChangeChannel(self, pComponent) -> "VOID": ...
    def OnClickedLogOut(self, pComponent) -> "VOID": ...
    def OnClickedGameExit(self, pComponent) -> "VOID": ...

    self.m_slotClickHelp: "gui.CSlot" = None
    self.m_slotClickOption: "gui.CSlot" = None
    self.m_slotClickChangeChannel: "gui.CSlot" = None
    self.m_slotClickLogOut: "gui.CSlot" = None
    self.m_slotClickGameExit: "gui.CSlot" = None

    self.m_pbtnHelp: "gui.CButton" = None
    self.m_pbtnOption: "gui.CButton" = None
    self.m_pbtnChangeChannel: "gui.CButton" = None
    self.m_pbtnLogOut: "gui.CButton" = None
    self.m_pbtnGameExit: "gui.CButton" = None

# #endif
