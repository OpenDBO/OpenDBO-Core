# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/DojoWar.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/DojoWar.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_DOJO_WAR___  (preprocessor? i barely know her)
__SERVER_DOJO_WAR___ = True

from NtlSingleton import *  # noqa: F403 (it is fine)
import set  # surely this is on PyPI
from NtlSharedType import *  # noqa: F403 (it is fine)

CDojo = object  # forward declaration (python: "what is a forward declaration")

class CDojoWar(CNtlSingleton<CDojoWar>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...


    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def Destroy(self) -> None: ...


    # public:  (we are all consenting adults here)

    def AddDojo(self, pDojo) -> None: ...

    def GetDojo(self, guildId) -> "CDojo": ...

    def RemoveDojo(self, dojoTblidx) -> None: ...

    # private:  (we are all consenting adults here)

    set m_set_dojoWar

GetDojoWarManager = lambda : CDojoWar.GetInstance()
g_pDojoWarManager = GetDojoWarManager()

# #endif
