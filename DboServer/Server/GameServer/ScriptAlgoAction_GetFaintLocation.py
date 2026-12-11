# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_GetFaintLocation.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_GetFaintLocation.cpp` (90 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_GetFaintLocation import *  # noqa: F403 (it is fine)
from WPSNodeAction_GetFaintLocation import *  # noqa: F403 (it is fine)
from Monster import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CScriptAlgoAction(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CWPSNodeAction_GetFaintLocation(pControlScriptNode)
    if pAction:
        m_eTargetType = pAction.m_eTargetType
        m_dwTargetIndex = pAction.m_dwTargetIndex

        m_strLoc = pAction.m_strLoc
        m_strDir = pAction.m_strDir

        m_cDefaultLoc = pAction.m_cDefaultLoc
        m_cDefaultDir = pAction.m_cDefaultDir

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CWPSNodeAction_GetFaintLocation", pControlScriptNode)
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    pVarLoc = GetVariable(m_strLoc)
    pVarDir = GetVariable(m_strDir)

    pVarLoc.operator=(m_cDefaultLoc)
    pVarDir.operator=(m_cDefaultDir)

    if m_eTargetType == OBJTYPE_NPC:
        pNpc = GetOwner().FindNpc(m_dwTargetIndex)

        if pNpc == None and GetOwner().GetWorld():
            pNpc = GetOwner().GetWorld().FindNpc(m_dwTargetIndex)

        if pNpc == None or not pNpc.IsInitialized():  #did we already remove the npc?
            m_status = COMPLETED
            return m_status

        pVarLoc.operator=(pNpc.GetCurLoc())
        pVarDir.operator=(pNpc.GetCurDir())
    else:
        dwCount = GetOwner().GetSpawnGroupCount(m_dwTargetIndex)
        hMonster = GetOwner().GetSpawnGroupFirst(m_dwTargetIndex)

        for i in range(0, dwCount):
            pMob = g_pObjectManager.GetMob(hMonster)
            if pMob and pMob.IsInitialized():
                pVarLoc.operator=(pMob.GetCurLoc())
                pVarDir.operator=(pMob.GetCurDir())

                break

            hMonster = GetOwner().GetSpawnGroupNext(m_dwTargetIndex)

    #printf("GetFaintLocation: %f %f %f \n", pVarLoc->sVector.x, pVarLoc->sVector.y, pVarLoc->sVector.z);

    m_status = COMPLETED
    return m_status
