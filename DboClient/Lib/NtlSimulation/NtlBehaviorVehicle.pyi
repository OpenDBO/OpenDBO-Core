# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorVehicle.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorVehicle.h` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlBehaviorVehicleMove.h
# Author		: JeongHo, Rho
# Copyright	: (주)NTL
# Date			: 2008. 11. 14
# Abstract		: vehicle behavior class
#
# Desc         :
#

# #ifndef __NTL_BEHAVIOR_VEHICLE_H__  (preprocessor? i barely know her)
__NTL_BEHAVIOR_VEHICLE_H__ = True


from NtlBehaviorBase import *  # noqa: F403 (it is fine)
from NtlBehaviorVehicleDirHelper import *  # noqa: F403 (it is fine)


CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlBahaviorVehicleRideOn(CNtlBehaviorBase, CNtlBHVehicleEntityMng):
    def DECLEAR_MEMORY_POOL(self, arg1):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # protected:  (we are all consenting adults here)
    self.m_pSobDriver: "CNtlSobActor" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def SetData(self, pSobDriver) -> None: ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def UpdateData(self) -> None: ...


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlBahaviorVehicleRideOff(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # protected:  (we are all consenting adults here)
    self.m_pSobDriver: "CNtlSobActor" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def SetData(self, pSobDriver) -> None: ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def UpdateData(self) -> None: ...


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


# #endif
