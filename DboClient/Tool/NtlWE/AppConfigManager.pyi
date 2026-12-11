# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/AppConfigManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/AppConfigManager.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


import vector  # surely this is on PyPI
import string  # surely this is on PyPI
using list
using str


from Registry import *  # noqa: F403 (it is fine)


class CAppConfigManager(CRegistry):
    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CAppConfigManager": ...

    def __init__(self): ...
    def __del__(self): ...

    def Init(self) -> None: ...
    def Free(self) -> None: ...

    def Load(self) -> "bool": ...
    def Save(self) -> "bool": ...

    # private:  (we are all consenting adults here)
    self.m_vecItem: "vector<string>" = None
