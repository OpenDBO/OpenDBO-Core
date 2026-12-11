# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_RegisterBuff.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_RegisterBuff.cpp` (97 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_RegisterBuff import *  # noqa: F403 (it is fine)
from WPSNodeAction_RegisterBuff import *  # noqa: F403 (it is fine)
from Monster import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CScriptAlgoAction(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CWPSNodeAction_RegisterBuff(pControlScriptNode)
    if pAction:
        m_eTargetType = pAction.m_eTargetType
        m_dwTargetIndex = pAction.m_dwTargetIndex
        m_SkillId = pAction.m_SkillId

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CWPSNodeAction_RegisterBuff", pControlScriptNode)
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    pSkillTbldat = g_pTableContainer.GetSkillTable().FindData(m_SkillId)
    if pSkillTbldat == None:
        m_status = COMPLETED
        return m_status

    aBuffParameter = [None] * NTL_MAX_EFFECT_IN_SKILL  # was sDBO_BUFF_PARAMETER[NTL_MAX_EFFECT_IN_SKILL]
    aeEffectCode = [None] * NTL_MAX_EFFECT_IN_SKILL  # was eSYSTEM_EFFECT_CODE[NTL_MAX_EFFECT_IN_SKILL]

    for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
        aBuffParameter[i].byBuffParameterType = DBO_BUFF_PARAMETER_TYPE_DEFAULT
        aBuffParameter[i].buffParameter.fParameter = (pSkillTbldat.aSkill_Effect_Value[i])
        aBuffParameter[i].buffParameter.dwRemainValue = pSkillTbldat.aSkill_Effect_Value[i]

        aeEffectCode[i] = g_pTableContainer.GetSystemEffectTable().GetEffectCodeWithTblidx(pSkillTbldat.skill_Effect[i])

    dwKeepTime = pSkillTbldat.dwKeepTimeInMilliSecs

    if m_eTargetType == OBJTYPE_NPC:
        pNpc = GetOwner().FindNpc(m_dwTargetIndex)

        if pNpc == None and GetOwner().GetWorld():
            pNpc = GetOwner().GetWorld().FindNpc(m_dwTargetIndex)

        if pNpc == None or not pNpc.IsInitialized():  #did we already remove the npc?
            m_status = COMPLETED
            return m_status

        if not pNpc.IsFainting():
            pNpc.GetBuffManager().RegisterBuff(dwKeepTime, aeEffectCode, aBuffParameter, INVALID_HOBJECT, BUFF_TYPE_BLESS, pSkillTbldat)
    else:
        dwCount = GetOwner().GetSpawnGroupCount(m_dwTargetIndex)
        hMonster = GetOwner().GetSpawnGroupFirst(m_dwTargetIndex)

        for i in range(0, dwCount):
            pMob = g_pObjectManager.GetMob(hMonster)
            if pMob and pMob.IsInitialized() and not pMob.IsFainting():
                pMob.GetBuffManager().RegisterBuff(dwKeepTime, aeEffectCode, aBuffParameter, INVALID_HOBJECT, BUFF_TYPE_BLESS, pSkillTbldat)

            hMonster = GetOwner().GetSpawnGroupNext(m_dwTargetIndex)

    m_status = COMPLETED
    return m_status
