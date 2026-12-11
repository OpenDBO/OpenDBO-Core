# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ContainerMeHater.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ContainerMeHater.cpp` (89 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ContainerMeHater import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, pChar, pMeHaterManager) -> "bool":
    if pChar:
        if pMeHaterManager:
            m_pChar = pChar
            m_pMeHaterManager = pMeHaterManager
            return True

    return False


def Destroy(self) -> None:
    AllDeleteMeHater()


def AddMeHater(self, hMeHater) -> "bool":
    if hMeHater == INVALID_HOBJECT:
        ERR_LOG(LOG_SYSTEM, "fail : INVALID_HOBJECT == hMeHater")
    else:
        it = m_mapMeHater.find(hMeHater)
        if it == m_mapMeHater.end():
            m_mapMeHater.insert(MEHATER_VALUE(hMeHater, hMeHater))
            return True

    return False


def ModefiMeHater(self, hMeHater, hModifyObj) -> "bool":
    DeleteMeHater(hMeHater)
    return AddMeHater(hModifyObj)


def DeleteMeHater(self, hMeHater) -> None:
    it = m_mapMeHater.find(hMeHater)
    if it != m_mapMeHater.end():
        m_mapMeHater.erase(hMeHater)


def AllDeleteMeHater(self) -> None:
    m_mapMeHater.clear()


def IsMeHater(self) -> "bool":
    return m_mapMeHater.empty() == False


def GetMeHaterCount(self) -> "int":
    return m_mapMeHater.size()
