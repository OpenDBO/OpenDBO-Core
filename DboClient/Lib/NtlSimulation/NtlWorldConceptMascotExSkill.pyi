# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptMascotExSkill.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptMascotExSkill.h` (16 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# simulation
from NtlWorldConceptController import *  # noqa: F403 (it is fine)

# tw: active while a mascot skill keeps a window open (remote sell, remote warehouse)
class CNtlWorldConceptMascotExSkill(CNtlWorldConceptController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def IsEnableAction(self, eAction) -> "RwBool": ...
    def ChangeState(self, iState) -> None: ...
