# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/RBGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/RBGui.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: RBGui.h
# Desc: Rank Battle Gui Group
#       랭크배틀에서만 쓰이는 Gui들의 모음. 동적으로 생성 삭제 된다.
#
# 2007.08.23 Peessi@hitel.net
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __RB_GUI_H__  (preprocessor? i barely know her)
__RB_GUI_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)

CRBResultGui = object  # forward declaration (python: "what is a forward declaration")
CRBBattleInfoGui = object  # forward declaration (python: "what is a forward declaration")
CRBDirectionGui = object  # forward declaration (python: "what is a forward declaration")
CCounterGui = object  # forward declaration (python: "what is a forward declaration")
CResultNarrationGui = object  # forward declaration (python: "what is a forward declaration")

class CRBGui(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Destructor
    def __del__(self, arg1):
        pass

    #! Operation
    def CreateInstance(self, arg1) -> "VOID": ...
    def DeleteInstance(self, arg1) -> "VOID": ...

    def Create(self, arg1) -> "VOID": ...
    def Destroy(self, arg1) -> "VOID": ...

    def SetCounterPosition(self, nScreenHeight) -> "VOID": ...
    def SetCounterTime(self, fTime) -> "VOID": ...
    def HideCounterTime(self, arg1) -> "VOID": ...
    def DirectionMode(self, bDirection) -> "VOID": ...

    #! Access
    def GetInstance(self, arg1) -> "CRBGui": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    #! Variable
    self.m_pResultGui: "CRBResultGui" = None
    self.m_pBattleInfoGui: "CRBBattleInfoGui" = None
    self.m_pDirectionGui: "CRBDirectionGui" = None
    self.m_pCounter: "CCounterGui" = None
    self.m_pResultNarration: "CResultNarrationGui" = None

    self.m_bCreate: "RwBool" = None

    self.m_pInstance: "CRBGui" = None

    #! Prevented default constructor
    def __init__(self, arg1): ...

def GetRBGuiInstance(arg0) -> "CRBGui":
    return CRBGui.GetInstance()

# #endif//__RB_GUI_H__
