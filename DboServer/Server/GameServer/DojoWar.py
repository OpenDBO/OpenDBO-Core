# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/DojoWar.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/DojoWar.cpp` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from DojoWar import *  # noqa: F403 (it is fine)
from DojoManager import *  # noqa: F403 (it is fine)


def __init__(self):
    Init()

def __del__(self):
    Destroy()


def Init(self) -> None:
    m_set_dojoWar.clear()

def Destroy(self) -> None:
    m_set_dojoWar.clear()


def AddDojo(self, pDojo) -> None:
    m_set_dojoWar.insert(pDojo)

def GetDojo(self, guildId) -> "CDojo":
    for d in :set<CDojo*>.iterator it = m_set_dojoWar.begin(); it != m_set_dojoWar.end(); it += 1:
        pDojo = *it

        if pDojo.GetGuildID() == guildId or pDojo.GetAttGuildID() == guildId:
            return pDojo

    return None

def RemoveDojo(self, dojoTblidx) -> None:
    for d in :set<CDojo*>.iterator it = m_set_dojoWar.begin(); it != m_set_dojoWar.end(); it += 1:
        pDojo = *it

        if pDojo.GetDojoTblidx() == dojoTblidx:
            m_set_dojoWar.erase(it)
            return
