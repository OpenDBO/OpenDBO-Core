# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/HtbSkillManager.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/HtbSkillManager.cpp` (277 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from CPlayer.h_..include_htbskillmanager.h___htbskill import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from NtlPacketGQ import *  # noqa: F403 (it is fine)



def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this



def Create(self, pOwnerRef) -> "bool":
    m_pPlayerRef = pOwnerRef

    if m_htbList.Create(NTL_HTB_MAX_PC_HAVE_HTB_SKILL, 0):
        m_ppHtbSkill = CHtbSkill*[NTL_HTB_MAX_PC_HAVE_HTB_SKILL]

        for i in range(0, NTL_HTB_MAX_PC_HAVE_HTB_SKILL):
            m_ppHtbSkill[i] = None

        return True

    Destroy()

    return True


def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this


def Init(self) -> None:
    m_pPlayerRef = None


def TickProcess(self, dwTickDiff) -> None:
    while True:  # was: for(unsigned int pos = m_htbList.Begin(); pos != m_htbList.End(); pos = m_htbList.Next(pos))  TODO(snake): figure out what this loop does
        pHtb = m_htbList.GetAt(pos)
        if pHtb:
            pHtb.TickProcess(dwTickDiff)


def LearnHtbSkill(self, skillTblidx, rwResultCode) -> None:
    rwResultCode = GAME_FAIL

    if NTL_HTB_MAX_PC_HAVE_HTB_SKILL > m_htbList.GetSize():
        pHtbData = g_pTableContainer.GetHTBSetTable().FindData(skillTblidx)
        if pHtbData:
            if CanLearnHtbSkill(pHtbData.tblidx, rwResultCode):  #check if current skill already learned
                if m_pPlayerRef.GetLevel() >= pHtbData.byRequire_Train_Level:  #check required lvl
                    if Dbo_CheckClass(m_pPlayerRef.GetClass(), pHtbData.dwPC_Class_Bit_Flag) == True:  #check class
                        rwResultCode = GAME_SUCCESS

                        pSkill = CHtbSkill

                        if pSkill.Create(pHtbData, m_pPlayerRef, INVALID_BYTE, 0):
                            AddHtbSkill(pSkill)
                        else:
                            ERR_LOG(LOG_GENERAL, "fail : htb skill create fail. Player[%u] htb skill tblidx[%u]", m_pPlayerRef.GetCharID(), pHtbData.tblidx)

                        pSkill.OnLearnHtbSkill()
                    else:
                        rwResultCode = GAME_SKILL_TRIED_TO_LEARN_WRONG_CLASS_SKILL
                else:
                    rwResultCode = GAME_SKILL_TOO_HIGH_LEVEL_TO_TRAIN
            else:
                rwResultCode = GAME_SKILL_ALREADY_MASTERED_SKILL
        else:
            rwResultCode = GAME_SKILL_NOT_EXISTING_SKILL
    else:
        rwResultCode = GAME_SKILL_NO_EMPTY_SKILL_SLOT


def AddHtbSkill(self, pHtbSkill) -> "bool":
    bySkillIndex = pHtbSkill.GetSkillIndex()
    finalSkillIndex = INVALID_BYTE

    if bySkillIndex == 255:
        for j in range(0, NTL_HTB_MAX_PC_HAVE_HTB_SKILL and j != INVALID_BYTE):
            if not m_ppHtbSkill[j]:
                finalSkillIndex = j
                break
    else:
        if NTL_HTB_MAX_PC_HAVE_HTB_SKILL <= bySkillIndex:
            return False

        if m_ppHtbSkill[bySkillIndex]:
            return False

        finalSkillIndex = bySkillIndex

    if finalSkillIndex == INVALID_BYTE:
        return False
    else:
        m_ppHtbSkill[finalSkillIndex] = pHtbSkill

        if m_htbList.Insert(pHtbSkill) == m_htbList.End():
            m_ppHtbSkill[finalSkillIndex] = None

            return False
        else:
            if bySkillIndex == INVALID_BYTE:
                pHtbSkill.SetSkillIndex(finalSkillIndex)

            return True

    return False

def GetHtbSkill(self, bySlot) -> "CHtbSkill":
    return m_ppHtbSkill[bySlot]


def FindHtbSkill(self, tblidx) -> "CHtbSkill":
    while True:  # was: for(unsigned int pos = m_htbList.Begin(); pos != m_htbList.End(); pos = m_htbList.Next(pos))  TODO(snake): figure out what this loop does
        pHtb = m_htbList.GetAt(pos)
        if pHtb and pHtb.GetHtbID() == tblidx:
            return pHtb

    return None


def CanLearnHtbSkill(self, tblidx, rwResultCode) -> "bool":
    if m_htbList.GetSize() == NTL_HTB_MAX_PC_HAVE_HTB_SKILL:  #already learned max amount of htb skills
        rwResultCode = 618  #GAME_SKILL_NO_EMPTY_SKILL_SLOT
        return False

    if FindHtbSkill(tblidx):  #already has htb skill
        rwResultCode = 620  #GAME_SKILL_ALREADY_MASTERED_SKILL
        return False

    return True


def LearnHtb(self, skillTblidx, rwResultCode) -> None:
    pass  # TODO(snake): port the rest of this


def CopyToInfo(self, pHtbInfo) -> "int":
    nSize = 0

    while True:  # was: for(unsigned int pos = m_htbList.Begin(); pos != m_htbList.End(); pos = m_htbList.Next(pos))  TODO(snake): figure out what this loop does
        pHtb = m_htbList.GetAt(pos)
        if pHtb:
                nSize += pHtb.CopyToInfo(pHtbInfo[pos])

    return nSize


def CopyToData(self, pHtbData) -> "int":
    nSize = 0

    while True:  # was: for(unsigned int pos = m_htbList.Begin(); pos != m_htbList.End(); pos = m_htbList.Next(pos))  TODO(snake): figure out what this loop does
        pHtb = m_htbList.GetAt(pos)
        if pHtb:
                nSize += pHtb.CopyToData(pHtbData)
                pHtbData += 1

    return nSize


def _SaveHtbCooldowns(self) -> None:
    app = g_pApp

    CNtlPacket packet(len(sGQ_SAVE_HTB_DATA_REQ))
    res = packet.GetPacketData()
    res.wOpCode = GQ_SAVE_HTB_DATA_REQ
    res.charId = m_pPlayerRef.GetCharID()
    res.handle = m_pPlayerRef.GetID()
    res.bySkillCount = 0

    while True:  # was: for(unsigned int pos = m_htbList.Begin(); pos != m_htbList.End(); pos = m_htbList.Next(pos))  TODO(snake): figure out what this loop does
        pHtb = m_htbList.GetAt(pos)
        if pHtb:
            res.asHTBSkill[res.bySkillCount].dwSkillTime = pHtb.GetCoolTimeRemaining()
            res.asHTBSkill[res.bySkillCount += 1].skillId = pHtb.GetHtbID()

    if res.bySkillCount > 0:
        packet.SetPacketLen(len(sGQ_SAVE_HTB_DATA_REQ))
        app.SendTo(app.GetQueryServerSession(), packet)
