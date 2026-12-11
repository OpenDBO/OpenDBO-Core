# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ActionPatternSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ActionPatternSystem.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_ACTIONPATTERN_MANAGER__  (preprocessor? i barely know her)
__SERVER_ACTIONPATTERN_MANAGER__ = True


from NtlSingleton import *  # noqa: F403 (it is fine)
from ContainerActionPatternSet import *  # noqa: F403 (it is fine)


class CActionPatternSystem(CNtlSingleton<CActionPatternSystem>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self) -> "bool": ...
    def Destroy(self) -> None: ...

    def GetContainerActionPatternSet(self) -> "CContainerActionPatternSet":
        return &m_cContainerActionPatternSet

    # private:  (we are all consenting adults here)

    self.m_cContainerActionPatternSet: "CContainerActionPatternSet" = None


GetActionPatternManager = lambda : CActionPatternSystem.GetInstance()
g_pActionPatternSystem = GetActionPatternManager()

# #endif
