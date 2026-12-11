# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMVehicleController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMVehicleController.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlFSMVehicleController.h
# Author		: JeongHo, Rho
# Copyright	: (주)NTL
# Date			: 2008. 11. 12
# Abstract		: FSM vehicle controller class
#
# Desc         :
#


# #ifndef __NTL_FSM_VEHICLECONTROLLER_H__  (preprocessor? i barely know her)
__NTL_FSM_VEHICLECONTROLLER_H__ = True


from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlFSMCharController import *  # noqa: F403 (it is fine)


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlFSMVehicleController(CNtlFSMPlayerController):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def NotifyUpdateChangeState(self, uiOldState, uiNextState) -> None: ...
    def NotifyEvents(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None: ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlFSMVehicleSyncController(CNtlFSMController):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def NotifyUpdateChangeState(self, uiOldState, uiNextState) -> None: ...
    def NotifyEvents(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None: ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


# #endif
