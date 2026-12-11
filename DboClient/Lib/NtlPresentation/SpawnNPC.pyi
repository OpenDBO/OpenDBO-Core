# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/SpawnNPC.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/SpawnNPC.h` (17 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Spawn import *  # noqa: F403 (it is fine)


CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")


class CSpawnNPC(CSpawn):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetSpawnType(self) -> "eSPAWN_TYPE":
        return eSPAWN_NPC
