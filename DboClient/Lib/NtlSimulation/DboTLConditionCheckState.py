# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTLConditionCheckState.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTLConditionCheckState.cpp` (132 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from DboTLConditionCheckState import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simulation
from NtlCameraManager import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#	CDboConditionCheck_MouseDrag
#////////////////////////////////////////////////////////////////////////

def Update(self, fElapsed) -> "VOID":
    fCurYaw = GetNtlGameCameraManager().GetYaw()
    fDiff = fabs(m_fYaw) - fabs(fCurYaw)

    if fabs(fDiff) > 90.:
        m_fYaw = fCurYaw
        Logic_SendTutorialCondition(ETL_CONDITION_TYPE_MOUSE_DRAG)


#////////////////////////////////////////////////////////////////////////
#	CDboConditionCheck_Mob_Target
#////////////////////////////////////////////////////////////////////////

def HandleEvents(self, pMsg) -> "VOID":
    NTL_FUNCTION("CDboConditionCheck_CheckPoint::HandleEvents")

    if pMsg.Id == g_EventDirectionNfy:
        pEvent = SNtlEventDirectionNfy( pMsg.pData )

        if not pEvent.bCreate:
            Logic_SendTutorialCondition(ETL_CONDITION_TYPE_IN_CHECK_POINT)

    NTL_RETURNVOID()


#////////////////////////////////////////////////////////////////////////
#	CDboConditionCheck_Mob_Target
#////////////////////////////////////////////////////////////////////////

def HandleEvents(self, pMsg) -> "VOID":
    NTL_FUNCTION("CDboConditionCheck_MouseDrag::HandleEvents")

    if pMsg.Id == g_EventSobTargetInfoUpdate:
        pTartgetUpdate = SNtlEventSobTargetInfoUpdate(pMsg.pData)

        if pTartgetUpdate.bShow:
            if INVALID_SERIAL_ID == pTartgetUpdate.hSerialId:
                NTL_RETURNVOID()

            pSobObj = GetNtlSobManager().GetSobObject( pTartgetUpdate.hSerialId )
            if pSobObj:
                if pSobObj.GetClassID() == SLCLASS_MONSTER:
                    Logic_SendTutorialCondition(ETL_CONDITION_TYPE_MOB_TARGET)

    NTL_RETURNVOID()


#////////////////////////////////////////////////////////////////////////
#	CDboConditionCheck_Mob_NormalAttack
#////////////////////////////////////////////////////////////////////////

def HandleEvents(self, pMsg) -> "VOID":
    NTL_FUNCTION("CDboConditionCheck_Mob_NormalAttack::HandleEvents")

    if pMsg.Id == g_EventSobAttack:
        pEvent = SNtlEventSobAttack( pMsg.pData )

        if pEvent.hAttackerSerialId == Logic_GetAvatarHandle():
            pSobObj = GetNtlSobManager().GetSobObject( pEvent.hDefenderSerialId )
            if pSobObj:
                if pSobObj.GetClassID() == SLCLASS_MONSTER:
                    Logic_SendTutorialCondition(ETL_CONDITION_TYPE_MOB_NORMAL_ATTACK)

    NTL_RETURNVOID()


#////////////////////////////////////////////////////////////////////////
#	CDboConditionCheck_Mob_SkillAttack
#////////////////////////////////////////////////////////////////////////

def HandleEvents(self, pMsg) -> "VOID":
    NTL_FUNCTION("CDboConditionCheck_Mob_SkillAttack::HandleEvents")

    if pMsg.Id == g_EventSobSkillAction:
        pEvent = SNtlEventSobSkillAction( pMsg.pData )

        if pEvent.hSerialId == Logic_GetAvatarHandle():
            pSobObj = GetNtlSobManager().GetSobObject( pEvent.hTargetSerialId )
            if pSobObj:
                if pSobObj.GetClassID() == SLCLASS_MONSTER:
                    Logic_SendTutorialCondition(ETL_CONDITION_TYPE_MOB_SKILL_ATTACK)

    NTL_RETURNVOID()
