# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBFinalDirectionGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TBFinalDirectionGui.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: TBFinalDirectionGui.h
# Desc: 천하제일 무도회 본선 연출 Gui
#
# 2008.07.04 Peessi@hitel.net
# 2008.09.18 Peessi@hitel.net 거의 엎음.
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __TB_FINAL_DIRECTION_GUI_H__  (preprocessor? i barely know her)
__TB_FINAL_DIRECTION_GUI_H__ = True

from TBCommonDirectionGui import *  # noqa: F403 (it is fine)

class CTBFinalDirectionGui(CTBMainCommonDirectionGui):
    # public:  (we are all consenting adults here)
    #! Enum
    class FLASHID(IntEnum):
        WAIT = auto()
        TITLE = auto()
        ROUNDSTART = auto()
        WINLOSE = auto()
        FINALTITLE = auto()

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

    # private:  (we are all consenting adults here)
    #! Implementation
    def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID": ...

    #! CallBack
    #VOID	OnTitleMovieEnd( gui::CComponent* pComponent );
    #VOID	OnFinalTitleMovieEnd( gui::CComponent* pComponent );
    #VOID	OnWinLoseMovieEnd( gui::CComponent* pComponent );

    #gui::CSlot			m_slotTitleMovieEnd;
    #gui::CSlot			m_slotFinalTitleMovieEnd;
    #gui::CSlot			m_slotWinLoseMovieEnd;

    self.m_fTempAwardBeginTime: "RwReal" = None

# #endif //__TB_FINAL_DIRECTION_GUI_H__
