# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptDBScramble.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptDBScramble.cpp` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlWorldConceptDBScramble import *  # noqa: F403 (it is fine)

# simulation
from NtlSLLogic import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsedTime) -> None:
    if m_iWorldState == WORLD_STATE_ENTER:
        ChangeState(WORLD_STATE_IDLE)

def ChangeState(self, iState) -> None:
    CNtlWorldConceptController.ChangeState(iState)

    # leave at once so the concept can be added again right away (relog, server change)
    if iState == WORLD_STATE_EXIT:
        CNtlWorldConceptController.ChangeState(WORLD_STATE_NONE)

def IsAttackableEnemy(self, pSobObj) -> "RwBool":
    if m_iWorldState != WORLD_STATE_IDLE:
        return False

    return Logic_IsDBScrambleEnemy(pSobObj)
