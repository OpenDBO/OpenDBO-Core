# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_Knockdown.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotState_Knockdown.cpp` (107 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotState_Knockdown import *  # noqa: F403 (it is fine)
from char import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from GameMain import *  # noqa: F403 (it is fine)


def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CCharState(CHARSTATE_KNOCKDOWN, pParent)
    m_pParent.InitKnockDown()

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    m_pParent.InitKnockDown()
    if m_pParent.GetBotController():
        m_pParent.GetBotController().SetControlBlock(True)

    if GetPrevStateID() == CHARSTATE_SLEEPING:
        m_pParent.GetBuffManager().EndBuff(ACTIVE_SLEEP)

    CCharState.OnEnter()

def OnExit(self) -> None:
    if m_pParent.GetBotController():
        m_pParent.GetBotController().SetControlBlock(False)

    CCharState.OnExit()

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    CCharState.OnUpdate(dwTickDiff, fMultiple)

    m_pParent.IncKnockDownTime(dwTickDiff)

    if m_pParent.GetKnockDownTime() >= NTL_BATTLE_KNOCKDOWN_MAX_WAKEUP_TIME or (m_pParent.IsPC() == False and m_pParent.GetKnockDownTime() >= NTL_BATTLE_KNOCKDOWN_WAKEUP_TIME):
        if m_pParent.GetBuffManager().CheckAndApplyOtherStun(CHARSTATE_KNOCKDOWN, INVALID_WORD) == False:  #check if any previous stuns exist. If yes, then apply them and return true. Otherwise return false.
            m_pParent.SendCharStateStanding()

    return 0

def OnObjectMsg(self, pObjectMsg) -> "int":
    return 0

def CanTransition(self, stateID) -> "bool":
    if m_pParent.IsPC():
        if stateID == CHARSTATE_LEAVING or stateID == CHARSTATE_STANDING or stateID == CHARSTATE_DESPAWNING or stateID == CHARSTATE_TELEPORTING or stateID == CHARSTATE_FAINTING or stateID == CHARSTATE_PARALYZED or stateID == CHARSTATE_STUNNED:
            return True
    else:
        return True

    return False

def CopyTo(self, pStateDetail) -> "int":
    return None

def CopyFrom(self, pStateDetail) -> None:
    if m_pParent.GetObjType() > OBJTYPE_PC:
        if m_pParent.GetCurWorld():
            app = g_pApp

            CNtlVector rvShift(pStateDetail.sCharStateKnockdown.vShift)
            rvDestLoc: "CNtlVector" = None
            rvNewDir: "CNtlVector" = None

            if app.GetGameMain().GetWorldManager().GetDestLocAfterCollision(m_pParent.GetCurWorld(), m_pParent, rvShift, rvDestLoc, rvNewDir):
                m_pParent.SetCurLoc(rvDestLoc, m_pParent.GetCurWorld())
                m_pParent.SetCurDir(rvNewDir)
            # else
            # {
            # ERR_LOG(LOG_USER,"GetDestLocAfterCollision() failed., pWorld->GetID() = %u, m_pParent->GetCurLoc() = (%f, %f, %f)");
            # }
        else:
            ERR_LOG(LOG_USER, "The bot doesn't belong to any world.(NULL == pWorld)., m_pParent->GetID() = %u", m_pParent.GetID())
