# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlShareTargetMark.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlShareTargetMark.cpp` (156 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlShareTargetMark import *  # noqa: F403 (it is fine)

# presentation
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)

# simulation
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)

def __init__(self, pSobObject):
    m_pSobObj = pSobObject
    m_pShareTargetMark = None
    m_bySlot = INVALID_BYTE
    m_type = SHARE_TARGET_NONE

def __del__(self):
    DeleteShareTargetMark()

def CreateShareTargetMark(self, bySlot, type) -> None:
    NTL_ASSERT(m_pSobObj, "m_pSobObj is NULL")
    if not m_pSobObj or (m_bySlot == bySlot and m_type == type):
        return

    if m_pShareTargetMark:
        GetSceneManager().DeleteEntity(m_pShareTargetMark)
        m_pShareTargetMark = None

    m_bySlot = bySlot
    m_type = type

    match bySlot:
        case 0:
            if type == SHARE_TARGET_NORMAL:
                m_pShareTargetMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_SHARE_TARGET_0_NORAML)
        elif type == SHARE_TARGET_ATTACK:
            m_pShareTargetMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_SHARE_TARGET_0_ATTACK)
        elif type == SHARE_TARGET_TARGET:
            m_pShareTargetMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_SHARE_TARGET_0_TARGET)
        break
        case 1:
            if type == SHARE_TARGET_NORMAL:
                m_pShareTargetMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_SHARE_TARGET_1_NORAML)
        elif type == SHARE_TARGET_ATTACK:
            m_pShareTargetMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_SHARE_TARGET_1_ATTACK)
        elif type == SHARE_TARGET_TARGET:
            m_pShareTargetMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_SHARE_TARGET_1_TARGET)
        break
        case 2:
            if type == SHARE_TARGET_NORMAL:
                m_pShareTargetMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_SHARE_TARGET_2_NORAML)
        elif type == SHARE_TARGET_ATTACK:
            m_pShareTargetMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_SHARE_TARGET_2_ATTACK)
        elif type == SHARE_TARGET_TARGET:
            m_pShareTargetMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_SHARE_TARGET_2_TARGET)
        break
        case 3:
            if type == SHARE_TARGET_NORMAL:
                m_pShareTargetMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_SHARE_TARGET_3_NORAML)
        elif type == SHARE_TARGET_ATTACK:
            m_pShareTargetMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_SHARE_TARGET_3_ATTACK)
        elif type == SHARE_TARGET_TARGET:
            m_pShareTargetMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_SHARE_TARGET_3_TARGET)
        break
        case 4:
            if type == SHARE_TARGET_NORMAL:
                m_pShareTargetMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_SHARE_TARGET_4_NORAML)
        elif type == SHARE_TARGET_ATTACK:
            m_pShareTargetMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_SHARE_TARGET_4_ATTACK)
        elif type == SHARE_TARGET_TARGET:
            m_pShareTargetMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_SHARE_TARGET_4_TARGET)
        break
        case _:
            NTL_ASSERTFAIL("Not Defined Share Target Slot")
        return

    # 타겟의 위치에 Attach 한다.
    if m_pShareTargetMark:
        vOffset = ZeroAxis
        vOffset.y = m_pSobObj.GetSobProxy().GetPLEntityHeight() + NTL_ATTACK_MARK_OFFSET
        Helper_AttachWorldPos(m_pSobObj.GetSobProxy().GetPLMainEntity(), m_pShareTargetMark, vOffset)

def DeleteShareTargetMark(self) -> None:
    if not m_pShareTargetMark:
        return

    GetSceneManager().DeleteEntity(m_pShareTargetMark)
    m_pShareTargetMark = None
    m_bySlot = INVALID_BYTE
    m_type = SHARE_TARGET_NONE

    # 공유 타겟 정보도 삭제한다.
    nSlot = Logic_isPartyShareTarget(m_pSobObj.GetSerialID())
    if nSlot != -1:
        pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
        if pSobAvatar:
            pSobAvatar.GetParty().GetShareTargetInfos()[nSlot].hTarget = INVALID_SERIAL_ID


def IsShareTargeting(self) -> "RwBool":
    return (m_type != SHARE_TARGET_NONE)
