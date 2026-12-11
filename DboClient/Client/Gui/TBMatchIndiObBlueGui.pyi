# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBMatchIndiObBlueGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TBMatchIndiObBlueGui.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: TBMatchIndiObBlueGui.h
# Author		: Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2008. 11. 24
# Abstract		: 천하제일 무도회 관전자 개인전 블루팀 GUI
#
# Desc         :

# #ifndef __TB_MATCH_INDI_OB_BLUE_GUI_H__  (preprocessor? i barely know her)
__TB_MATCH_INDI_OB_BLUE_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from GaugeAnimation import *  # noqa: F403 (it is fine)
from NtlSlDef import *  # noqa: F403 (it is fine)
from NtlWorldConceptTB import *  # noqa: F403 (it is fine)

class CTBMatchIndiObBlueGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    # Construction & Destruction
    def __init__(self, pName): ...
    def __del__(self): ...

    # Create & Destroy
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    # HandleEvents & SwitchDialog
    def HandleEvents(self, msg) -> "VOID": ...

    # Implements
    def SetUserData(self) -> "VOID": ...
    def UpdateUserData(self, hSerial) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def GetBlueTeamUser(self) -> "stTBudokaiMember": ...

    # protected:  (we are all consenting adults here)
    self.m_pStbName: "gui.CStaticBox" = None
    self.m_pPgbLp: "gui.CProgressBar" = None
    self.m_pPgbEp: "gui.CProgressBar" = None
    self.m_pStbLevel: "gui.CStaticBox" = None
    self.m_pStbLp: "gui.CStaticBox" = None
    self.m_pStbEp: "gui.CStaticBox" = None

    self.m_LpGauge: "CGaugeAnimation" = None
    self.m_EpGauge: "CGaugeAnimation" = None

    self.m_bSetData: "RwBool" = None

# #endif//__TB_MATCH_INDI_OB_BLUE_GUI_H__
