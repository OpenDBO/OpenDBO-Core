# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptNPCCommu.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptNPCCommu.cpp` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlWorldConceptNPCCommu import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEventFunc import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def IsEnableAction(self, eAction) -> "RwBool":
    match eAction:
        case E_ACTION_MOVE:
            case E_ACTION_PICK_WORLD:
                case E_ACTION_PICK_OBJECT:
                    case E_ACTION_TARGETTING:
                        case E_ACTION_ATTACK:
                            case E_ACTION_CHANGE_HEADING:
                                case E_ACTION_CAMERA_CONTROL:
                                    case E_ACTION_CHARGING:
                                        case E_ACTION_LOOTING:
                                            case E_ACTION_CAN_COMMUNICATION:
                                                return False

    return False

def ChangeState(self, iState) -> None:
    CNtlWorldConceptController.ChangeState(iState)

    match iState:
        case WORLD_STATE_ENTER:
            CNtlSLEventGenerator.ActionMapHalt()
            break
        case WORLD_STATE_EXIT:
            CNtlWorldConceptController.ChangeState(WORLD_PLAY_NONE)

            break
