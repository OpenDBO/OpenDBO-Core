# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLCharMeshRenderPipeFarAway.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLCharMeshRenderPipeFarAway.h` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from NtlPLCharMeshRenderPipe import *  # noqa: F403 (it is fine)
from NtlPLCharMeshRenderPipeFarAway import *  # noqa: F403 (it is fine)


class CNtlPLCharMeshRenderPipeFarAway(CNtlPLCharMeshRenderPipe):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CNtlPLCharMeshRenderPipe": ...

    # public:  (we are all consenting adults here)
    def Execute(self, _pParam) -> None: ...
