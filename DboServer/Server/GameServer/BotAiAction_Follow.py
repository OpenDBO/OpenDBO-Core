# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_Follow.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_Follow.cpp` (118 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_Follow import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from BotAiAction_FollowMove import *  # noqa: F403 (it is fine)


def __init__(self, pBot, pParty):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_FOLLOW, "BOTCONTROL_ACTION_FOLLOW")
    m_pParty = pParty
    m_bIsAddConditionWander = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    GetBot().SetActionStatusFlag(BOT_ACTIONSTATUS_PATROL, True)

def OnExit(self) -> None:
    GetBot().SetActionStatusFlag(BOT_ACTIONSTATUS_PATROL, False)

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    #	printf("CBotAiAction_Follow::OnUpdate \n");
    if GetBot().IsMoveAble():  #not sure
        if m_subControlQueue.GetCount() > 0:
            UpdateSubControlQueue(dwTickDiff, fMultiple)
        elif m_pParty:
            pPartyLeader = m_pParty.GetLeader()
            if pPartyLeader:
                if pPartyLeader.GetID() == GetBot().GetID():
                    m_status = COMPLETED
                else:
                    if GetBot().GetPartyLeaderDistance().x != INVALID_FLOAT and GetBot().GetPartyLeaderDistance().z != INVALID_FLOAT:
                        m_status = FormationType(pPartyLeader)
                    else:
                        m_status = MarineType(pPartyLeader)
        else:
            ERR_LOG(LOG_SYSTEM, "fail : Party is Null. ObjType(%d) Handle(%d) Tblidx(%u)", GetBot().GetObjType(), GetBot().GetID(), GetBot().GetTblidx())

    return m_status


def MarineType(self, pLeader) -> "int":
    #printf("CBotAiAction_Follow::MarineType \n");
    handle = INVALID_HOBJECT

    for it in range(m_pParty.Begin(), m_pParty.End()):
        if GetBot().GetID() == it.second.handle:
            break
        if handle != it.second.handle:
            if pLeader.GetID() != it.second.handle:
                handle = it.second.handle

    if handle == INVALID_HOBJECT:
        handle = pLeader.GetID()

    pTarget = g_pObjectManager.GetNpc(handle)
    if pTarget:
        if not GetBot().IsInRange(pTarget.GetCurLoc(), GetBot().GetTargetAndMeBodySizeRange(pTarget) + 2.0):
            pFollowMove = CBotAiAction_FollowMove(GetBot(), handle, pTarget.GetCurLoc(), False)
            AddSubControlQueue(pFollowMove, True)

    return m_status

def FormationType(self, pLeader) -> "int":
    CNtlVector vDiffLoc(GetBot().GetEnterLoc() - pLeader.GetEnterLoc())

    fRadian = 0.0  #pLeader->GetEnterDir().Dot(pLeader->GetCurDir());
    #if (acos(fRadian) < 0.0f)
    #	fRadian = fRadian + (NTL_PI * 2);

    #printf("X fRadian %f | %f %f %f | %f %f %f\n", fRadian, pLeader->GetEnterDir().x, pLeader->GetEnterDir().y, pLeader->GetCurDir().z, pLeader->GetCurDir().x, pLeader->GetCurDir().y, pLeader->GetCurDir().z);

    CNtlVector vDestLoc(pLeader.GetCurLoc() + RotateVector(vDiffLoc, fRadian))

    if GetBot().IsInRange(vDestLoc, 5.0) == False:
        pFollowMove = CBotAiAction_FollowMove(GetBot(), pLeader.GetID(), vDestLoc, True)
        AddSubControlQueue(pFollowMove, True)

    return m_status
