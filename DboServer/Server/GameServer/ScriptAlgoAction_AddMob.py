# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_AddMob.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_AddMob.cpp` (160 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_AddMob import *  # noqa: F403 (it is fine)
from WPSNodeAction_AddMob import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from Monster import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CScriptAlgoAction(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CWPSNodeAction_AddMob(pControlScriptNode)
    if pAction:
        m_spawnGroupId = pAction.m_spawnGroupId
        m_mobTblidx = pAction.m_mobTblidx
        m_bySpawnCount = pAction.m_bySpawnCount
        m_wSpawnTime = pAction.m_wSpawnTime
        m_bySpawn_Loc_Range = pAction.m_bySpawn_Loc_Range
        m_vLoc = pAction.m_vLoc
        m_vDir = pAction.m_vDir

        m_bUseLocVar = pAction.m_bUseLocVar
        m_strLocVar = pAction.m_strLocVar
        m_strDirVar = pAction.m_strDirVar

        m_dwPlayScriptNumber = pAction.m_dwPlayScriptNumber
        m_dwPlayScriptScene = pAction.m_dwPlayScriptScene
        m_battleScriptNumber = pAction.m_battleScriptNumber
        m_dwBattleScriptScene = pAction.m_dwBattleScriptScene
        m_dwAIScriptNumber = pAction.m_dwAIScriptNumber
        m_dwAIScriptScene = pAction.m_dwAIScriptScene
        m_qwCharConditionFlag = pAction.m_qwCharConditionFlag
        m_bySpawnFuncFlag = pAction.m_bySpawnFuncFlag
        m_partyId = pAction.m_partyId
        m_bPartyLeader = pAction.m_bPartyLeader
        m_dropItem_ProbabilityTblidx = pAction.m_dropItem_ProbabilityTblidx
        m_bExecuterTargetFix = pAction.m_bExecuterTargetFix
        m_byImmortalMode = pAction.m_byImmortalMode
        m_eNestType = pAction.m_eNestType
        m_byNestRange = pAction.m_byNestRange

        m_faintBuffIndex = pAction.m_faintBuffIndex
        m_byFaintBuffApplyType = pAction.m_byFaintBuffApplyType
        m_fFaintBuffRange = pAction.m_fFaintBuffRange

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CWPSNodeAction_AddMob", pControlScriptNode)
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    data: "sMOB_DATA" = None
    InitMobData(data)

    data.spawnGroupId = m_spawnGroupId

    if GetOwner().GetWorld():
        data.worldID = GetOwner().GetWorld().GetID()
        data.worldtblidx = GetOwner().GetWorld().GetIdx()
    else:
        data.worldID = 1
        data.worldtblidx = 1

    data.tblidx = m_mobTblidx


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

    m_vLoc.CopyTo(data.vCurLoc)
    m_vLoc.CopyTo(data.vSpawnLoc)
    m_vDir.CopyTo(data.vCurDir)
    m_vDir.CopyTo(data.vSpawnDir)
    data.wSpawnTime = m_wSpawnTime
    data.bySpawnRange = m_bySpawn_Loc_Range
    data.bySpawnFuncFlag = m_bySpawnFuncFlag
    data.sScriptData.playScript = m_dwPlayScriptNumber
    data.sScriptData.playScriptScene = m_dwPlayScriptScene
    data.sScriptData.tblidxBattleScript = m_battleScriptNumber
    data.sScriptData.dwBattleScriptScene = m_dwBattleScriptScene
    data.sScriptData.tblidxAiScript = m_dwAIScriptNumber
    data.sScriptData.tblidxAiScriptScene = m_dwAIScriptScene
    data.qwCharConditionFlag = m_qwCharConditionFlag
    data.partyID = m_partyId
    data.bPartyLeader = m_bPartyLeader
    data.byImmortalMode = m_byImmortalMode
    data.actionpatternTblIdx = 1
    data.hTargetFixedExecuter = m_bExecuterTargetFix
    data.sBotSubData.byNestType = m_eNestType
    data.sBotSubData.byNestRange = m_byNestRange
    data.byMoveType = SPAWN_MOVE_WANDER

    for i in range(0, m_bySpawnCount):
        pTbldat = g_pTableContainer.GetMobTable().FindData(m_mobTblidx)
        if pTbldat:
            pMob = g_pObjectManager.CreateCharacter(OBJTYPE_MOB)
            if pMob:
                if pMob.CreateDataAndSpawn(data, pTbldat):
                    pMob.SetFaintBuff(m_faintBuffIndex, m_byFaintBuffApplyType, m_fFaintBuffRange)
                    pMob.SetDropItemProbabilityTblidx(m_dropItem_ProbabilityTblidx)
                    pMob.AddScript(GetOwner())  #add script
                    pMob.SetStandAlone(False)
                    GetOwner().AddSpawnGroupMob(m_spawnGroupId, pMob.GetID())
                    m_status = COMPLETED
                else:
                    m_status = FAILED
            else:
                m_status = FAILED
        else:
            ERR_LOG(LOG_SCRIPT, "Could not find MOB-TBLDAT. Tblidx %u", m_mobTblidx)
            m_status = FAILED

    return m_status
