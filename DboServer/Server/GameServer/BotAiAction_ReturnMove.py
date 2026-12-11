# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_ReturnMove.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_ReturnMove.cpp` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_ReturnMove import *  # noqa: F403 (it is fine)
from BotAiAction_DestMove import *  # noqa: F403 (it is fine)


def __init__(self, pBot, rDestLoc, rDestDir):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_RETURNMOVE, "BOTCONTROL_ACTION_RETURNMOVE")
    m_vDestLoc.operator=(rDestLoc)
    m_vDestDir.operator=(rDestDir)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def OnEnter(self) -> None:
    RemoveAllSubControl()

    if GetBot().GetPathFinder():
        GetBot().GetPathFinder().SetDestLoc(m_vDestLoc)

        byNextLocCount = 0

        eFindResult = GetBot().GetPathFinder().PathFind()

        avDestLoc = [None] * DBO_MAX_NEXT_DEST_LOC_COUNT  # was sVECTOR3[DBO_MAX_NEXT_DEST_LOC_COUNT]
        if eFindResult:
            byNextLocCount = GetBot().GetPathFinder().GetAllNextNavLoc(avDestLoc)
        else:
            #ERR_LOG(LOG_BOTAI, "ComeBackMove failed.tblidx[%u] objtype[%u] path idx[%u] worldid[%u] CurLoc[%f, %f, %f] DestLoc[%f, %f, %f]",
            #	GetBot()->GetTblidx(), GetBot()->GetObjType(), GetBot()->GetPathTblidx(), GetBot()->GetWorldID(), GetBot()->GetCurLoc().x, GetBot()->GetCurLoc().y, GetBot()->GetCurLoc().z, m_vDestLoc.x, m_vDestLoc.y, m_vDestLoc.z);

            byNextLocCount = 1
            m_vDestLoc.CopyTo(avDestLoc[0])

        pDestMove = CBotAiAction_DestMove(GetBot(), INVALID_BYTE, byNextLocCount, avDestLoc, True, False, CNtlVector.INVALID_XZ)
        AddSubControlQueue(pDestMove, True)
    else:
        ERR_LOG(LOG_BOTAI, "fail : CBotPathFinder object couldn't be found.(NULL == GetBot()->GetPathFinder())")

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if CComplexState.UpdateSubControlQueue(dwTickDiff, fMultiple) == COMPLETED:
        if not m_vDestDir.IsZero() and not m_vDestDir.IsInvalid(False):
            GetBot().SetCurDir(m_vDestDir)

        m_status = COMPLETED

    return m_status
