# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBFinalMatchInfoGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TBFinalMatchInfoGui.h` (95 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: TBFinalMatchInfoGui.h
# Desc: Rank Battle Info Gui
#
# 2008.02.11 Peessi@hitel.net
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __TB_FINAL_MATCH_INFO_GUI_H__  (preprocessor? i barely know her)
__TB_FINAL_MATCH_INFO_GUI_H__ = True

from NtlParty import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from NumberGui import *  # noqa: F403 (it is fine)

class CTBFinalMatchEnemyInfoItem:
    # public:  (we are all consenting adults here)
    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    #! Attribute
    def GetSerial(self, arg1) -> "RwUInt32":
        return m_hSerial

    #! Operation
    def SetUI(self, pName) -> "VOID": ...
    def SetData(self, hSerial, byClass, wstrName) -> "VOID": ...
    def SetState(self, byState) -> "VOID": ...
    def SetEnable(self, bEnable) -> "VOID": ...
    def InitData(self, arg1) -> "VOID": ...

    def Show(self, bShow) -> "VOID": ...

    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Variable
    self.m_pName: "gui.CStaticBox" = None
    self.m_surClass: "CSurfaceGui" = None

    self.m_hSerial: "RwUInt32" = None

class CTBFinalMatchInfoGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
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

    # private:  (we are all consenting adults here)
    #! Implementation
    def FindEnemyInfo(self, hSerial) -> "CTBFinalMatchEnemyInfoItem": ...

    #! Callback
    def OnPaint(self, arg1) -> "VOID": ...
    def OnPostPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...
    def OnClickMinimize(self, pComponent) -> "VOID": ...

    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotPostPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotClickMinimize: "gui.CSlot" = None

    #! Variable Enemy Info
    self.m_EnemyInfoArray = [None] * NTL_MAX_MEMBER_IN_PARTY  # was CTBFinalMatchEnemyInfoItem[NTL_MAX_MEMBER_IN_PARTY]

    #! Variable Battle Info
    self.m_pstbBlueTeamName: "gui.CStaticBox" = None
    self.m_pstbRedTeamName: "gui.CStaticBox" = None
    self.m_pstbVS: "gui.CStaticBox" = None
    self.m_pstbEnemyMember: "gui.CStaticBox" = None
    self.m_pstbTitle: "gui.CStaticBox" = None
    self.m_pbtnMinimize: "gui.CButton" = None
    self.m_numBlueWinCount: "CNumberGui" = None
    self.m_numRedWinCount: "CNumberGui" = None


# #endif//__TB_FINAL_MATCH_INFO_GUI_H__
