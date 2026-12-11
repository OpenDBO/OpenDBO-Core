# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_FollowMove.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_FollowMove.cpp` (161 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_FollowMove import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from BotAiAction_NavMove import *  # noqa: F403 (it is fine)


def __init__(self, pBot, hTarget, vDestLoc, bIsFormationType):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_FOLLOW_MOVE, "BOTCONTROL_ACTION_FOLLOW_MOVE")
    self.m_hTarget = hTarget
    self.m_vDestLoc.operator=(vDestLoc)
    self.m_bIsFormationType = bIsFormationType

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    pTarget = g_pObjectManager.GetChar(m_hTarget)
    if pTarget:
        if m_bIsFormationType:
            pNavMove = CBotAiAction_NavMove(GetBot(), m_vDestLoc, False, False, CNtlVector.INVALID_XZ, CNtlVector.ZERO, INVALID_FLOAT)
            if not AddSubControlQueue(pNavMove, True):
                m_status = FAILED
        else:
            pass  # TODO(snake): port the rest of this
            #GetBot()->SendRunFlagIfNeeded(false);
            # v10 = CBotAiBase::GetBot((CBotAiBase *)&v25->vfptr);
            # v23 = CBotNpc::GetTargetAndMeBodySizeRange(v10, pTarget);
            # pBot = (CBot *)CBotAiBase::GetBot((CBotAiBase *)&v25->vfptr);
            # v11 = CBotAiBase::GetBot((CBotAiBase *)&v25->vfptr);
            # v12 = CBot::GetPacketSender((CBot *)&v11->vfptr);
            # bHaveSecondDestLoc[0] = 0;
            #	CPacketSender::Send_FollowMove(v12, pBot, v25->m_hTarget, v23, 0);

def OnExit(self) -> None:
    GetBot().SendCharStateStanding()

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if UpdateSubControlList(dwTickDiff, fMultiple) == CHANGED:
        m_status = INACTIVATED
    else:
        UpdateSubControlQueue(dwTickDiff, fMultiple)
            if m_bIsFormationType:
                pLeader = g_pObjectManager.GetNpc(m_hTarget)
                if pLeader:
                    m_status = FormationType(pLeader)
                else:
                    m_status = FAILED
            else:
                pLeader = g_pObjectManager.GetNpc(m_hTarget)
                if pLeader:
                    m_status = MarineType(pLeader)
                else:
                    m_status = FAILED

    return m_status


def MarineType(self, pLeader) -> "int":
    if GetBot().IsInRange(pLeader.GetCurLoc(), GetBot().GetTargetAndMeBodySizeRange(pLeader) + 2.0):
        m_status = COMPLETED
    else:
        pass  # TODO(snake): port the rest of this
        # v7 = CBotAiBase::GetBot((CBotAiBase *)&v20->vfptr);
        # v16 = CBotNpc::GetTargetAndMeBodySizeRange(v7, (CBot *)&pTargeta->vfptr) + FOLLOW_RUN_RANGE_21;
        # v8 = CBotAiBase::GetBot((CBotAiBase *)&v20->vfptr);
        # if (CSpawnObject::IsInRange((CSpawnObject *)&v8->vfptr, (CSpawnObject *)&pTargeta->vfptr, v16, v16))
        # {
        # v10 = CBotAiBase::GetBot((CBotAiBase *)&v20->vfptr);
        # CBotNpc::SendRunFlagIfNeeded(v10, 0);
        # }
        # else
        # {
        # v9 = CBotAiBase::GetBot((CBotAiBase *)&v20->vfptr);
        # CBotNpc::SendRunFlagIfNeeded(v9, 1);
        # }

        # v11 = CBotAiBase::GetBot((CBotAiBase *)&v20->vfptr);
        # v17 = CBotNpc::GetTargetAndMeBodySizeRange(v11, (CBot *)&pTargeta->vfptr);
        # hTarget = CGameObject::GetHandle((CGameObject *)&pTargeta->vfptr);
        # pBot = (CBot *)CBotAiBase::GetBot((CBotAiBase *)&v20->vfptr);
        # v12 = CBotAiBase::GetBot((CBotAiBase *)&v20->vfptr);
        # v13 = CBot::GetPacketSender((CBot *)&v12->vfptr);
        # CPacketSender::Send_FollowMove(v13, pBot, hTarget, v17, 0);

    return m_status

def FormationType(self, pLeader) -> "int":
    if GetBot().IsInRange(m_vDestLoc, GetBot().GetTargetAndMeBodySizeRange(pLeader) + 10.0):
        CNtlVector vDiffLoc(GetBot().GetEnterLoc() - pLeader.GetEnterLoc())

        fRadian = 0.0  # pLeader->GetEnterDir().Dot(pLeader->GetCurDir());
        #if (acos(fRadian) < 0.0f)
        #	fRadian = fRadian + (NTL_PI * 2);

        #printf("fRadian %f | %f %f %f | %f %f %f\n", fRadian, pLeader->GetEnterDir().x, pLeader->GetEnterDir().y, pLeader->GetCurDir().z, pLeader->GetCurDir().x, pLeader->GetCurDir().y, pLeader->GetCurDir().z);

        m_vDestLoc = pLeader.GetCurLoc() + RotateVector(vDiffLoc, fRadian)

        if GetBot().IsInRange(m_vDestLoc, 5.0):
            m_status = COMPLETED
        else:
            RemoveSubControlQueue(BOTCONTROL_ACTION_NAVMOVE)

            bRun = True

            if GetBot().IsInRange(m_vDestLoc, GetBot().GetTargetAndMeBodySizeRange(pLeader) + 14.0):
                bRun = False
            #NTL_PRINT(PRINT_APP, "%u %f\n", GetBot()->GetID(), NtlGetDistance(m_vDestLoc, GetBot()->GetCurLoc()));
            pNavMove = CBotAiAction_NavMove(GetBot(), m_vDestLoc, bRun, False, CNtlVector.INVALID_XZ, CNtlVector.ZERO, INVALID_FLOAT)
            if not AddSubControlQueue(pNavMove, True):
                m_status = FAILED

    return m_status
