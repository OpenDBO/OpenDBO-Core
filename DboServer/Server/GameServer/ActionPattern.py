# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ActionPattern.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ActionPattern.cpp` (149 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ActionPattern import *  # noqa: F403 (it is fine)
from ContainerActionPatternUnit import *  # noqa: F403 (it is fine)
from char import *  # noqa: F403 (it is fine)


def __init__(self):
    self.m_pContainerActionPatternUnit = None
    self.m_actionpatternIdx = 0
    self.m_pOwnerBot = None
    self.m_bIsSendSameTimePacket = False

def __del__(self):
    Destroy()


def Create(self, pBot, pContainerActionPatternUnit) -> "bool":
    if pBot:
        if pContainerActionPatternUnit:
            m_pOwnerBot = pBot
            m_pContainerActionPatternUnit = pContainerActionPatternUnit
            return True
        else:
            ERR_LOG(LOG_BOTAI, "fail : NULL == pContainerActionPatternUnit")
    else:
        ERR_LOG(LOG_BOTAI, "fail : NULL == pBot")

    return False

def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this


def GetCurActionID(self) -> "eACTIONPATTERNID":
    if m_pContainerActionPatternUnit:
        pUnit = m_pContainerActionPatternUnit.GetActionPattern(m_actionpatternIdx)
        if pUnit:
            return pUnit.GetActionPatternID()
        else:
            ERR_LOG(LOG_BOTAI, "fail : NULL == pUnit : Idx(%d)", m_actionpatternIdx)
    else:
        ERR_LOG(LOG_BOTAI, "NULL == m_pContainerActionPatternUnit")

    return INVALID_ACTIONPATTERNID

def GetWaitTime(self) -> "DWORD":
    if m_pContainerActionPatternUnit:
        pUnit = m_pContainerActionPatternUnit.GetActionPattern(m_actionpatternIdx)
        if pUnit:
            return pUnit.GetAniTime()
        else:
            ERR_LOG(LOG_BOTAI, "fail : NULL == pUnit : Idx(%d)", m_actionpatternIdx)
    else:
        ERR_LOG(LOG_BOTAI, "NULL == m_pContainerActionPatternUnit")

    return 0

def Reset(self) -> None:
    self.m_actionpatternIdx = 0
    self.m_bIsSendSameTimePacket = False

def ForwardActionPatternIndex(self) -> None:
    patternId = GetCurActionID()

    if patternId == BOTAP_MOVE:
        m_bIsSendSameTimePacket = False

    if m_pContainerActionPatternUnit:
        if m_pContainerActionPatternUnit.GetCount() - 1 <= m_actionpatternIdx:
            Reset()
        else:
            m_actionpatternIdx += 1
    else:
        ERR_LOG(LOG_BOTAI, "NULL == m_pContainerActionPatternUnit")


def GetActionPatternIndex(self) -> "BYTE":
    return m_actionpatternIdx

def SendUnitIdx(self) -> None:
    patternId = GetCurActionID()
    if patternId >= BOTAP_MIDLE1 and patternId <= BOTAP_MIDLE2 and not m_bIsSendSameTimePacket:
        m_pOwnerBot.Send_BotNonBattleActionPatternSet_UnitIdx(m_actionpatternIdx)

        m_bIsSendSameTimePacket = True

def GetTableIdx(self) -> "TBLIDX":
    if not m_pContainerActionPatternUnit:
        return INVALID_TBLIDX

    return m_pContainerActionPatternUnit.GetTblIdx()

def IsActionMove(self) -> "bool":
    return GetCurActionID() == BOTAP_MOVE
