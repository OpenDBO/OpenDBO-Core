# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/CharacterManager.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/CharacterManager.cpp` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from .........NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from CharacterManager import *  # noqa: F403 (it is fine)
from QueryServer import *  # noqa: F403 (it is fine)
from Repository.CharacterRepository import *  # noqa: F403 (it is fine)


def __init__(self):
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Init(self) -> None:
    m_uiLastCharacterId = 0

    result = g_pCharacterRepository.GetMaxCharId()
    if result:
        f = result.Fetch()

        m_uiLastCharacterId = f[0].GetUInt32()

    ERR_LOG(LOG_GENERAL, "Last Character-ID %u", m_uiLastCharacterId)


def CreateCharacter(self, accountId, sSum, serverFarmId) -> None:
    UNREFERENCED_PARAMETER(serverFarmId)

    g_pCharacterRepository.InsertCharacter(sSum, accountId)
