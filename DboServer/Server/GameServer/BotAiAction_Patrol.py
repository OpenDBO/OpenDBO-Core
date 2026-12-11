# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_Patrol.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_Patrol.cpp` (163 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_Patrol import *  # noqa: F403 (it is fine)
from SPSNodeAction_PathMove import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)
from BotAiAction_NavMove import *  # noqa: F403 (it is fine)
from BotAiCondition_Facing import *  # noqa: F403 (it is fine)
from BotAiAction_DestMove import *  # noqa: F403 (it is fine)


def __init__(self, pBot, pathTblidx, bRunMode, fPointRadius):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_PATROL, "BOTCONTROL_ACTION_PATROL")
    m_pathTblidx = pathTblidx
    m_bRunMode = bRunMode
    m_fPointRadius = fPointRadius
    m_bIsScript = False

def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_PATROL, "BOTCONTROL_ACTION_PATROL")
    m_pathTblidx = INVALID_TBLIDX
    m_bRunMode = False
    m_fPointRadius = 0.0
    m_bIsScript = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CSPSNodeAction_PathMove(pControlScriptNode)
    if pAction:
        m_pathTblidx = pAction.m_pathTblidx
        m_bRunMode = pAction.m_bRunMode
        m_fPointRadius = pAction.m_fPointRadius
        m_bIsScript = True

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CSPSNodeAction_PathMove", pControlScriptNode)
    return False

def OnEnter(self) -> None:
    if GetBot().GetCurWorld() == None:
        m_status = FAILED
        return

    pBot = GetBot()

    if m_wayPointList.IsEmpty():
        if m_wayPointList.Create(pBot.GetWorldTblidx(), m_pathTblidx) == False or m_wayPointList.GetMaxStep() == 0:
            #ERR_LOG(LOG_BOTAI, "Failed to create waypoint list");
            m_status = SYSTEMERROR
            return


    RemoveAllSubControl()

    rLoc: "CNtlVector" = None
    if m_wayPointList.GetCurWayPoint(rLoc):
        if m_fPointRadius == 0.0:
            m_fPointRadius = m_wayPointList.GetWayPointRadius()

        if m_fPointRadius != 0.0:
            rLoc.x += RandomRangeF(-0.0 - m_fPointRadius, m_fPointRadius)
            rLoc.z += RandomRangeF(-0.0 - m_fPointRadius, m_fPointRadius)

        rSecondDestLoc: "CNtlVector" = None
        bHaveSecondDestLoc = m_wayPointList.GetSecondNextWayPoint(rSecondDestLoc)

        pNavMove = CBotAiAction_NavMove(pBot, rLoc, m_bRunMode, bHaveSecondDestLoc, rSecondDestLoc, CNtlVector.ZERO, INVALID_FLOAT)
        if AddSubControlQueue(pNavMove, True):
            if GetBot().HasFunction(NPC_FUNC_FLAG_FACING):
                if AddSubControlList(CBotAiCondition_Facing(pBot), False):
                    pBot.SetActionStatusFlag(BOT_ACTIONSTATUS_PATROL, True)
                else:
                    m_status = FAILED
        else:
            m_status = FAILED
    else:
        print("m_wayPointList.GetCurWayPoint(rLoc) = fail \n")
        m_status = FAILED

def OnExit(self) -> None:
    GetBot().SetActionStatusFlag(BOT_ACTIONSTATUS_PATROL, False)

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if UpdateSubControlList(dwTickDiff, fMultiple) == CHANGED:
        m_status = INACTIVATED
        return m_status

    if UpdateSubControlQueue(dwTickDiff, fMultiple) != COMPLETED:
        return m_status


    pBot = GetBot()

    CNtlVector vCurWayPoint(pBot.GetEnterLoc())

    if m_wayPointList.GetNextWayPoint(vCurWayPoint) == False:
        if pBot.GetMoveType() == SPAWN_MOVE_PATH_ONCE or m_bIsScript == True:
            m_status = COMPLETED
            return m_status

        m_wayPointList.InitStep()


    if m_fPointRadius != 0.0:
        vCurWayPoint.x += RandomRangeF(-0.0 - m_fPointRadius, m_fPointRadius)
        vCurWayPoint.z += RandomRangeF(-0.0 - m_fPointRadius, m_fPointRadius)

    rSecondDestLoc: "CNtlVector" = None
    bHaveSecondDestLoc = m_wayPointList.GetSecondNextWayPoint(rSecondDestLoc)

    pNavMove = CBotAiAction_NavMove(pBot, vCurWayPoint, m_bRunMode, bHaveSecondDestLoc, rSecondDestLoc, CNtlVector.ZERO, INVALID_FLOAT)
    if not AddSubControlQueue(pNavMove, True):
        m_status = FAILED
        return m_status

    return m_status
