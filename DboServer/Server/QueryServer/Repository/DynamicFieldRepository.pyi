# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/DynamicFieldRepository.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/Repository/DynamicFieldRepository.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSingleton import *  # noqa: F403 (it is fine)
from DatabaseEnv import *  # noqa: F403 (it is fine)

class CDynamicFieldRepository(CNtlSingleton<CDynamicFieldRepository>):

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)

    def GetCount(self) -> "smart_ptr<QueryResult>": ...
    def ResetCount(self, serverFarmId) -> None: ...
    def UpdateCount(self, totalCount, serverFarmId) -> None: ...


GetDynamicFieldRepository = lambda : CDynamicFieldRepository.GetInstance()
g_pDynamicFieldRepository = GetDynamicFieldRepository()
