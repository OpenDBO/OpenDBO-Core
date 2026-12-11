# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptTMQ.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptTMQ.cpp` (119 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlWorldConceptTMQ import *  # noqa: F403 (it is fine)
from TimeQuestTable import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLTMQ import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    CNtlSLEventGenerator.CameraTimeMachineArrive( False, INVALID_SERIAL_ID )

def IsEnableAction(self, eAction) -> "RwBool":
    match m_byTMQState:
        case WORLD_STATE_TMQ_BEGIN:
            case WORLD_STATE_TMQ_STAGE_READY:
                case WORLD_STATE_TMQ_STAGE_START:
                    case WORLD_STATE_TMQ_STAGE_FINISH:
                        case WORLD_STATE_TMQ_END:
                            return True

    return False

def ChangeState(self, iState) -> None:
    CNtlWorldConceptController.ChangeState(iState)

def BeforeLoadingDirect(self) -> None:
    pass  # TODO(snake): port the rest of this

def AfterLoadingDirect(self) -> None:
    pass  # TODO(snake): port the rest of this

def IsBeforeLoadingDirect(self) -> "RwBool":
    return False

def IsAfterLoadingDirect(self) -> "RwBool":
    return False

def SetTMQState(self, eState) -> None:
    # Converting server state to client state
    match eState:
        case TIMEQUEST_GAME_STATE_WAIT:
            m_byTMQState = WORLD_STATE_TMQ_WAIT
            break
        case TIMEQUEST_GAME_STATE_PREPARE:
            m_byTMQState = WORLD_STATE_TMQ_PREPARE
            break
        case TIMEQUEST_GAME_STATE_ARRIVE:
            m_byTMQState = WORLD_STATE_TMQ_ARRIVE
            break
        case TIMEQUEST_GAME_STATE_BEGIN:
            m_byTMQState = WORLD_STATE_TMQ_BEGIN
            break
        case TIMEQUEST_GAME_STATE_STAGE_READY:
            m_byTMQState = WORLD_STATE_TMQ_STAGE_READY
            break
        case TIMEQUEST_GAME_STATE_STAGE_START:
            m_byTMQState = WORLD_STATE_TMQ_STAGE_START
            break
        case TIMEQUEST_GAME_STATE_STAGE_FINISH:
            m_byTMQState = WORLD_STATE_TMQ_STAGE_FINISH
            break
        case TIMEQUEST_GAME_STATE_END:
            m_byTMQState = WORLD_STATE_TMQ_END
            break
        case TIMEQUEST_GAME_STATE_LEAVE:
            m_byTMQState = WORLD_STATE_TMQ_LEAVE
        case TIMEQUEST_GAME_STATE_FAIL:
            m_byTMQState = WORLD_STATE_TMQ_FAIL
            break
        case TIMEQUEST_GAME_STATE_CLOSE:
            m_byTMQState = WORLD_STATE_TMQ_CLOSE
            break
        case _:
            DBO_FAIL("Can not treat server tmq state : " << eState)

    NotifyTMQStateUpdate()

def SetTMQState_from_Cleint(self, byState) -> None:
    m_byTMQState = byState

    NotifyTMQStateUpdate()

def NotifyTMQStateUpdate(self) -> None:
    CNtlSLEventGenerator.TMQCleintState(WORLD_PLAY_TIME_MACHINE, m_byTMQState)

    match m_byTMQState:
        case WORLD_STATE_TMQ_TERRAIN_READY:
            pAvatar = GetNtlSLGlobal().GetSobAvatar()
            if not pAvatar:
                DBO_FAIL("Not exist avatar instance")
                break

            pTMQData = pAvatar.GetTMQ()

            if pTMQData.GetTMQTable():
                CNtlSLEventGenerator.CameraTimeMachineArrive( True, GetNtlSobManager().GetObjectTriggerSerialFromId( pTMQData.GetTMQTable().arriveObjectIndex ) )
        break

        case WORLD_STATE_TMQ_BEGIN:
            CNtlSLEventGenerator.CameraTimeMachineArrive( False, INVALID_SERIAL_ID )
        break
