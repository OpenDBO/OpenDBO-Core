# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMVehicleActAgent.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMVehicleActAgent.cpp` (272 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlFSMVehicleActAgent import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlFSMLayer import *  # noqa: F403 (it is fine)
from NtlFSMAgent import *  # noqa: F403 (it is fine)
from NtlFSMStateBase import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    CNtlFSMCharActAgent.Update( fElapsed )

def HandleEvents(self, pMsg) -> "RwUInt32":
    return CNtlFSMCharActAgent.HandleEvents( pMsg )

def AcquireNextState(self, uiCurrStateId) -> "RwUInt32":
    return NTL_FSMSID_IDLE

def NotifyUpdateChangeState(self, uiOldState, uiNextState) -> None:
    CNtlFSMCharActAgent.NotifyUpdateChangeState( uiOldState, uiNextState )

def NotifyEvents(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    CNtlFSMCharActAgent.NotifyEvents( pMsg, uiEventResult, uiParam1, uiParam2 )

def ServerStateCreateAnalysis(self, pCharState) -> None:
    CopyCharState( m_sCharState, pCharState )

    m_uActMode.bitSitDown = False
    SetAirMode(AIR_STATE_OFF)

    match pCharState.sCharStateBase.byStateID:
        case CHARSTATE_SPAWNING:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_STANDING:
            ServerStateCreateStanding( pCharState )
        break
        case CHARSTATE_CHARGING:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_GUARD:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_SITTING:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_MOVING:
            ServerStateCreateMoving( pCharState )
        break
        case CHARSTATE_DESTMOVE:
            ServerStateCreateDestMove( pCharState )
        break
        case CHARSTATE_DASH_PASSIVE:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_FOLLOWING:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_FALLING:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_TELEPORTING:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_SLIDING:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_KNOCKDOWN:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_STUNNED:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_SLEEPING:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_PARALYZED:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_FOCUSING:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_CASTING:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_SKILL_AFFECTING:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_HTB:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_SANDBAG:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_CASTING_ITEM:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_FAINTING:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_PRIVATESHOP:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_DIRECT_PLAY:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_OPERATING:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_DESPAWNING:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_CAMPING:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_LEAVING:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_RIDEON:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case CHARSTATE_TURNING:
            SetNextStateId( NTL_FSMSID_IDLE )
        break
        case _:
            NTL_ASSERTFAIL( "CNtlFSMVehicleActAgent::ServerStateCreateAnalysis => not process server state" )
        break

    m_byServerState = pCharState.sCharStateBase.byStateID

    CNtlMath.MathRwV3dAssign( m_vServerPos, pCharState.sCharStateBase.vCurLoc.x, pCharState.sCharStateBase.vCurLoc.y, pCharState.sCharStateBase.vCurLoc.z )
    CNtlMath.MathRwV3dAssign( m_vServerDir, pCharState.sCharStateBase.vCurDir.x, pCharState.sCharStateBase.vCurDir.y, pCharState.sCharStateBase.vCurDir.z )

    ServerConditionUpdateAnalysis(m_sCharState.sCharStateBase.byStateID, pCharState.sCharStateBase.dwConditionFlag )
    ServerAspectUpdateAnalysis( pCharState.sCharStateBase.aspectState, True )

    SetFightingMode( pCharState.sCharStateBase.bFightMode )

def ServerStateUpdateAnalysis(self, pServerState) -> None:
    CopyCharState( m_sCharState, pServerState.pState )

    pCharState = pServerState.pState

    m_uActMode.bitSitDown = False
    m_bActiveAdjustPosition = False

    match pServerState.pState.sCharStateBase.byStateID:
        case CHARSTATE_SPAWNING:
            break
        case CHARSTATE_STANDING:
            ServerStateStanding( pServerState.pState )
        break
        case CHARSTATE_CHARGING:
            break
        case CHARSTATE_GUARD:
            break
        case CHARSTATE_SITTING:
            break
        case CHARSTATE_MOVING:
            ServerStateMoving( pServerState.pState )
        break
        case CHARSTATE_DESTMOVE:
            ServerStateDestMove( pServerState.pState )
        break
        case CHARSTATE_DASH_PASSIVE:
            break
        case CHARSTATE_FOLLOWING:
            break
        case CHARSTATE_FALLING:
            break
        case CHARSTATE_TELEPORTING:
            break
        case CHARSTATE_SLIDING:
            break
        case CHARSTATE_KNOCKDOWN:
            break
        case CHARSTATE_STUNNED:
            break
        case CHARSTATE_SLEEPING:
            break
        case CHARSTATE_PARALYZED:
            break
        case CHARSTATE_FOCUSING:
            break
        case CHARSTATE_CASTING:
            break
        case CHARSTATE_SKILL_AFFECTING:
            break
        case CHARSTATE_HTB:
            break
        case CHARSTATE_SANDBAG:
            break
        case CHARSTATE_CASTING_ITEM:
            break
        case CHARSTATE_FAINTING:
            break
        case CHARSTATE_PRIVATESHOP:
            break
        case CHARSTATE_DIRECT_PLAY:
            break
        case CHARSTATE_OPERATING:
            break
        case CHARSTATE_DESPAWNING:
            break
        case CHARSTATE_CAMPING:
            break
        case CHARSTATE_LEAVING:
            break
        case CHARSTATE_RIDEON:
            break
        case CHARSTATE_TURNING:
            break
        case _:
            NTL_ASSERTFAIL( "CNtlFSMVehicleActAgent::ServerStateUpdateAnalysis => not process server state" )
        break

    m_byServerState = pServerState.pState.sCharStateBase.byStateID

    CNtlMath.MathRwV3dAssign( m_vServerPos, pCharState.sCharStateBase.vCurLoc.x, pCharState.sCharStateBase.vCurLoc.y, pCharState.sCharStateBase.vCurLoc.z )
    CNtlMath.MathRwV3dAssign( m_vServerDir, pCharState.sCharStateBase.vCurDir.x, pCharState.sCharStateBase.vCurDir.y, pCharState.sCharStateBase.vCurDir.z )

    ServerConditionUpdateAnalysis(m_sCharState.sCharStateBase.byStateID, pCharState.sCharStateBase.dwConditionFlag )

    SetFightingMode( pCharState.sCharStateBase.bFightMode )
    SetAirMode(AIR_STATE_OFF)

def ServerConditionUpdateAnalysis(self, byServerState, qwCondition) -> None:
    CNtlFSMCharActAgent.ServerConditionUpdateAnalysis( byServerState, qwCondition )

def ServerAspectUpdateAnalysis(self, sAspectState, bCreateUpdate) -> None:
    CNtlFSMCharActAgent.ServerAspectUpdateAnalysis( sAspectState, bCreateUpdate )
