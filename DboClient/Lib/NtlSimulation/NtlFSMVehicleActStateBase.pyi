# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMVehicleActStateBase.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMVehicleActStateBase.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlFSMVehicleActStateBase.h
# Author		: JeongHo, Rho
# Copyright	: (주)NTL
# Date			: 2006. 2. 13
# Abstract		: Finite state machine vehicle action base class
#
# Desc         :
#


# #ifndef __NTL_FSM_VEHICLEACTSTATEBASE_H__  (preprocessor? i barely know her)
__NTL_FSM_VEHICLEACTSTATEBASE_H__ = True


from NtlFSMCharActStateBase import *  # noqa: F403 (it is fine)


class CNtlFSMVehicleActStateBase(CNtlFSMCharActStateBase):
    # protected:  (we are all consenting adults here)
    def __init__(self): ...


    # public:  (we are all consenting adults here)
    def __del__(self):
        return

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    def Clone(self, pState) -> None: ...

    # protected:  (we are all consenting adults here)
    def EventProcInputTerrainClick(self, pMsg) -> "RwUInt32": ...
    def EventProcInputKeyboardMove(self, pMsg) -> "RwUInt32": ...
    def EventProcInputKeyboardMoveStop(self, pMsg) -> "RwUInt32": ...
    def EventProcSobMoveStop(self, pMsg) -> "RwUInt32": ...



# #endif
