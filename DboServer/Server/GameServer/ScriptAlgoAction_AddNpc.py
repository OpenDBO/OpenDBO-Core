# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_AddNpc.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_AddNpc.cpp` (138 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_AddNpc import *  # noqa: F403 (it is fine)
from WPSNodeAction_AddNpc import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from Npc import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CScriptAlgoAction(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this



def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CWPSNodeAction_AddNpc(pControlScriptNode)
    if pAction:
        m_npcTblidx = pAction.m_npcTblidx
        m_vLoc = pAction.m_vLoc
        m_vDir = pAction.m_vDir

        m_bUseLocVar = pAction.m_bUseLocVar
        m_strLocVar = pAction.m_strLocVar
        m_strDirVar = pAction.m_strDirVar

        m_bySpawnFuncFlag = pAction.m_bySpawnFuncFlag
        m_dwPlayScriptNumber = pAction.m_dwPlayScriptNumber
        m_dwPlayScriptScene = pAction.m_dwPlayScriptScene
        m_dwAISNumber = pAction.m_dwAISNumber
        m_dwAISScene = pAction.m_dwAISScene
        m_qwCharConditionFlag = pAction.m_qwCharConditionFlag
        m_bStandAlone = pAction.m_bStandAlone
        m_partyId = pAction.m_partyId
        m_bPartyLeader = pAction.m_bPartyLeader
        m_byImmortalMode = pAction.m_byImmortalMode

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
        npcData.worldID = 1
        npcData.worldtblidx = 1

    if m_bUseLocVar:
        pLocVar = GetVariable(m_strLocVar)
        if not pLocVar:
            ERR_LOG(LOG_SCRIPT, "Could not find m_strLocVar %s \n", m_strLocVar.c_str())
            m_status = FAILED
            return m_status
        pDirVar = GetVariable(m_strDirVar)
        if not pDirVar:
            ERR_LOG(LOG_SCRIPT, "Could not find m_strDirVar %s \n", m_strDirVar.c_str())
            m_status = FAILED
            return m_status

        m_vLoc = pLocVar.sVector
        m_vDir = pDirVar.sVector


    npcData.tblidx = m_npcTblidx
    m_vLoc.CopyTo(npcData.vCurLoc)
    m_vLoc.CopyTo(npcData.vSpawnLoc)
    m_vDir.CopyTo(npcData.vCurDir)
    m_vDir.CopyTo(npcData.vSpawnDir)
    npcData.bySpawnFuncFlag = m_bySpawnFuncFlag

    npcData.sScriptData.playScript = m_dwPlayScriptNumber
    npcData.sScriptData.playScriptScene = m_dwPlayScriptScene
    npcData.sScriptData.tblidxAiScript = m_dwAISNumber
    npcData.sScriptData.tblidxAiScriptScene = m_dwAISScene
    npcData.qwCharConditionFlag = m_qwCharConditionFlag
    npcData.partyID = m_partyId
    npcData.bPartyLeader = m_bPartyLeader
    npcData.byImmortalMode = m_byImmortalMode
    npcData.actionpatternTblIdx = 1

    pTbldat = g_pTableContainer.GetNpcTable().FindData(m_npcTblidx)
    if pTbldat:
        pNpc = g_pObjectManager.CreateCharacter(OBJTYPE_NPC)
        if pNpc:
            if pNpc.CreateDataAndSpawn(npcData, pTbldat):
                pNpc.SetStandAlone(m_bStandAlone)
                pNpc.SetPcRelation(RELATION_TYPE_ALLIENCE)

                pNpc.AddScript(GetOwner())  #add script

                GetOwner().AddNpc(pNpc)  #if we dont do this, then many crash when removing script from all npc

                m_status = COMPLETED
            else:
                m_status = FAILED
        else:
            m_status = FAILED
    else:
        ERR_LOG(LOG_SCRIPT, "Could not find NPC-TBLDAT. Tblidx %u", m_npcTblidx)
        m_status = FAILED

    return m_status
