# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMVehicleActState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMVehicleActState.h` (174 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlFSMVehicleActState.h
# Author		: JeongHo, Rho
# Copyright	: (주)NTL
# Date			: 2006. 2. 13
# Abstract		: Finite state machine vehicle action base class
#
# Desc         :
#


# #ifndef __NTL_FSM_VEHICLEACTSTATE_H__  (preprocessor? i barely know her)
__NTL_FSM_VEHICLEACTSTATE_H__ = True


from ceventhandler import *  # noqa: F403 (it is fine)

from NtlFSMVehicleActStateBase import *  # noqa: F403 (it is fine)
from NtlVehicleHelper import *  # noqa: F403 (it is fine)


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlFSMVehicleRideOnOff(CNtlFSMVehicleActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # protected:  (we are all consenting adults here)

    self.m_hDriver: "SERIAL_HANDLE" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlFSMVehicleActIdleState(CNtlFSMVehicleActStateBase, CNtlVehicleHelper):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlFSMVehicleMoveState(CNtlFSMVehicleActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # protected:  (we are all consenting adults here)
    self.m_byMoveType: "RwUInt8" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlFSMVehicleFollowState(CNtlFSMVehicleActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlFSMVehicleAdjustMoveState(CNtlFSMVehicleActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlFSMVehicleActFallingState(CNtlFSMVehicleActStateBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_FSMSTATE_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # public:  (we are all consenting adults here)

    def __init__(self): ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


# #endif
