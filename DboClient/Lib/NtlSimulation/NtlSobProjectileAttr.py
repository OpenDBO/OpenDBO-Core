# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobProjectileAttr.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobProjectileAttr.cpp` (10 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobProjectileAttr import *  # noqa: F403 (it is fine)

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        pass  # TODO(snake): port the rest of this
