# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Dojo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/Dojo.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSingleton import *  # noqa: F403 (it is fine)
from NtlDojo import *  # noqa: F403 (it is fine)
import map  # surely this is on PyPI


class CDojo(CNtlSingleton<CDojo>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...
    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def SendDojoData(self, hSession) -> None: ...
    def CreateDojo(self, guildId, dojoTblidx, guildName) -> None: ...
    def DeleteDojo(self, guildId, dojoTblidx) -> "bool": ...
    def DeleteDojo(self, guildId) -> "bool": ...

    def GetDojoData(self, guildId) -> "sDBO_DOJO_DATA": ...
    def GetDojoDataWithIdx(self, dojoIdx) -> "sDBO_DOJO_DATA": ...

    def RemoveDojo(self, guildId) -> None: ...
    def InsertDojo(self, guildId, pData) -> None: ...

    # private:  (we are all consenting adults here)

    dict m_mapDojo


GetDojo = lambda : CDojo.GetInstance()
g_pDojo = GetDojo()
