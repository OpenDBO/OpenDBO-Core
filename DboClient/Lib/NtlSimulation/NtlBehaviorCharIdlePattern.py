# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorCharIdlePattern.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorCharIdlePattern.cpp` (234 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlBehaviorCharIdlePattern import *  # noqa: F403 (it is fine)

#shared
from NtlActionPattern import *  # noqa: F403 (it is fine)
from MobMovePatternTable import *  # noqa: F403 (it is fine)
from GraphicDataTable import *  # noqa: F403 (it is fine)

# simulation
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSobMonsterAttr import *  # noqa: F403 (it is fine)

def __init__(self):
    m_eCurrPattern = IDLE_PATTERN_NORMAL_IDLE
    m_byCurrTime = 0.0
    m_byIdleTime = 0.0
    m_pActor = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def IsVaildIncrementPattern(self) -> "RwBool":
    pSobMobAttr = CNtlSobMonsterAttr( m_pActor.GetSobAttr() )
    byPatternId = pSobMobAttr.GetMovePatternId()

    byPatternId += 1

    pMovePatternTblData = pSobMobAttr.GetMovePatternTbl()

    byPatternValue = pMovePatternTblData.abyPattern[byPatternId]
    if byPatternValue == INVALID_ACTIONPATTERNID:
        return False

    if byPatternValue == BOTAP_MOVE:
        return False

    return True

def IncrementTablePatternId(self) -> None:
    # move pattern id를 증가시킨다.
    pSobMobAttr = CNtlSobMonsterAttr( m_pActor.GetSobAttr() )
    byPatternId = pSobMobAttr.GetMovePatternId()

    byPatternId += 1

    pMovePatternTblData = pSobMobAttr.GetMovePatternTbl()

    if pMovePatternTblData.abyPattern[byPatternId] == INVALID_ACTIONPATTERNID:
        return

    pSobMobAttr.SetMovePatternId(byPatternId)

def GetTablePatternId(self) -> "RwUInt8":
    pSobMobAttr = CNtlSobMonsterAttr( m_pActor.GetSobAttr() )
    byPatternId = pSobMobAttr.GetMovePatternId()

    pMovePatternTblData = pSobMobAttr.GetMovePatternTbl()

    return pMovePatternTblData.abyPattern[byPatternId]


def GetCurrentUnitId(self) -> "RwUInt8":
    # move pattern id를 증가시킨다.
    pSobMobAttr = CNtlSobMonsterAttr( m_pActor.GetSobAttr() )
    return pSobMobAttr.GetMovePatternId()

def MoveProc(self) -> None:
    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())

    uiCurrAnimKey = pSobProxy.GetBaseAnimationKey()
    if uiCurrAnimKey != NML_IDLE_LOOP:
        if m_pActor.IsAirMode():
            pSobProxy.SetBaseAnimation(FLYING_STAND_IDLE)
        else:
            pSobProxy.SetBaseAnimation(NML_IDLE_LOOP)

    m_eCurrPattern = IDLE_PATTERN_MOVE

def NormalIdleProc(self, fLifeTime) -> None:
    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())

    uiCurrAnimKey = pSobProxy.GetBaseAnimationKey()
    if uiCurrAnimKey != NML_IDLE_LOOP:
        pSobProxy.SetBaseAnimation(NML_IDLE_LOOP)

    m_byCurrTime = 0.0
    m_byIdleTime = fLifeTime
    m_eCurrPattern = IDLE_PATTERN_NORMAL_IDLE

def ExceptIdleProc(self) -> None:
    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())

    uiCurrAnimKey = pSobProxy.GetBaseAnimationKey()
    if uiCurrAnimKey != NML_IDLE_LOOP:
        pSobProxy.SetBaseAnimation(NML_IDLE_LOOP)

    m_byCurrTime = 0.0
    m_byIdleTime = 10000.0
    m_eCurrPattern = IDLE_PATTERN_NORMAL_IDLE

def NormalSpecialIdleProc(self, ePattern) -> None:
    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())

    uiCurrAnimKey = pSobProxy.GetBaseAnimationKey()

    if ePattern == IDLE_PATTERN_SPECIAL_IDLE1:
        if uiCurrAnimKey != NML_IDLE_01:
            pSobProxy.SetBaseAnimation(NML_IDLE_01, False)

        m_eCurrPattern = IDLE_PATTERN_SPECIAL_IDLE1
    else:
        if uiCurrAnimKey != NML_IDLE_02:
            pSobProxy.SetBaseAnimation(NML_IDLE_02, False)

        m_eCurrPattern = IDLE_PATTERN_SPECIAL_IDLE2

    m_byCurrTime = 0.0
    m_byIdleTime = 0.0

def CurrentUnitProc(self) -> None:
    byPatternId = GetTablePatternId()

    if byPatternId == BOTAP_MOVE:
        MoveProc()

    elif byPatternId == BOTAP_IDLE1:
        NormalIdleProc( BOTAP_IDLE1_SECOND/1000.0 )

    elif byPatternId == BOTAP_IDLE2:
        NormalIdleProc( BOTAP_IDLE2_SECOND/1000.0 )

    elif byPatternId == BOTAP_MIDLE1:
        NormalSpecialIdleProc(IDLE_PATTERN_SPECIAL_IDLE1)

    elif byPatternId == BOTAP_MIDLE2:
        NormalSpecialIdleProc(IDLE_PATTERN_SPECIAL_IDLE2)


def SetActor(self, pActor) -> None:
    m_pActor = pActor

    ExceptIdleProc()
    #
    # RwUInt8 byPatternId = GetTablePatternId();
    #
    # if(byPatternId == (RwUInt8)BOTAP_MOVE)
    # {
    # NextUnit();
    # }
    # else
    # {
    # CurrentUnitProc();
    # }

def Update(self, fElapsed) -> None:
    if m_eCurrPattern == IDLE_PATTERN_NORMAL_IDLE:
        m_byCurrTime += fElapsed

        if m_byCurrTime >= m_byIdleTime:
            NextUnit()

def NextUnit(self) -> None:
    if IsVaildIncrementPattern():
        IncrementTablePatternId()
        CurrentUnitProc()
    else:
        ExceptIdleProc()

def SyncUnit(self) -> None:
    CurrentUnitProc()
