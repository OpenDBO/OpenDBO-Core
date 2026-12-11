# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DiceManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DiceManager.h` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DiceManager.h
# Author		: Hong Sungbock
# Copyright		: (주)NTL
# Date			: 2008. 5. 26
# Abstract		: Dbo dice manager
#
# Desc         :

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)

CDiceGui = object  # forward declaration (python: "what is a forward declaration")

class eDiceWorkID(IntEnum):
    DICE_WORKD_ID_ACTION = auto()
    DICE_WORKD_ID_BUDOKAI_TENKAICHI_SELECT_WINNER = auto()
    DICE_WORKD_ID_PARTY_INVEN_DICE = auto()

    NUM_DICE_WORK_ID = auto()

    INVALID_DICE_WORK_ID = auto()

dDICE_FUNCTION_NONE = (0x00)
dDICE_FUNCTION_DISABLE_CLOSE_BUTTON = (0x01)
dDICE_FUNCTION_DISABLE_CLICK_DICE = (0x02)


class CDiceManager(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    MAP_DICEGUI = dict

    def GetInstance(self) -> "CDiceManager": ...

    def CreateInstance(self) -> "RwBool": ...
    def DeleteInstance(self) -> "VOID": ...

    def __init__(self, pName): ...
    def __del__(self): ...

    def Close(self, byWorkID) -> "VOID": ...

    def Cancel(self, byWorkID) -> "VOID": ...
    def CancelAll(self) -> "VOID": ...

    def LineUpDice(self) -> "VOID": ...  #/< 현재 화면에 보이는 주사위의 위치를 정렬한다

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def IsActiveWorkID(self, byWorkID) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    def __init__(self): ...
    def HandleEvents(self, msg) -> "VOID": ...

    def OnMove(self, iOldX, iOldY) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CDiceManager" = None

    self.m_slotMove: "gui.CSlot" = None

    self.m_mapDiceGui: "MAP_DICEGUI" = None

def GetDiceManager() -> "CDiceManager":
    return CDiceManager.GetInstance()
