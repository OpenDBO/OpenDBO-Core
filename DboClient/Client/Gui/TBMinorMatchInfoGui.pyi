# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBMinorMatchInfoGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TBMinorMatchInfoGui.h` (125 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: TBMinorMatchInfoGui.h
# Desc: Tenkaichi Budokai Minormatch Info Gui
#
# 2008.06.26 Peessi@hitel.net
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __TB_MINOR_MATCH_INFO_GUI_H__  (preprocessor? i barely know her)
__TB_MINOR_MATCH_INFO_GUI_H__ = True

from NtlParty import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from NumberGui import *  # noqa: F403 (it is fine)
from NtlWorldConceptTB import *  # noqa: F403 (it is fine)

MAX_TB_MINOR_ENEMYINFO = 5

#
# \brief Eneny Info
# \ingroup client
class CTBMinorMatchEnemyInfoItem:
    # public:  (we are all consenting adults here)
    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    #! Attributes
    def GetTeamType(self, arg1) -> "RwUInt16":
        return m_wTeamType

    #! Operation
    def Clear(self, arg1) -> "VOID": ...
    def SetUI(self, pName, pKillCount, pTeamMember, pKilledTeamMember) -> "VOID": ...
    def SetData(self, wTeamType, szName, byKillCount) -> "VOID": ...
    def SetKillCount(self, byKillCount) -> "VOID": ...
    def SetMemberState(self, wTeamType) -> "VOID": ...

    def Show(self, bShow) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Variable
    self.m_pName: "gui.CStaticBox" = None
    self.m_pKillCount: "gui.CStaticBox" = None
    self.m_pTeamMember: "gui.CProgressBar" = None
    self.m_pKilledTeamMember: "gui.CProgressBar" = None

    self.m_wTeamType: "RwUInt16" = None

class CTBMinorMatchInfoGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Info GUI Type
    class eInfoType(IntEnum):
        INFO_ENTRANCE = auto()
        INFO_OBSERVER = auto()
        INFO_NUMS = auto()
        INFO_INVALID = 0xFF

    #! Constructor and Destructor
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    #! Attibutes

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    def HandleEventEntranceMinorMatchPlayerState(self, msg) -> "VOID": ...
    def HandleEventObserverMinorMatchPlayerState(self, msg) -> "VOID": ...
    def HandleEventEntranceUpdateScore(self, msg) -> "VOID": ...
    def HandleEventObserverUpdateScore(self, msg) -> "VOID": ...
    def HandleEventEntranceMatchStateUpdate(self, msg) -> "VOID": ...
    def HandleEventObserverMatchStateUpdate(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def FindEnemyInfoItem(self, wTeamType) -> "CTBMinorMatchEnemyInfoItem": ...
    def GetTotalMemberCount(self, arg1) -> "RwUInt32": ...
    def GetAliveEnemyCount(self, arg1) -> "RwUInt32": ...
    def GetAliveCount(self, arg1) -> "RwUInt32": ...
    def IsEntrance(self) -> "RwBool": ...

    def UpdateInfoType(self) -> "VOID": ...
    def SetInfoFrame(self) -> "VOID": ...
    def SetInfoOnce(self) -> "VOID": ...

    #! Callback
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...
    def OnClickMinimize(self, pComponent) -> "VOID": ...

    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotClickMinimize: "gui.CSlot" = None

    #! Variable Enemy Info
    self.m_EnemyInfoArray = [None] * MAX_TB_MINOR_ENEMYINFO  # was CTBMinorMatchEnemyInfoItem[MAX_TB_MINOR_ENEMYINFO]
    list m_listTeamSortByKillCount

    #! Variable Battle Info
    self.m_pstbNameTitle: "gui.CStaticBox" = None
    self.m_pstbKOTitle: "gui.CStaticBox" = None
    self.m_pstbTitle: "gui.CStaticBox" = None
    self.m_pbtnMinimize: "gui.CButton" = None

    self.m_pPnlSurvivedEnemy: "gui.CPanel" = None
    self.m_pPnlKilledEnemy: "gui.CPanel" = None
    self.m_pStbSurvivedPlayer: "gui.CStaticBox" = None
    self.m_pStbAllPlayer: "gui.CStaticBox" = None

    self.m_numAliveCount: "CNumberGui" = None
    self.m_numKillCount: "CNumberGui" = None

    self.m_byInfoType: "RwUInt8" = None

def EnemyTeamSortByKillCount(lhs, rhs) -> "bool": ...


# #endif//__TB_MINOR_MATCH_INFO_GUI_H__
