# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ActionNotifyGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/ActionNotifyGui.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: ActionNotifyGui.h
# Desc: Action Notify. 3줄
#
# 2007.02.14 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __ACTION_NOTIFY_GUI_H__  (preprocessor? i barely know her)
__ACTION_NOTIFY_GUI_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)

class CActionNotifyItem:
    # public:  (we are all consenting adults here)
    #! Enum
    class FADESTATE(IntEnum):
        NONE = auto()
        FADE_IN = auto()
        SHOW = auto()
        FADE_OUT = auto()
    class MOVESTATE(IntEnum):
        STOP = auto()
        MOVE = auto()

    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    def SetStaticBox(self, pStaticBox) -> "VOID": ...
    def GetLine(self, arg1) -> "RwInt32":
        return m_nLine
    def GetFadeState(self, arg1) -> "RwInt32":
        return m_eFadeState

    def Update(self, fElapsedTime) -> "RwBool": ...

    def SetText(self, pText, nLine) -> "VOID": ...
    def Move(self, ucLine) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implements
    def SetFadeState(self, nFadeState) -> "VOID": ...
    def GetYPos(self, nLine) -> "RwInt32": ...

    #! Variable
    self.m_pstbActionText: "gui.CStaticBox" = None

    self.m_fCurrentFadeTime: "RwReal" = None
    self.m_fCurrentMoveTime: "RwReal" = None
    self.m_nLine: "RwInt32" = None
    self.m_nNewYPos: "RwInt32" = None
    self.m_nOldYPos: "RwInt32" = None
    self.m_eFadeState: "RwInt32" = None
    self.m_eMoveState: "RwInt32" = None

class CActionNotifyGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! enum
    class AnonymousEnum7613(IntEnum):
        MAXLINE = 3

    #! Constructor & Desturctor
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
    #! Implementation
    def PositionAlign(self, nScreenWidth, nScreenHeight) -> "VOID": ...

    #! Variables
    self.m_ActionNotifyItem = [None] * MAXLINE  # was CActionNotifyItem[MAXLINE]

# #endif//__ACTION_NOTIFY_GUI_H__
