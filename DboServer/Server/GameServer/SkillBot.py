# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SkillBot.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SkillBot.cpp` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SkillBot import *  # noqa: F403 (it is fine)
from Monster import *  # noqa: F403 (it is fine)


def __init__(self):
    Init()

def __del__(self):
    Destroy()


def Create(self, pSkillDataRef, pOwnerRef, skillIndex) -> "bool":
    if CSkill.Create(pSkillDataRef, pOwnerRef, skillIndex):
        m_pBotRef = pOwnerRef
        return True

    Destroy()
    return False


def Destroy(self) -> None:
    m_pBotRef = None


def Init(self) -> None:
    m_pBotRef = None


def TickProcess(self, dwTickDiff) -> None:
    CSkill.TickProcess(dwTickDiff)

def UseSkill(self, byRpBonusType, hAppointTargetHandle, rvFinalSubjectLoc, rvFinalLoc, byApplyTargetCount, ahApplyTarget, rwResultCode) -> "bool":
    if CSkill.UseSkill(byRpBonusType, hAppointTargetHandle, rvFinalSubjectLoc, rvFinalLoc, byApplyTargetCount, ahApplyTarget, rwResultCode):
        CheckCasting()

        return True

    return False


def OnAffected(self) -> None:
    CSkill.OnAffected()
