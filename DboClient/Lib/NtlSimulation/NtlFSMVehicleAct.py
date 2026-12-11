# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMVehicleAct.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMVehicleAct.cpp` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlFSMVehicleAct import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

from NtlFSMStateBase import *  # noqa: F403 (it is fine)
from NtlFSMVehicleActState import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    CNtlFSMBase.Create()

    pState: "CNtlFSMStateBase" = None

    # ride on / off
    pState = NTL_NEW CNtlFSMVehicleRideOnOff
    Register( pState )

    # idle
    pState = NTL_NEW CNtlFSMVehicleActIdleState
    Register( pState )

    # move
    pState = NTL_NEW CNtlFSMVehicleMoveState
    Register( pState )

    # follow
    pState = NTL_NEW CNtlFSMVehicleFollowState
    Register( pState )

    # adjust move
    pState = NTL_NEW CNtlFSMVehicleAdjustMoveState
    Register( pState )

    # falling
    pState = NTL_NEW CNtlFSMVehicleActFallingState
    Register( pState )

    return True

def Destroy(self) -> None:
    CNtlFSMBase.Destroy()

def Transition(self, pActor, pOldState, uiNewStateId) -> "CNtlFSMStateBase":
    pOldState.Exit()
    pActor.NotifyStateExit( pOldState.GetStateId(), uiNewStateId )
    DELETE_FSMSTATE_FACTORY( pOldState )

    pNewState = Find( uiNewStateId )

    if None == pNewState:
        pNewState = Find( NTL_FSMSID_IDLE )

    pNewState = CREATE_FSMSTATE_FACTORY( pNewState )
    pNewState.SetActor( pActor )
    pNewState.Enter()
    pActor.NotifyStateEnter( pNewState.GetStateId() )

    return pNewState
