# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/RangeCheck.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/RangeCheck.cpp` (103 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from RangeCheck import *  # noqa: F403 (it is fine)
from char import *  # noqa: F403 (it is fine)


def __init__(self, pChar, eRangeCheckType):
    m_pParent = pChar
    m_eRangeCheckType = eRangeCheckType

def __del__(self):
    pass  # TODO(snake): port the rest of this



def AddBot(self, pChar) -> None:
    if pChar:
        if m_eRangeCheckType == eSINGLENESS:
            AddSinglenessBot(pChar)
        elif m_eRangeCheckType == eSEVERAL:
            AddSeveralBot(pChar)
        else:
            ERR_LOG(LOG_SYSTEM, "fail : m_eRangeCheckType(%d)", m_eRangeCheckType)
    else:
        ERR_LOG(LOG_SYSTEM, "fail : NULL == pBot")


def ResultSinglenessBot(self) -> "CCharacter":
    return self.m_sRangeCheckData_Singleness.pChar


def ResultSeveralBot(self, rBotList, nContainerSize) -> None:
    rBotList.clear()

    for P in :iterator it = m_mapRangeCheck.begin(); it != m_mapRangeCheck.end(); it += 1:
        if rBotList.size() >= nContainerSize:
            break

        rBotList.push_back(it.second.pChar)


def IsEmptySeveral(self) -> "bool":
    if m_eRangeCheckType != eSEVERAL:
        ERR_LOG(LOG_SYSTEM, "fail : eSEVERAL != m_eRangeCheckType(%d)", m_eRangeCheckType)

    return m_mapRangeCheck.empty()


def AddSinglenessBot(self, pChar) -> None:
    if pChar:
        CNtlVector vTemp(pChar.GetCurLoc().operator-(m_pParent.GetCurLoc()))
        vTemp.y = 0.0
        fRangeDiff = vTemp.Length()
        if m_sRangeCheckData_Singleness.pChar:
            if m_sRangeCheckData_Singleness.fRangeDiff > fRangeDiff:
                m_sRangeCheckData_Singleness.pChar = pChar
                m_sRangeCheckData_Singleness.fRangeDiff = fRangeDiff
        else:
            m_sRangeCheckData_Singleness.pChar = pChar
            m_sRangeCheckData_Singleness.fRangeDiff = fRangeDiff
    else:
        ERR_LOG(LOG_SYSTEM, "fail : NULL == pBot")


def AddSeveralBot(self, pChar) -> None:
    if pChar:
        CNtlVector vTemp(pChar.GetCurLoc().operator-(m_pParent.GetCurLoc()))
        vTemp.y = 0.0
        fRangeDiff = vTemp.Length()

        sRANGECHECK_DATA sRangeData(pChar, fRangeDiff)
        m_mapRangeCheck.insert(RANGECHECK_VALUE(fRangeDiff, sRangeData))
    else:
        ERR_LOG(LOG_SYSTEM, "fail : NULL == pBot")
