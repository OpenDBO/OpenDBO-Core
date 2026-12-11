# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobVehicle.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobVehicle.h` (86 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobVehicle.h
# Author		: JeongHo, Rho
# Copyright		: (주)NTL
# Date			: 2008. 11. 4
# Abstract		: Simulation vehicle object
#
# Desc          :
#

# #ifndef __NTL_SOB_VEHICLE_H__  (preprocessor? i barely know her)
__NTL_SOB_VEHICLE_H__ = True


from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)


CNtlBeCharData = object  # forward declaration (python: "what is a forward declaration")
CNtlSobProxySystemEffect = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobVehicle(CNtlSobActor):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)

    self.m_pBeData: "CNtlBeCharData" = None

    self.m_bAttachDriver: "RwBool" = None

    self.m_fRideOnOffAccel: "RwReal" = None
    self.m_fRideOnOffMaxSpeed: "RwReal" = None
    self.m_fRideOnOffCurSpeed: "RwReal" = None
    self.m_fTargetRideOnHeight: "RwReal" = None
    self.m_fCurRideOnHeight: "RwReal" = None

    self.m_pSobProxySystemEffect: "CNtlSobProxySystemEffect" = None  # required to make driver invisible

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...


    def Create(self) -> "RwBool": ...

    def Destroy(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...

    def GetBehaviorData(self) -> None: ...


    # public:  (we are all consenting adults here)
    def AttachDriver(self, bAttachDriver) -> None: ...

    def GetMaxRideOnHeight(self) -> "RwReal": ...

    def GetRideOnHeight(self) -> "RwReal": ...
    def SetRideOnHeight(self, fRideOnHeight) -> None: ...


    # public:  (we are all consenting adults here)
    def UpdateRideOnHeight(self, fElapsed) -> None: ...
    def UpdateAttachDriverAndVehicle(self, fElapsed) -> None: ...


def GetBehaviorData(self) -> None:
    return m_pBeData

def GetRideOnHeight(self) -> "RwReal":
    return m_fCurRideOnHeight


# #endif
