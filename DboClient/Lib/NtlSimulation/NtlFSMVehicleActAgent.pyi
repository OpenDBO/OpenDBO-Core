# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMVehicleActAgent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMVehicleActAgent.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlFSMVehicleActAgent.h
# Author		: JeongHo, Rho
# Copyright	: (주)NTL
# Date			: 2008. 11. 12
# Abstract		: vehicle act agent class
#
# Desc         :
#

# #ifndef __NTL_FSM_VEHICLE_AGENT_H__  (preprocessor? i barely know her)
__NTL_FSM_VEHICLE_AGENT_H__ = True


from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlFSMCharActAgent import *  # noqa: F403 (it is fine)


class CNtlFSMVehicleActAgent(CNtlFSMCharActAgent):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this


        # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def AcquireNextState(self, uiCurrStateId) -> "RwUInt32": ...

    def NotifyUpdateChangeState(self, uiOldState, uiNextState) -> None: ...
    def NotifyEvents(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None: ...


    # protected:  (we are all consenting adults here)

    def ServerStateCreateAnalysis(self, pCharState) -> None: ...
    def ServerStateUpdateAnalysis(self, pServerState) -> None: ...
    def ServerConditionUpdateAnalysis(self, byServerState, qwCondition) -> None: ...
    def ServerAspectUpdateAnalysis(self, sAspectState, bCreateUpdate) -> None: ...


# #endif
