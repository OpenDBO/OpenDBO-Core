# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/RBDirectionGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/RBDirectionGui.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: RBDirectionGui.h
# Desc: Rank Battle 연출 Gui
#
# 2008.03.14 Peessi@hitel.net
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __RB_Direction_GUI_H__  (preprocessor? i barely know her)
__RB_Direction_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from TBCommonDirectionGui import *  # noqa: F403 (it is fine)

class CRBDirectionGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Define
    class AnonymousEnum5532(IntEnum):
        MAX_TEAM_MEMBER = 5

    #! Constructor and Destructor
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Init(self, arg1) -> "VOID": ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    #! Attibutes

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def SizePosCalculation(self, pComponent, rtOriginal, nScreenWidth, nScreenHeight) -> "VOID": ...
    def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID": ...

    #! CallBack
    def OnTitleMovieEnd(self, pComponent) -> "VOID": ...
    def OnKameTeamMovieEnd(self, pComponent) -> "VOID": ...
    def OnTsuruTeamMovieEnd(self, pComponent) -> "VOID": ...
    def OnKameTeamMemberMovieEnd(self, pComponent) -> "VOID": ...
    def OnTsuruTeamMemberMovieEnd(self, pComponent) -> "VOID": ...

    # private:  (we are all consenting adults here)

    self.m_slotTitleMovieEnd: "gui.CSlot" = None
    self.m_slotKameTeamMovieEnd: "gui.CSlot" = None
    self.m_slotTsuruTeamMovieEnd: "gui.CSlot" = None
    self.m_slotKameTeamMemberMovieEnd = [None] * MAX_TEAM_MEMBER  # was gui.CSlot[MAX_TEAM_MEMBER]
    self.m_slotTsuruTeamMemberMovieEnd = [None] * MAX_TEAM_MEMBER  # was gui.CSlot[MAX_TEAM_MEMBER]

    #! Variables
    self.m_pdlgDirection: "gui.CDialog" = None  # Direction용 부모객체.
    self.m_pflaTitle: "gui.CFlash" = None
    self.m_pflaKameTeam: "gui.CFlash" = None
    self.m_pflaTsuruTeam: "gui.CFlash" = None
    self.m_pflaKameTeamMember = [None] * MAX_TEAM_MEMBER  # was gui.CFlash[MAX_TEAM_MEMBER]
    self.m_pflaTsuruTeamMember = [None] * MAX_TEAM_MEMBER  # was gui.CFlash[MAX_TEAM_MEMBER]
    self.m_pflaVS: "gui.CFlash" = None

    self.m_stScore: "stSCOREINFO" = None  # 점수.

    self.m_rtOriginalTitle: "CRectangle" = None
    self.m_rtOriginalKameTeam: "CRectangle" = None
    self.m_rtOriginalTsuruTeam: "CRectangle" = None
    self.m_rtOriginalKameTeamMember = [None] * MAX_TEAM_MEMBER  # was CRectangle[MAX_TEAM_MEMBER]
    self.m_rtOriginalTsuruTeamMember = [None] * MAX_TEAM_MEMBER  # was CRectangle[MAX_TEAM_MEMBER]
    self.m_rtOriginalVS: "CRectangle" = None

    self.m_bFirstStageReady: "RwBool" = None

# #endif//__RB_Direction_GUI_H__
