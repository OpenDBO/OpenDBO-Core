# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_AddNpc.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_AddNpc.cpp` (102 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TqsAlgoAction_AddNpc import *  # noqa: F403 (it is fine)
from TQSNodeAction_AddNpc import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from Npc import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CTqsAlgoAction_Base(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CTQSNodeAction_AddNpc(pControlScriptNode)
    if pAction:
        m_npcTblidx = pAction.m_npcTblidx
        m_vLoc = pAction.m_vLoc
        m_vDir = pAction.m_vDir

        m_bySpawnFuncFlag = pAction.m_bySpawnFuncFlag
        m_dwPlayScriptNumber = pAction.m_dwPlayScriptNumber
        m_dwPlayScriptScene = pAction.m_dwPlayScriptScene

        m_qwCharConditionFlag = pAction.m_qwCharConditionFlag

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CWPSNodeAction_AddNpc", pControlScriptNode)
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    npcData: "sNPC_DATA" = None
    InitNpcData(npcData)


    if GetOwner().GetWorld():
        npcData.worldID = GetOwner().GetWorld().GetID()
        npcData.worldtblidx = GetOwner().GetWorld().GetIdx()
    else:
        ERR_LOG(LOG_SCRIPT, "fail : CTqsAlgoAction_AddMob does not have WORLD! ")
        return SYSTEMERROR


    npcData.tblidx = m_npcTblidx
    m_vLoc.CopyTo(npcData.vCurLoc)
    m_vLoc.CopyTo(npcData.vSpawnLoc)
    m_vDir.CopyTo(npcData.vCurDir)
    m_vDir.CopyTo(npcData.vSpawnDir)
    npcData.bySpawnFuncFlag = m_bySpawnFuncFlag

    npcData.sScriptData.playScript = m_dwPlayScriptNumber
    npcData.sScriptData.playScriptScene = m_dwPlayScriptScene
    npcData.qwCharConditionFlag = m_qwCharConditionFlag
    npcData.actionpatternTblIdx = 1

    pTbldat = g_pTableContainer.GetNpcTable().FindData(m_npcTblidx)
    if pTbldat:
        pNpc = g_pObjectManager.CreateCharacter(OBJTYPE_NPC)
        if pNpc:
            if pNpc.CreateDataAndSpawn(npcData, pTbldat):
                pNpc.SetStandAlone(False)
                pNpc.SetPcRelation(RELATION_TYPE_ALLIENCE)
                pNpc.SetTMQ(GetOwner().GetTimeQuest())
                pNpc.AddScript(GetOwner())  #add script

                GetOwner().AddNpc(pNpc)

                m_status = COMPLETED
            else:
                m_status = FAILED
        else:
            m_status = FAILED
    else:
        ERR_LOG(LOG_SCRIPT, "Could not find NPC-TBLDAT. Tblidx %u", m_npcTblidx)
        m_status = FAILED

    return m_status
