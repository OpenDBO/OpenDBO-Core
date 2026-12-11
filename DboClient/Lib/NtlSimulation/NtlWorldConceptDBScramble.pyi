# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptDBScramble.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptDBScramble.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlWorldConceptDBScramble.h
# Abstract		: Dragonball scramble world concept
#
# Desc			: Active while the avatar takes part in the dragonball scramble.
# Other participants outside of towns become enemies, except party members.

# pragma once: Python only imports a module once, so this is now a feature

from NtlWorldConceptController import *  # noqa: F403 (it is fine)

CNtlSob = object  # forward declaration (python: "what is a forward declaration")

class CNtlWorldConceptDBScramble(CNtlWorldConceptController):
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsedTime) -> None: ...
    def ChangeState(self, iState) -> None: ...

    # public:  (we are all consenting adults here)

    def IsAttackableEnemy(self, pSobObj) -> "RwBool": ...
