# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptCCBD.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptCCBD.h` (19 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# simulation
from NtlWorldConceptController import *  # noqa: F403 (it is fine)




class CNtlWorldConceptCCBD(CNtlWorldConceptController):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
