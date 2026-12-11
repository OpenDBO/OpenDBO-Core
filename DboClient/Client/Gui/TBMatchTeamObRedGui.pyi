# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBMatchTeamObRedGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TBMatchTeamObRedGui.h` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: TBMatchTeamObRedGui.h
# Author		: Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2008. 11. 24
# Abstract		: 천하제일 무도회 관전자 팀전 레드팀 GUI
#
# Desc         :

# #ifndef __TB_MATCH_TEAM_OB_RED_GUI_H__  (preprocessor? i barely know her)
__TB_MATCH_TEAM_OB_RED_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from GaugeAnimation import *  # noqa: F403 (it is fine)
from NtlSlDef import *  # noqa: F403 (it is fine)
from NtlWorldConceptTB import *  # noqa: F403 (it is fine)

dTEAMMEMBER_GUI_OFFSET_Y = 83
dTEAMMEMBER_GUI_HEIGHT = 45

#
# \brief 각 멤버들의 GUI
class CTBMatchTeamRedMemberGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    # Construction & Destruction
    def __init__(self): ...
    def __del__(self): ...

    # Create & Destroy
    def Create(self, pCharName, hMemberSerial) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    # Update
    def Update(self, fElapsed) -> "VOID": ...

    # Handle Events & Switch Dialog
    def HandleEvents(self, msg) -> "VOID": ...

    # Implements
    def UpdateMemberData(self, hSerial) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pPnlClass: "gui.CPanel" = None
    self.m_pPnlLeader: "gui.CPanel" = None
    self.m_pStbLevel: "gui.CStaticBox" = None
    self.m_pStbName: "gui.CStaticBox" = None
    self.m_pPgbLp: "gui.CProgressBar" = None
    self.m_pPgbEp: "gui.CProgressBar" = None

    self.m_LpGauge: "CGaugeAnimation" = None
    self.m_EpGauge: "CGaugeAnimation" = None

    self.m_hMemberSerial: "SERIAL_HANDLE" = None
    self.m_bCreate: "RwBool" = None

#
# \brief Red 팀의 GUI
class CTBMatchTeamObRedGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    # Construction & Destruction
    def __init__(self, pName): ...
    def __del__(self): ...

    # Create & Destroy
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def CreateMemberGui(self) -> "VOID": ...
    def DestroyMemberGui(self) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    # HandleEvents & SwitchDialog
    def HandleEvents(self, msg) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pMemberGui: "CTBMatchTeamRedMemberGui" = None
    self.m_byMemberNums: "RwUInt8" = None

    self.m_bCreate: "RwBool" = None

# #endif
