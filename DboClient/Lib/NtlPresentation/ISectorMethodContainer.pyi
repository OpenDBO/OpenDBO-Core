# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/ISectorMethodContainer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/ISectorMethodContainer.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


dSSM_FLAG_SPLAT_TEX_MIN_BLEND = (0x00000001)
dSSM_FLAG_SPLAT_TEX_MAX_BLEND = (0x00000002)
dSSM_FLAG_GET_AABB = (0x00000004)
dSSM_FLAG_GET_DOODAD_NUM = (0x00000008)
dSSM_FLAG_GET_RULE_OUT_DOODAD = (0x00000010)
dSSM_FLAG_GET_RULE_OUT_WATER = (0x00000020)
dSSM_FLAG_GET_TILE_TRANSPARENCY = (0x00000040)

from ISectorMethod import *  # noqa: F403 (it is fine)

using list
import vector  # surely this is on PyPI


ISectorMethod = object  # forward declaration (python: "what is a forward declaration")


class ISectorMethodContainer:
    # public:  (we are all consenting adults here)
    def __init__(self, _SearchFlag): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    vector<ISectorMethod*> m_vecSM

    # public:  (we are all consenting adults here)
    @abstractmethod
    def Analyze(self) -> "RwBool": ...
    @abstractmethod
    def Execute(self) -> "RwBool": ...
    @abstractmethod
    def Report(self) -> "RwBool": ...
