# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/DojoManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/ChatServer/DojoManager.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_DOJO_MANAGER__  (preprocessor? i barely know her)
__SERVER_DOJO_MANAGER__ = True

from NtlSingleton import *  # noqa: F403 (it is fine)
from Dojo import *  # noqa: F403 (it is fine)
import map  # surely this is on PyPI

class CDojoManager(CNtlSingleton<CDojoManager>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...


    # private:  (we are all consenting adults here)

    TDOJO_MAP = dict
    self.m_map_Dojos: "TDOJO_MAP" = None

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...
    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def GetDojo(self, guildId) -> "CDojo": ...
    def GetDojoByDojoTblidx(self, dojoTblidx) -> "CDojo": ...

    def CreateDojo(self, rData) -> "sDBO_DOJO_DATA": ...
    def CreateDojo(self, charId, guildId, dojoTblidx) -> "sDBO_DOJO_DATA": ...
    def DestroyDojo(self, guildId, dojoTblidx) -> None: ...

    def SendDojoInfo(self, dojoTblidx, pNpcInfo, rwResultcode) -> None: ...

    def SendDojoData(self, hSession) -> None: ...


GetDojoManager = lambda : CDojoManager.GetInstance()
g_pDojoManager = GetDojoManager()

# #endif
