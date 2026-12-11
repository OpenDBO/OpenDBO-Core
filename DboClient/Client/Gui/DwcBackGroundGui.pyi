# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DwcBackGroundGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DwcBackGroundGui.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DwcBackGroundGui.h
# Abstract		: Dragon World Challenge curtain
#
# Desc			: port of the tw CDwcBackGroundGui (Backboard.frm, dialog 0x4A)
# the curtain flash over the screen when the avatar arrives in a
# dwc world, it takes no input

# #ifndef __DWC_BACKGROUND_GUI_H__  (preprocessor? i barely know her)
__DWC_BACKGROUND_GUI_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

class CDwcBackGroundGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def LocateComponent(self, arg1) -> "VOID": ...
    def OnMovieEnd(self, pComponent) -> "VOID": ...

    self.m_slotMovieEnd: "gui.CSlot" = None

    self.m_pflaCurtain: "gui.CFlash" = None

# #endif//__DWC_BACKGROUND_GUI_H__
