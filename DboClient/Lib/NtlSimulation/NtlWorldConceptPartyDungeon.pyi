# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptPartyDungeon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptPartyDungeon.h` (19 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# simulation
from NtlWorldConceptController import *  # noqa: F403 (it is fine)




class CNtlWorldConceptPartyDungeon(CNtlWorldConceptController):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
