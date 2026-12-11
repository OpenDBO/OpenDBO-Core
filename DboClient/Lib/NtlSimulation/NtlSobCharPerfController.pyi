# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobCharPerfController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobCharPerfController.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobCharPerfController.h
# Author		: JeongHo, Rho
# Copyright	: (주) NTL
# Date			: 2009. 6. 5
# Abstract		:
#
# Desc         :
#

# #ifndef __NTL_SOBCHARPERF_CONTROLLER_H__  (preprocessor? i barely know her)
__NTL_SOBCHARPERF_CONTROLLER_H__ = True


CNtlSob = object  # forward declaration (python: "what is a forward declaration")
CNtlSobProxySystemEffect = object  # forward declaration (python: "what is a forward declaration")


class CNtlSobCharPerfController:
    # Temp
    # public:  (we are all consenting adults here)
    self.s_fStandFrame: "RwReal" = None
    self.s_fRemainIntervalFrame: "RwReal" = None
    self.s_fIncRenderCharPerSec: "RwReal" = None
    self.s_fDecRenderCharPerSec: "RwReal" = None
    self.s_fMinRenderChar: "RwReal" = None

    # public:  (we are all consenting adults here)
    VISIBLE_RESET_TIME = (0.3)

    @dataclass  # was a struct
    class sPerfEntity:
        self.pSobObj: "CNtlSob" = None
        self.pEffect: "CNtlSobProxySystemEffect" = None

    mapdef_PerfList = dict

    # protected:  (we are all consenting adults here)
    self.m_defSobPCList: "mapdef_PerfList" = None
    self.m_fCurRenderCnt: "RwReal" = None
    self.m_fVisibleResetTime: "RwReal" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Update(self, fElapsedTime) -> None: ...

    def SobCreate(self, pSobObj) -> None: ...
    def SobDelete(self, pSobObj) -> None: ...

    # protected:  (we are all consenting adults here)
    def Destroy(self) -> None: ...

    def JudgementRenderCounter(self, fElapsedTime) -> None: ...
    def UpdateVisibility(self, fElapsedTime) -> None: ...


# #endif
