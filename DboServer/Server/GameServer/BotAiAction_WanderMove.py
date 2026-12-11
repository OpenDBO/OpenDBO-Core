# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_WanderMove.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_WanderMove.cpp` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_WanderMove import *  # noqa: F403 (it is fine)
from BotPathFinder import *  # noqa: F403 (it is fine)
from BotAiAction_DestMove import *  # noqa: F403 (it is fine)

def __init__(self, pBot, actionPatternIndex, rDestLoc, rDestDir):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_WANDERMOVE, "BOTCONTROL_ACTION_WANDERMOVE")
    m_actionPatternIndex = actionPatternIndex
    m_vDestLoc.operator=(rDestLoc)
    m_vDestDir.operator=(rDestDir)
    m_bWanderFailed = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def OnEnter(self) -> None:
    #	printf("CBotAiAction_WanderMove::OnEnter() \n");
    RemoveAllSubControl()

    pBot = GetBot()

    if pBot.GetPathFinder():
        pBot.GetPathFinder().SetDestLoc(m_vDestLoc)

        pathfindres = pBot.GetPathFinder().WanderPathFind()
        if pathfindres != CBotPathFinder.PATH_FINDING_RESULT_FAILED and pathfindres != CBotPathFinder.PATH_FINDING_RESULT_SRC_FAILED:
            destLoc = [None] * DBO_MAX_NEXT_DEST_LOC_COUNT  # was sVECTOR3[DBO_MAX_NEXT_DEST_LOC_COUNT]
            byDestLocCount = pBot.GetPathFinder().GetAllNextNavLoc(destLoc)

            destmove = CBotAiAction_DestMove(pBot, m_actionPatternIndex, byDestLocCount, destLoc, False, False, CNtlVector.ZERO)

            AddSubControlQueue(destmove, True)
        else:
            ERR_LOG(LOG_BOTAI, "WanderPathFind() failed. Result %u", pathfindres)
            m_bWanderFailed = True
    else:
        ERR_LOG(LOG_BOTAI, "fail : CBotPathFinder object couldn't be found.(NULL == GetBot()->GetPathFinder())")

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    #printf("CBotAiAction_WanderMove::OnUpdate() \n");
    if m_bWanderFailed:
        return m_status

    if UpdateSubControlQueue(dwTickDiff, fMultiple) == COMPLETED:
        if not m_vDestDir.IsZero() and not m_vDestDir.IsInvalid(False):
            GetBot().SetCurDir(m_vDestDir)
        m_status = COMPLETED

    return m_status
