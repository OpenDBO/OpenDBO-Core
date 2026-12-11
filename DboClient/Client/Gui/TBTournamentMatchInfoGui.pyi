# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBTournamentMatchInfoGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TBTournamentMatchInfoGui.h` (76 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: TBTournamentMatchInfoGui.h
# Desc: Tournament Info Gui
#
# 2008.09.4 Peessi@hitel.net
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __TB_TOURNAMENT_MATCH_INFO_GUI_H__  (preprocessor? i barely know her)
__TB_TOURNAMENT_MATCH_INFO_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from NtlBudokai import *  # noqa: F403 (it is fine)
from NumberGui import *  # noqa: F403 (it is fine)

class CTBTournamentMatchInfoGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Enumaration
    class MATCHINFO(IntEnum):
        CLASS = auto()
        LEVEL = auto()
        BATTLESCORE = auto()
        RANKPOINT = auto()
        GUILDNAME = auto()
        NUM_INFO = auto()

    #! Structure
    @dataclass  # was a struct
    class stTEAM:
        self.m_pstbName: "gui.CStaticBox" = None
        self.m_ppnlDojoEmblem: "gui.CStaticBox" = None
        self.m_pstbLine1 = [None] * NUM_INFO  # was gui.CStaticBox[NUM_INFO]
        self.m_pstbLine2 = [None] * NUM_INFO  # was gui.CStaticBox[NUM_INFO]
        self.m_numScore: "CNumberGui" = None

    #! Constructor and Destructor
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def SetIndividualData(self, pData, wTeamType) -> "VOID": ...  # pData = NULL 이면 그냥 클리어.
    def SetTeamData(self, pData, wTeamType) -> "VOID": ...
    def SetMatchData(self, byDepth, byIndex, byLeftScore, byRightScore) -> "VOID": ...  # Score = INVALID_BYTE 아예 표시 안함.

    #! Attibutes

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def SetCenterPosition(self, nScreenWidth, nScreenHeight) -> "VOID": ...
    def ClearData(self, wTeamType) -> "VOID": ...

    #! Callback
    def OnClickClose(self, pComponent) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...

    self.m_slotClickClose: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    #! Variable Battle Info
    self.m_pstbTitle: "gui.CStaticBox" = None
    self.m_pstbMatch: "gui.CStaticBox" = None
    self.m_pbtnClose: "gui.CButton" = None

    self.m_stTeam = [None] * 2  # was stTEAM[2]


# #endif//__TB_TOURNAMENT_MATCH_INFO_GUI_H__
