# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/CharacterManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/CharacterManager.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __CHARACTER_MANAGER_H__  (preprocessor? i barely know her)
__CHARACTER_MANAGER_H__ = True

from NtlSingleton import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)

class CCharacterManager(CNtlSingleton<CCharacterManager>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...


    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def CreateCharacter(self, accountId, sSum, serverFarmId) -> None: ...

    def AcquireCharID(self) -> "CHARACTERID":
        return m_uiLastCharacterId += 1

    # private:  (we are all consenting adults here)

    self.m_uiLastCharacterId: "CHARACTERID" = None


GetCharacterManager = lambda : CCharacterManager.GetInstance()
g_pCharacterManager = GetCharacterManager()

# #endif
