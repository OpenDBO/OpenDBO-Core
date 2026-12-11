# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/SpawnTreeNode.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/SpawnTreeNode.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


using list
using str
import vector  # surely this is on PyPI
import string  # surely this is on PyPI


class CSpawnTreeElement:
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __init__(self, _Name, _MdlName, _MdlGUID, _MdlLvl, _LastMacroIdx): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    self.m_Name: "string" = None
    self.m_MdlName: "string" = None
    self.m_MdlGUID: "RwUInt32" = None
    self.m_MdlLvl: "BYTE" = None
    self.m_LastMacroIdx: "RwInt32" = None

class CSpawnTreeNode:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    self.m_vecSpawnTreeNode: "vector<CSpawnTreeElement>" = None

    # public:  (we are all consenting adults here)
    def Insert(self, _MdlGUID, _MdlLvl, _Name, _MdlName) -> "VOID": ...
