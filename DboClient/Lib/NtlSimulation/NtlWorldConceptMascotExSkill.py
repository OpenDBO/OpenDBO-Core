# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptMascotExSkill.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptMascotExSkill.cpp` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlWorldConceptMascotExSkill import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def IsEnableAction(self, eAction) -> "RwBool":
    match eAction:
        case E_ACTION_CHANGE_CHANNEL:
            case E_ACTION_DRAGONBALL_SCRAMBLE_JOIN:
                return False
        case _:
            break

    return True

def ChangeState(self, iState) -> None:
    CNtlWorldConceptController.ChangeState(iState)

    # removed as soon as the skill ends
    if iState == WORLD_STATE_EXIT:
        CNtlWorldConceptController.ChangeState(WORLD_STATE_NONE)
