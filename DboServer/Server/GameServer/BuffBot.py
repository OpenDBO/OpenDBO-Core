# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BuffBot.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BuffBot.cpp` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BuffBot import *  # noqa: F403 (it is fine)
from Npc import *  # noqa: F403 (it is fine)


def __init__(self):
    m_pBotRef = None

def __del__(self):
    m_pBotRef = None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self, pOwnerRef, pBuffInfo, effectCode, hCaster, buffType, byBuffGroup, abyEffectType) -> "bool":
    if CBuff.Create(pOwnerRef, pBuffInfo, effectCode, hCaster, buffType, byBuffGroup, abyEffectType):
        m_pBotRef = pOwnerRef
        return True

    return False
