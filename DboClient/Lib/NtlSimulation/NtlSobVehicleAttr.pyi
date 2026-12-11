# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobVehicleAttr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobVehicleAttr.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobVehicleAttr.h
# Author		: JeongHo, Rho
# Copyright		: (주)NTL
# Date			: 2008. 11. 4
# Abstract		: Simulation vehicle attribute base class
#
# Desc         :
#


# #ifndef __NTL_SOB_VEHICLE_ATTR_H__  (preprocessor? i barely know her)
__NTL_SOB_VEHICLE_ATTR_H__ = True


from NtlSobAttr import *  # noqa: F403 (it is fine)
from VehicleTable import *  # noqa: F403 (it is fine)


class CNtlSobVehicleAttr(CNtlSobAttr):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    self.m_pVehicleTable: "sVEHICLE_TBLDAT" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self):
        pass

    def Create(self) -> "RwBool":
        SetClassID(SLCLASS_VEHICLE)
        return True

    def Destroy(self) -> None:
        pass

    def HandleEvents(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)
    def GetVehicleTable(self) -> "sVEHICLE_TBLDAT": ...


def GetVehicleTable(self) -> "sVEHICLE_TBLDAT":
    return m_pVehicleTable


# #endif
