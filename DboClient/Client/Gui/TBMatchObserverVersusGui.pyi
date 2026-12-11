# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBMatchObserverVersusGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TBMatchObserverVersusGui.h` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: TBMatchObserverVersusGui.h
# Author		: Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2008. 11. 24
# Abstract		: 천하제일 무도회 관전자 VS GUI
#
# Desc         :

# #ifndef __TB_MATCH_OBSERVER_VERSUS_GUI_H__  (preprocessor? i barely know her)
__TB_MATCH_OBSERVER_VERSUS_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NumberGui import *  # noqa: F403 (it is fine)

class CTBMatchObserverVersusGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class eVersusType(IntEnum):
        TYPE_INDI = auto()
        TYPE_TEAM = auto()
        TYPE_NUMS = auto()
        INVALID_TYPE = 0xFF

    def __init__(self, pName): ...
    def __del__(self): ...

    # Create & Destroy
    def Create(self) -> "RwBool": ...
    def CreateRedScoreNumber(self) -> "VOID": ...
    def CreateBlueScoreNumber(self) -> "VOID": ...
    def CreateLeftTimeNumber(self) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    # HandleEvents & SwitchDialog
    def HandleEvents(self, msg) -> "VOID": ...

    # Implements
    def SetVersusType(self) -> "VOID": ...
    def SetInterfaceByType(self, byType) -> "VOID": ...
    def SetAdjustPosition(self) -> "VOID": ...
    def SetCurrentScore(self) -> "VOID": ...
    def SetScore(self, byRedScore, byBlueScore) -> "VOID": ...
    def SetTime(self, nTime) -> "VOID": ...

    def SetTimer(self, bPlay, fTime) -> "VOID": ...

    # Callback
    def OnPaint(self) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pPnlRedPanel: "gui.CPanel" = None
    self.m_pPnlBluePanel: "gui.CPanel" = None
    self.m_pStbRedTeam: "gui.CStaticBox" = None
    self.m_pStbBlueTeam: "gui.CStaticBox" = None
    self.m_pPnlScore: "gui.CPanel" = None

    self.m_numRedScore: "CNumberGui" = None
    self.m_numBlueScore: "CNumberGui" = None
    self.m_numLeftTime: "CNumberGui" = None

    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    self.m_byType: "RwUInt8" = None
    self.m_bTimeOn: "RwBool" = None
    self.m_fTime: "RwReal" = None

# #endif
