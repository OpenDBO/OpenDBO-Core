# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SkillManager.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SkillManager.cpp` (431 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SkillManager import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    Init()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    Destroy()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self, pOwnerRef, dwMaxNumberOfSkill) -> "bool":
    if pOwnerRef == None:
        ERR_LOG(LOG_USER, "pOwnerRef is NULL")
        return False

    m_pOwnerRef = pOwnerRef

    if m_skillList.Create(dwMaxNumberOfSkill, 0):
        m_ppSkill = CSkill* [dwMaxNumberOfSkill]

        if m_ppSkill:
            for i in range(0, dwMaxNumberOfSkill):
                m_ppSkill[i] = None

            m_paTblidxInTransaction = TBLIDX[dwMaxNumberOfSkill]
            if m_paTblidxInTransaction:
                for j in range(0, dwMaxNumberOfSkill):
                    m_paTblidxInTransaction[j] = INVALID_TBLIDX

                m_dwMaxNumberOfSkill = dwMaxNumberOfSkill
                m_pOwnerRef = pOwnerRef

                return True

    Destroy()

    return False


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    while True:  # was: for(unsigned int pos = m_skillList.Begin(); pos < GetNumberOfSkill(); pos = m_skillList.Next(pos))  TODO(snake): figure out what this loop does
        if pos == m_skillList.End():
            break

        pSkill = m_skillList.GetAt(pos)
        SAFE_DELETE(pSkill)

    m_skillList.Clear()

    m_dwMaxNumberOfSkill = 0

    if m_ppSkill:
        SAFE_DELETE_ARRAY(m_ppSkill)
    if m_paTblidxInTransaction:
        SAFE_DELETE_ARRAY(m_paTblidxInTransaction)

    m_pOwnerRef = None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def TickProcess(self, dwTickDiff) -> None:
    while True:  # was: for(unsigned int pos = m_skillList.Begin(); pos != m_skillList.End(); pos = m_skillList.Next(pos))  TODO(snake): figure out what this loop does
        pSkill = m_skillList.GetAt(pos)
        if pSkill:
            pSkill.TickProcess(dwTickDiff)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def AddSkill(self, pSkill) -> "bool":
    if GetMaxNumberOfSkill() <= m_skillList.GetSize():
        return False

    if FindSkill(pSkill.GetSkillId()):
        return False

    bySkillIndex = pSkill.GetSkillIndex()
    finalSkillIndex = INVALID_BYTE

    if bySkillIndex == 255:
        for j in range(0, m_dwMaxNumberOfSkill and j != INVALID_BYTE):
            if not m_ppSkill[j]:
                finalSkillIndex = j
                break
    else:
        if m_dwMaxNumberOfSkill <= bySkillIndex:
            return False

        if m_ppSkill[bySkillIndex]:
            return False

        finalSkillIndex = bySkillIndex

    if finalSkillIndex == INVALID_BYTE:
        return False
    else:
        m_ppSkill[finalSkillIndex] = pSkill

        if m_skillList.Insert(pSkill) == m_skillList.End():
            m_ppSkill[finalSkillIndex] = None

            return False
        else:
            if bySkillIndex == INVALID_BYTE:
                pSkill.SetSkillIndex(finalSkillIndex)

            return True

    return False


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def RemoveSkill(self, tblidx) -> "bool":
    while True:  # was: for(unsigned int pos = m_skillList.Begin(); pos != m_skillList.End(); pos = m_skillList.Next(pos))  TODO(snake): figure out what this loop does
        pSkill = m_skillList.GetAt(pos)
        if pSkill and pSkill.GetSkillId() == tblidx:
            RemoveSkill_Internal(pos)
            return True

    return False


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def RemoveSkillAll(self) -> "bool":
    while not m_skillList.IsEmpty():
        pos = m_skillList.Begin()

        pSkill = m_skillList.GetAt(pos)
        if pSkill:
            SAFE_DELETE(pSkill)

        m_skillList.Remove(pos)

    for j in range(0, m_dwMaxNumberOfSkill):
        m_ppSkill[j] = None

    return True


#-----------------------------------------------------------------------------------
#		Purpose	: Check if player already has current skill
#		Return	:
#-----------------------------------------------------------------------------------
def FindSkill(self, tblidx) -> "CSkill":
    while True:  # was: for(unsigned int pos = m_skillList.Begin(); pos != m_skillList.End(); pos = m_skillList.Next(pos))  TODO(snake): figure out what this loop does
        pSkill = m_skillList.GetAt(pos)
        if pSkill and pSkill.GetSkillId() == tblidx:
            return pSkill

    return None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetSkillWithSkillIndex(self, byIndex) -> "CSkill":
    if m_dwMaxNumberOfSkill > byIndex:
        return m_ppSkill[byIndex]

    return None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def FindSkillWithSystemEffect(self, systemEffect, rListSkill) -> "bool":
    rListSkill.clear()

    while True:  # was: for(unsigned int pos = m_skillList.Begin(); pos != m_skillList.End(); pos = m_skillList.Next(pos))  TODO(snake): figure out what this loop does
        pSkill = m_skillList.GetAt(pos)
        if pSkill:
            for j in range(0, NTL_MAX_EFFECT_IN_SKILL):
                pTbldat = pSkill.GetOriginalTableData()
                if pTbldat.skill_Effect[j] == systemEffect:
                    rListSkill.push_back(pSkill)
                    break

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def FindSkillWithSystemEffectCode(self, effectCode) -> "CSkill":
    while True:  # was: for(unsigned int pos = m_skillList.Begin(); pos != m_skillList.End(); pos = m_skillList.Next(pos))  TODO(snake): figure out what this loop does
        pSkill = m_skillList.GetAt(pos)
        if pSkill:
            for j in range(0, NTL_MAX_EFFECT_IN_SKILL):
                if pSkill.GetEffectCode(j) == effectCode:
                    return pSkill

    return None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def AcquireSkillIndex(self, skillTblidxToGet) -> "BYTE":
    skillIndexToUse = INVALID_BYTE

    for j in range(0, m_dwMaxNumberOfSkill):
        if not m_ppSkill[j]:
            if skillTblidxToGet == m_paTblidxInTransaction[j]:
                return INVALID_BYTE

            if skillIndexToUse == INVALID_BYTE and m_paTblidxInTransaction[j] == INVALID_TBLIDX:
                skillIndexToUse = j

    if skillIndexToUse != INVALID_BYTE:
        m_paTblidxInTransaction[skillIndexToUse] = skillTblidxToGet

    return skillIndexToUse


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def ReleaseSkillIndex(self, skillIndex) -> None:
    if skillIndex < m_dwMaxNumberOfSkill:
        if m_paTblidxInTransaction[skillIndex] == INVALID_TBLIDX:
            ERR_LOG(LOG_USER, "The speficied skillIndex is not locked. skillIndex = %u", skillIndex)
        else:
            m_paTblidxInTransaction[skillIndex] = INVALID_TBLIDX
    else:
        ERR_LOG(LOG_USER, "skillIndex has a wrong value. skillIndex[%u] >= m_dwMaxNumberOfSkill[%u]", skillIndex, m_dwMaxNumberOfSkill)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Init(self) -> None:
    self.m_dwMaxNumberOfSkill = 0
    self.m_ppSkill = None
    self.m_paTblidxInTransaction = None
    self.m_pOwnerRef = None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def RemoveSkill_Internal(self, iterList) -> "bool":
    pSkill = m_skillList.GetAt(iterList)
    if pSkill:
        bySkillIndex = pSkill.GetSkillIndex()
        if bySkillIndex < m_dwMaxNumberOfSkill:
            m_ppSkill[bySkillIndex] = None
        else:
            ERR_LOG(LOG_USER, "skillIndex has a wrong value., skillIndex = %u, m_dwMaxNumberOfSkill = %u", bySkillIndex, m_dwMaxNumberOfSkill)

        m_skillList.Remove(iterList)

        SAFE_DELETE(pSkill)
        return True
    else:
        ERR_LOG(LOG_USER, "(NULL == pSkill)")

    return False


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CancelCasting(self) -> None:
    SetCurSkillTblidx(INVALID_TBLIDX)
