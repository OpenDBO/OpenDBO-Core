# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/HitBySkillContainer.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/HitBySkillContainer.cpp` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from HitBySkillContainer import *  # noqa: F403 (it is fine)



def __init__(self):
    m_bIsLock = True

def __del__(self):
    AllDeleteHitBySkill()



def PushHitBySkill(self, tblidxSkill) -> "bool":
    if tblidxSkill != INVALID_TBLIDX:
        m_lstHitBySkill.push_back(tblidxSkill)
        return True
    else:
        ERR_LOG(LOG_GENERAL, "tblidxSkill")

    return False


def PopHitBySkill(self) -> "TBLIDX":
    if m_lstHitBySkill.size() > 0:
        tblidx = m_lstHitBySkill.front()
        m_lstHitBySkill.pop_front()
        return tblidx

    return INVALID_TBLIDX


def AllDeleteHitBySkill(self) -> None:
    m_lstHitBySkill.clear()


def Empty(self) -> "bool":
    return m_lstHitBySkill.empty()
