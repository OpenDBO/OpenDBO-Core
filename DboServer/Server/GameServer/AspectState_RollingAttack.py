# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AspectState_RollingAttack.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/AspectState_RollingAttack.cpp` (128 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from AspectState_RollingAttack import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)


def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CAspectState(ASPECTSTATE_ROLLING_ATTACK, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    if m_pParent.IsInitialized():
        if m_pParent.IsSleeping() == False:
            m_pParent.GetStateManager().AddConditionState(CHARCOND_AFTEREFFECT, None, True)

        m_pParent.ChangeAttackProgress(False)
        m_pParent.SetFightMode(False)

        if m_pParent.IsPC():
            (m_pParent).SetAttackTarget(INVALID_HOBJECT)

        m_pParent.SetSpecialSkillTblidx(INVALID_TBLIDX)

    CAspectState.OnExit()

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    m_dwLastTransformEffect += dwTickDiff

    fDif = (m_pParent.GetRunSpeed() / m_pParent.GetWalkingSpeed() * 100.) - 100.
    dwDelay = NTL_BATTLE_ATTACK_DELAY_TIME - (NTL_BATTLE_ATTACK_DELAY_TIME * (fDif / 100.))
    if dwDelay < 300:
        dwDelay = 300
    elif dwDelay > 5000:
        dwDelay = 5000

    #	printf("m_pParent->GetRunSpeed() %f, m_pParent->GetWalkingSpeed() %f, dwDelay: %u, fDif %f \n", m_pParent->GetLastRunSpeed(), m_pParent->GetWalkingSpeed(), dwDelay, fDif);
    #	printf("m_pParent->GetCharStateID(): %u \n", m_pParent->GetCharStateID());
    if m_dwLastTransformEffect >= dwDelay:
        m_dwLastTransformEffect = 0

        if m_pParent.IsPC() == False:
            return 0

        if m_pParent.GetCurWorldCell():
            (m_pParent).UpdateBattleCombatMode(True)

            nHits = 0

            nLoopCount = 0
            nLoopCount2 = 0

            pSkill = m_pParent.GetSkillManager().FindSkill(m_pParent.GetSpecialSkillTblidx())
            if pSkill:
                page = m_pParent.GetCurWorldCell().GetCellQuadPage(m_pParent.GetCurLoc())
                for dir in range(CWorldCell.QUADDIR_SELF, CWorldCell.QUADDIR_VERTICAL + 1):
                    pWorldCellSibling = m_pParent.GetCurWorldCell().GetQuadSibling(page, (CWorldCell.QUADDIR)dir)
                    if pWorldCellSibling:
                        pTarget = pWorldCellSibling.GetObjectList().GetFirst(OBJTYPE_PC)
                        while pTarget and pTarget.IsInitialized():
                            nLoopCount += 1
                            if nLoopCount > 5000:
                                ERR_LOG(LOG_GENERAL, "INFINITE LOOP FOUND")

                            if m_pParent.IsInRange(pTarget, m_pParent.GetObjectRadius() + 3.0):
                                if m_pParent.IsAttackable(pTarget):
                                    m_pParent.SpecialAttackAction(pTarget, DBO_SPECIAL_ATTACK_TYPE_ROLLING_ATTACK, 1, m_pParent.GetSpecialSkillTblidx(), pSkill)

                                    if nHits += 1 >= NTL_MAX_NUMBER_OF_SKILL_TARGET:
                                        return 0

                            pTarget = pWorldCellSibling.GetObjectList().GetNext(pTarget.GetWorldCellObjectLinker())

                        pMob = pWorldCellSibling.GetObjectList().GetFirst(OBJTYPE_MOB)
                        while pMob and pMob.IsInitialized():
                            nLoopCount2 += 1
                            if nLoopCount2 > 5000:
                                ERR_LOG(LOG_GENERAL, "INFINITE LOOP FOUND")

                            if m_pParent.IsInRange(pMob, m_pParent.GetObjectRadius() + 3.0):
                                if m_pParent.IsAttackable(pMob):
                                    m_pParent.SpecialAttackAction(pMob, DBO_SPECIAL_ATTACK_TYPE_ROLLING_ATTACK, 1, m_pParent.GetSpecialSkillTblidx(), pSkill)

                                    if nHits += 1 >= NTL_MAX_NUMBER_OF_SKILL_TARGET:
                                        return 0

                            pMob = pWorldCellSibling.GetObjectList().GetNext(pMob.GetWorldCellObjectLinker())

    return True
