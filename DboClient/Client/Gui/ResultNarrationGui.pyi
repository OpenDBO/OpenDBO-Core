# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ResultNarrationGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/ResultNarrationGui.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: ResultNarrationGui.h
# Desc: ResultNarration
#
# 2008.11.14 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __RESULT_NARRATION_GUI_H__  (preprocessor? i barely know her)
__RESULT_NARRATION_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)

class CResultNarrationGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Enum

    #! Constructor & Destructor
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    def Show(self, bShow) -> "VOID": ...

    def SetData(self, szFileName, szMessage) -> "VOID": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def CalcSize(self, nScreenWidth, nScreenHeight) -> "VOID": ...

    #! Callback
    def OnFSCallBack(self, szCommand, szArgs) -> "VOID": ...

    self.m_slotFSCallBack: "gui.CSlot" = None

    #! Variables
    self.m_phbxMessage: "gui.CHtmlBox" = None
    self.m_pflaDirection: "gui.CFlash" = None
    self.m_strFileName: "str" = None

# #endif
