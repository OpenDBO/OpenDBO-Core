# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMVehicleController.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMVehicleController.cpp` (110 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlFSMVehicleController import *  # noqa: F403 (it is fine)

# simulation
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        SetControllerId( SLCONTROLLER_VEHICLE )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    CNtlFSMPlayerController.Update( fElapsed )

def HandleEvents(self, pMsg) -> "RwUInt32":
    return CNtlFSMPlayerController.HandleEvents( pMsg )

def NotifyUpdateChangeState(self, uiOldState, uiNextState) -> None:
    if uiOldState == NTL_FSMSID_FOLLOW:
        if uiNextState != NTL_FSMSID_SWIMMING and uiNextState != NTL_FSMSID_FALLING:
            vPos = m_pActor.GetPosition()
            vDir = m_pActor.GetDirection()

            API_GetSLPacketGenerator().SendKeyboardMove(vPos, vDir, NTL_MOVE_NONE, m_pActor.GetServerSyncAvatarType())

        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pCtrlStuff = pBeData.GetCtrlStuff()
        pTarActor = CNtlSobActor(GetNtlSobManager().GetSobObject(pCtrlStuff.hTargetSerialId))
        if pTarActor:
            if Logic_IsCommunityActor(pTarActor) and Logic_CanActorCommunity(m_pActor, pTarActor, pCtrlStuff.fFollowRange):
                Logic_BeginActorCommunity(m_pActor, pTarActor)
    else:
        CNtlFSMPlayerController.NotifyUpdateChangeState(uiOldState, uiNextState)

def NotifyEvents(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    return CNtlFSMPlayerController.NotifyEvents( pMsg, uiEventResult, uiParam1, uiParam2 )


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        SetControllerId( SLCONTROLLER_VEHICLE_SYNC )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def HandleEvents(self, pMsg) -> "RwUInt32":
    return NTL_FSM_EVENTRES_PASS

def NotifyUpdateChangeState(self, uiOldState, uiNextState) -> None:
    pass  # TODO(snake): port the rest of this

def NotifyEvents(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    pass  # TODO(snake): port the rest of this


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////
