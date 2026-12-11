# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptTrade.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptTrade.cpp` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlWorldConceptTrade import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def ChangeState(self, eState) -> None:
    CNtlWorldConceptController.ChangeState( eState )

    if eState == WORLD_STATE_EXIT:
        CNtlWorldConceptController.ChangeState( WORLD_STATE_NONE )
