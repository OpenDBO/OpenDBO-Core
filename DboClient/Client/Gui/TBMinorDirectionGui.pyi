# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBMinorDirectionGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TBMinorDirectionGui.h` (106 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: TBMinorDirectionGui.h
# Desc: 천하제일 무도회 예선 연출 Gui
#
# 2008.09.18 Peessi@hitel.net
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __TB_MINOR_DIRECTION_GUI_H__  (preprocessor? i barely know her)
__TB_MINOR_DIRECTION_GUI_H__ = True

from NtlBudokai import *  # noqa: F403 (it is fine)
from TBCommonDirectionGui import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class stENDINFO(stCOMMONINFO):
    def __init__(self, NULL):
        pass

    self.pflaEnd: "gui.CFlash" = None
    self.rtOriginalEnd: "CRectangle" = None

    def Create(self, pEnd) -> "VOID": ...
    def Destroy(self, arg1) -> "VOID": ...
    def Update(self, fElapsedTime) -> "VOID": ...
    def StartMovie(self, arg1) -> "VOID": ...
    def EndMovie(self, arg1) -> "VOID": ...
    def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID": ...

    self.slotMovieEnd: "gui.CSlot" = None

    def OnEndMovieEnd(self, pComponent) -> "VOID": ...

@dataclass  # was a struct
class stWINNERINFO(stCOMMONINFO):
    def __init__(self, NULL):
        pass

    self.pflaWinner: "gui.CFlash" = None
    self.pstbWinnerName: "gui.CStaticBox" = None
    self.rtOriginalWinner: "CRectangle" = None

    def Create(self, pWinner, pWinnerName) -> "VOID": ...
    def Destroy(self, arg1) -> "VOID": ...
    def Update(self, fElapsedTime) -> "VOID": ...
    def SetWinnerName(self, wszWinner) -> "VOID": ...
    def StartMovie(self, arg1) -> "VOID": ...
    def EndMovie(self, arg1) -> "VOID": ...
    def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID": ...

    self.slotWinnerMovieEnd: "gui.CSlot" = None
    self.slotWinnerFSCallBack: "gui.CSlot" = None

    def OnWinnerMovieEnd(self, pComponent) -> "VOID": ...
    def OnWinnerFSCallBack(self, szCommand, szArgs) -> "VOID": ...

class CTBMinorDirectionGui(CTBCommonDirectionGui):
    # public:  (we are all consenting adults here)
    #! Enum
    class FLASHID(IntEnum):
        WAIT = auto()
        TITLE = auto()
        READYSTART = auto()

    #! Constructor and Destructor
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    #! Attibutes

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    #! Implementation
    def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID": ...

    #! CallBack
    def OnWinnerMovieEnd(self, pComponent) -> "VOID": ...
    #VOID	OnTitleMovieEnd( gui::CComponent* pComponent );

    #! Timer CallBack
    def OnStartDice(self, arg1) -> "VOID": ...
    def OnShowDiceResult(self, arg1) -> "VOID": ...

    self.m_slotWinnerMovieEnd: "gui.CSlot" = None
    #gui::CSlot			m_slotTitleMovieEnd;

    #! Variables
    self.m_stEnd: "stENDINFO" = None
    self.m_stWinner: "stWINNERINFO" = None

    #! Timer
    self.m_hDiceWinnerSelectTimer: "CTimerHandle" = None  # 추첨상태에서 주사위가 던져지기 까지의 시간.
    self.m_hDiceWinnerShowTimer: "CTimerHandle" = None  # 추첨상태에서 주사위의 결과가 보여지는 시간.

    #! SelectionData
    self.m_WinnerTeam: "TEAMTYPE" = None
    self.m_bySelectionCount: "RwUInt8" = None
    self.m_aSelectionData = [None] * BUDOKAI_MAX_MINORMATCH_TEAM_COUNT  # was sMINORMATCH_SELECTION_DATA[BUDOKAI_MAX_MINORMATCH_TEAM_COUNT]

# #endif //__TB_MAJOR_DIRECTION_GUI_H__
