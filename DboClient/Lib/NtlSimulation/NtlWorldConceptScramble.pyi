# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptScramble.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptScramble.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlWorldConceptScramble.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2009. 1. 15
# Abstract		:
#
# Desc			: 도장 쟁탈전 월드 컨셉

# pragma once: Python only imports a module once, so this is now a feature

# shared
from NtlDojo import *  # noqa: F403 (it is fine)

# simulation
from NtlWorldConceptController import *  # noqa: F403 (it is fine)

class CNtlWorldConceptScramble(CNtlWorldConceptController):
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sSCRAMBLE_TEAM:
        self.guildID: "GUILDID" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def IsEnableAction(self, eAction) -> "RwBool": ...
    def ChangeState(self, iState) -> None: ...

    def GetNearAttackableEnemy(self, pActor) -> "CNtlSobActor": ...

    def IsEnemy(self, pwcAvatarGuildName, pwcOtherGuildName) -> "RwBool": ...
    def IsAttackableEnemy(self, uiHandle) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
