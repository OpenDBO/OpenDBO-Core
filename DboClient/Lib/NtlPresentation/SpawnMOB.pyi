# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/SpawnMOB.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/SpawnMOB.h` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Spawn import *  # noqa: F403 (it is fine)


CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")


class CSpawnMOB(CSpawn):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetSpawnType(self) -> "eSPAWN_TYPE":
        return eSPAWN_MOB
