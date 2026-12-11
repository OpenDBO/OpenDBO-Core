# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_NavMove.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_NavMove.cpp` (156 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_NavMove import *  # noqa: F403 (it is fine)
from SPSNodeAction_PointMove import *  # noqa: F403 (it is fine)
from SvrScrVariableMap import *  # noqa: F403 (it is fine)
from BotAiAction_DestMove import *  # noqa: F403 (it is fine)
from BotPathFinder import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from GameMain import *  # noqa: F403 (it is fine)



def __init__(self, pBot, rDestLoc, bRunMode, bHaveSecondDestLoc, rSecondDestLoc, rDestDir, fMoveSpeed):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_NAVMOVE, "BOTCONTROL_ACTION_NAVMOVE")
    m_vDestLoc.operator=(rDestLoc)
    m_vSecondDestLoc.operator=(rSecondDestLoc)
    m_vDestDir.operator=(rDestDir)
    m_bRunMode = bRunMode
    m_bHaveSecondDestLoc = bHaveSecondDestLoc
    m_fMoveSpeed = fMoveSpeed

def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_NAVMOVE, "BOTCONTROL_ACTION_NAVMOVE")
    m_bRunMode = False
    m_bHaveSecondDestLoc = False
    m_fMoveSpeed = INVALID_FLOAT

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pPointMove = CSPSNodeAction_PointMove(pControlScriptNode)
    if pPointMove:
        m_vDestLoc = pPointMove.m_vDestLoc
        m_vDestDir = pPointMove.m_vDestDir
        m_bRunMode = pPointMove.m_bRunMode
        m_fMoveSpeed = pPointMove.m_fMoveSpeed

        # If no height (y) is defined, try to get it.
        if m_vDestLoc.y == 0.0:
            if GetBot().GetCurWorld():
                app = g_pApp
                m_vDestLoc.y = app.GetGameMain().GetWorldManager().GetAdjustedHeight(GetBot().GetCurWorld().GetID(), m_vDestLoc.x, m_vDestLoc.y, m_vDestLoc.z, PATH_VERT_RANGE)

                return True
            else:
                ERR_LOG(LOG_SCRIPT, "The OBJ %u doesn't belong to any world. GetBot()->GetID() = %u, GetBot()->GetTblidx() = %u", GetBot().GetObjType(), GetBot().GetID(), GetBot().GetTblidx())
    else:
        ERR_LOG(LOG_BOTAI, "fail : Cant dynamic_cast from CControlScriptNode[%X] to CSPSNodeAction_PointMove", pControlScriptNode)

    return False

def OnEnter(self) -> None:
    DoNavMove()

def OnContinue(self) -> None:
    RemoveAllSubControl()
    DoNavMove()

def OnPause(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this
    #	printf("CBotAiAction_NavMove::OnExit() \n");

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    #printf("CBotAiAction_NavMove::OnUpdate() \n");
    if UpdateSubControlQueue(dwTickDiff, fMultiple) == COMPLETED:
        if not m_vDestDir.IsZero() and not m_vDestDir.IsInvalid(False):
            #here send change heading packet
            GetBot().SetCurDir(m_vDestDir)
        m_status = COMPLETED

    return m_status


def DoNavMove(self) -> None:
    #printf("CBotAiAction_NavMove::DoNavMove() \n");
    if GetBot().HasFunction(NPC_FUNC_FLAG_BUS):
        pavLoc: "sVECTOR3" = None
        m_vDestLoc.CopyTo(pavLoc)
        pDestMove = CBotAiAction_DestMove(GetBot(), BOTAP_MOVE, 1, pavLoc, m_bRunMode, m_bHaveSecondDestLoc, m_vSecondDestLoc)
        AddSubControlQueue(pDestMove, True)
    else:
        pBot = GetBot()
        if pBot.GetPathFinder():
            pBot.GetPathFinder().SetDestLoc(m_vDestLoc)

            if m_fMoveSpeed != INVALID_FLOAT:
                #printf("update move speed \n");
                # CBot::SetWalkingSpeed((CBot *)&v19->vfptr, v68->m_fMoveSpeed);
                # CBot::SetRunningSpeed((CBot *)&v20->vfptr, v68->m_fMoveSpeed);
                if m_bRunMode:
                    if pBot.GetRunSpeed() != m_fMoveSpeed:
                        pBot.UpdateMoveSpeed(pBot.GetWalkingSpeed(), m_fMoveSpeed)
                else:
                    if pBot.GetWalkingSpeed() != m_fMoveSpeed:
                        pBot.UpdateMoveSpeed(m_fMoveSpeed, pBot.GetRunSpeed())

            if pBot.GetPathFinder().PathFind():
                destLoc = [None] * DBO_MAX_NEXT_DEST_LOC_COUNT  # was sVECTOR3[DBO_MAX_NEXT_DEST_LOC_COUNT]
                byDestLocCount = pBot.GetPathFinder().GetAllNextNavLoc(destLoc)

                destmove = CBotAiAction_DestMove(pBot, BOTAP_MOVE, byDestLocCount, destLoc, m_bRunMode, m_bHaveSecondDestLoc, m_vSecondDestLoc)
                AddSubControlQueue(destmove, True)
        else:
            ERR_LOG(LOG_BOTAI, "fail : CBotPathFinder object couldn't be found.(NULL == GetBot()->GetPathFinder())")
