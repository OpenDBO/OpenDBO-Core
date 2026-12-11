# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SubGaugeGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/SubGaugeGui.h` (102 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: SubGaugeGui.h
# Desc: RP Gauge, Cast Gauge
#
# 2006.9.9 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __SUB_GAUGE_GUI_H__  (preprocessor? i barely know her)
__SUB_GAUGE_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSoundDefines import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)

CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")

class CCastGauge:
    # public:  (we are all consenting adults here)
    def __init__(self, pParent, pActor): ...
    def __del__(self): ...

    def Update(self, fElapsedTime) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def PositionUpdate(self, arg1) -> "VOID": ...

    self.m_pCastGauge: "gui.CProgressBar" = None
    self.m_pCastBack: "gui.CPanel" = None

    self.m_pActor: "CNtlSobActor" = None

class CSubGaugeGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    # typedef
    MAP_CASTGAUGE = dict
    MAP_CASTGAUGE_ITER = dict.iterator

    class STATE_GUARDGAUGE(IntEnum):
        STATE_NONE = auto()
        STATE_START = auto()
        STATE_RUN = auto()

    #! Constructor & Destructor
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operatrion
    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def CheckRPGaugeState(self, nCurrentRPBall) -> "VOID": ...
    def PositionUpdate(self, arg1) -> "VOID": ...
    def GuardPositionUpdate(self, arg1) -> "VOID": ...

    def SetGuardValue(self, nValue, nMaxValue) -> "VOID": ...
    def SetGuardMark(self, pSurfaceName) -> "VOID": ...
    def SetGuardState(self, eType) -> "VOID": ...
    def GuardGaugeUpdate(self, fElapsed) -> "VOID": ...

    #! CallBack
    def OnPaintGuard(self, arg1) -> "VOID": ...
    def OnMoveGaurd(self, nX, nY) -> "VOID": ...

    self.m_slotOnPaintGuard: "gui.CSlot" = None
    self.m_slotOnMoveGuard: "gui.CSlot" = None

    #! Variables
    #! RpGauge
    self.m_pRPGauge: "gui.CProgressBar" = None
    self.m_pRPBack: "gui.CPanel" = None

    self.m_bRPShow: "RwBool" = None
    self.m_bRPBallMax: "RwBool" = None

    #! GuardGauge
    self.m_surGuardGauge: "CSurfaceGui" = None
    self.m_ppnlGuardMark: "gui.CPanel" = None

    self.m_fGuardCoolTime: "RwReal" = None
    self.m_fMaxGuardCoolTime: "RwReal" = None

    self.m_bGuardShow: "RwBool" = None

    self.m_hSound: "SOUND_HANDLE" = None
    #! CastGauge
    self.m_mapCastGauge: "MAP_CASTGAUGE" = None

    # public:  (we are all consenting adults here)
    self.m_eGuardGaugeState: "STATE_GUARDGAUGE" = None

# #endif
