# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TerritoryNotifyGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TerritoryNotifyGui.h` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: TerritoryNotifyGui.h
# Desc:
#
# 2007.02.14 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __TERRITORY_NOTIFY_GUI_H__  (preprocessor? i barely know her)
__TERRITORY_NOTIFY_GUI_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)

class CTerritoryNotifyGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Enum
    class STATE(IntEnum):
        NONE = auto()
        FADE_IN = auto()
        SHOW = auto()
        FADE_OUT = auto()

    #! Constructor & Desturctor
    def __init__(self, arg1): ...
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Init(self, arg1) -> "VOID": ...
    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...
    def Update(self, fElapsed) -> "VOID": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implements
    def Update_None(self, arg1) -> "VOID": ...
    def Update_FadeIn(self, arg1) -> "VOID": ...
    def Update_Show(self, arg1) -> "VOID": ...
    def Update_FadeOut(self, arg1) -> "VOID": ...

    def SetUpdateState(self, eState) -> "VOID": ...

    def PositionAlign(self, nScreenWidth, nScreenHeight) -> "VOID": ...

    #! Variables
    self.m_pmdbNotifyText: "gui.CMDStaticBox" = None

    self.m_fCurrentTime: "RwReal" = None
    self.m_eState: "RwInt32" = None
    self.m_uiNextMapIndex: "RwUInt32" = None

    self.m_strOldZoneName: "str" = None
    self.m_strOldSectorName: "str" = None

    def VOID(self, StateUpdate): ...

# #endif//__TERRITORY_NOTIFY_GUI_H__
