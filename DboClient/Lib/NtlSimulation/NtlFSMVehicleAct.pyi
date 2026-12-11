# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMVehicleAct.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMVehicleAct.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlFSMVehicleAct.h
# Author		: JeongHo, Rho
# Copyright	: (주)NTL
# Date			: 2008. 11. 12
# Abstract		: vehicle fsm class
#
# Desc         :
#

# #ifndef __NTL_FSM_VEHICLE_H__  (preprocessor? i barely know her)
__NTL_FSM_VEHICLE_H__ = True


from NtlFSMBase import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)


class CNtlFSMVehicleAct(CNtlFSMBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Transition(self, pActor, pOldState, uiNewStateId) -> "CNtlFSMStateBase": ...

# #endif
