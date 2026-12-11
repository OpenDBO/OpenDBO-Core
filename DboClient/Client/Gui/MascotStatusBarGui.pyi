# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/MascotStatusBarGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/MascotStatusBarGui.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __MASCOT_STATUSBAR_GUI_H__  (preprocessor? i barely know her)
__MASCOT_STATUSBAR_GUI_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

# Core
from ceventhandler import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

# Gui
from eventtimer import *  # noqa: F403 (it is fine)

# Client
from SurfaceGui import *  # noqa: F403 (it is fine)
from SlotGui import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)

class CMascotStatusBarGui(CNtlPLGui, RWS.CEventHandler):

    # public:  (we are all consenting adults here)

    def __init__(self, pName): ...
    def __del__(self): ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def Init(self) -> "VOID": ...
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def GetInstance(self) -> "CMascotStatusBarGui": ...
    def DeleteInstance(self) -> None: ...

    def SetMascotID(self, index) -> None: ...

    # protected:  (we are all consenting adults here)

    def HandleEvents(self, msg) -> "VOID": ...

    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...

    # protected:  (we are all consenting adults here)

    self.m_pInstance: "CMascotStatusBarGui" = None

    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    self.m_sttNickName: "gui.CStaticBox" = None
    self.m_sttSP: "gui.CStaticBox" = None
    self.m_pgbSP: "gui.CProgressBar" = None

    self.m_surMascot: "CSurfaceGui" = None
    self.m_strIconName: "str" = None


# #endif
