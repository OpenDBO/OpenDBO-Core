# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptDWC.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptDWC.cpp` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlWorldConceptDWC import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def ChangeState(self, iState) -> None:
    # the objectives of the dwc script are gone once the avatar leaves the dwc world,
    # not cleared on enter, the script may register them while the world still loads
    if iState == WORLD_STATE_EXIT:
        GetNtlSLGlobal().GetServerScriptEventStatus().clear()

    CNtlWorldConceptController.ChangeState(iState)
