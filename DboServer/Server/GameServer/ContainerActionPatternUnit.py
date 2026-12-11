# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ContainerActionPatternUnit.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ContainerActionPatternUnit.cpp` (131 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ContainerActionPatternUnit import *  # noqa: F403 (it is fine)


def __init__(self):
    m_bIsDestroy = False
    m_vecActionPattern.clear()
    m_actionpatternTblIdx = INVALID_TBLIDX

def __del__(self):
    if not m_bIsDestroy:
        Destroy()


def Create(self, actionpatternTblID, nActionPatternFieldSize) -> "bool":
    if actionpatternTblID == INVALID_TBLIDX:
        ERR_LOG(LOG_BOTAI, "fail : INVALID_TBLIDX == actionpatternTblID")
    elif nActionPatternFieldSize < MAX_SAVECOUNT_ACTIONPATTERN_FIELD:
        m_actionpatternTblIdx = actionpatternTblID
        m_vecActionPattern.reserve(nActionPatternFieldSize)
        return True
    else:
        ERR_LOG(LOG_BOTAI, "fail : MAX_SAVECOUNT_ACTIONPATTERN_FIELD(%d) <= nActionPatternFieldSize(%d), actionpatternTblID = %u", MAX_SAVECOUNT_ACTIONPATTERN_FIELD, nActionPatternFieldSize, actionpatternTblID)

    return False

def Destroy(self) -> None:
    m_bIsDestroy = True
    AllDeleteActionPattern()

def AddActionPattern(self, pActionUnit) -> "bool":
    if pActionUnit:
        if m_vecActionPattern.size() < MAX_SAVECOUNT_ACTIONPATTERN_FIELD:
            m_vecActionPattern.push_back(pActionUnit)
            return True
        else:
            ERR_LOG(LOG_BOTAI, "fail : MAX_SAVECOUNT_ACTIONPATTERN_FIELD(%d) <= m_vecActionPattern.size(%d), m_actionpatternTblIdx = %u", MAX_SAVECOUNT_ACTIONPATTERN_FIELD, m_vecActionPattern.size(), m_actionpatternTblIdx)
    else:
        ERR_LOG(LOG_BOTAI, "fail : NULL == pActionUnit")

    return False

def GetActionPattern(self, apField) -> "CActionPatternUnit":
    if apField == INVALID_ACTIONPATTERN_FIELD:
        ERR_LOG(LOG_BOTAI, "fail : INVALID_ACTIONPATTERN_FIELD(%d) == apField", apField)
    elif apField < MAX_SAVECOUNT_ACTIONPATTERN_FIELD:
        if m_vecActionPattern.size() > apField:
            return m_vecActionPattern[apField]
        else:
            ERR_LOG(LOG_BOTAI, "fail : m_vecActionPattern.size()(%u) <= apField(%u), m_actionpatternTblIdx = %u", m_vecActionPattern.size(), apField, m_actionpatternTblIdx)
    else:
        ERR_LOG(LOG_BOTAI, "fail : MAX_SAVECOUNT_ACTIONPATTERN_FIELD(%d) <= apField(%u), m_actionpatternTblIdx = %u", MAX_SAVECOUNT_ACTIONPATTERN_FIELD, apField, m_actionpatternTblIdx)

    return None

def DeleteActionPattern(self, apField) -> "bool":
    if apField == INVALID_ACTIONPATTERN_FIELD:
        ERR_LOG(LOG_BOTAI, "fail : INVALID_ACTIONPATTERN_FIELD(%d) == apField", apField)
    elif m_vecActionPattern.size() > apField:
        pUnit = m_vecActionPattern[apField]
        if pUnit:
            del pUnit
        m_vecActionPattern[apField] = None

        return True
    else:
        ERR_LOG(LOG_BOTAI, "fail : m_vecActionPattern.size()(%u) <= apField(%u), m_actionpatternTblIdx = %u", m_vecActionPattern.size(), apField, m_actionpatternTblIdx)

    return False

def AllDeleteActionPattern(self) -> None:
    it = m_vecActionPattern.begin()
    while True:  # was: for(; it != m_vecActionPattern.end(); it++)  TODO(snake): figure out what this loop does
        pUnit = *it
        if pUnit:
            del pUnit

    m_vecActionPattern.clear()

def GetCount(self) -> "int":
    return m_vecActionPattern.size()

def GetTblIdx(self) -> "TBLIDX":
    return self.m_actionpatternTblIdx
