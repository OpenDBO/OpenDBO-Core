# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLCharMeshRenderPipe01.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLCharMeshRenderPipe01.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from NtlPLCharMeshRenderPipe import *  # noqa: F403 (it is fine)


class CNtlPLCharMeshRenderPipe01(CNtlPLCharMeshRenderPipe):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CNtlPLCharMeshRenderPipe": ...

    # public:  (we are all consenting adults here)
    def Execute(self, _pParam) -> "VOID": ...
    def RenderPetrify(self) -> "VOID": ...
    def RenderMajinWithVest(self) -> "VOID": ...
    def RenderCHAR(self) -> "VOID": ...
    def RenderCHARWithDogi(self) -> "VOID": ...
    def RenderCHARWithDogiEmblem(self) -> "VOID": ...
    def RenderCHARPlayers(self) -> "VOID": ...  # Render players with their armor upgraded or not
    def RenderCHARNMVWithSEM(self) -> "VOID": ...  # Render NPC, MOB, Vehicles with specular enviroment map rendered
