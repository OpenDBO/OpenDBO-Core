# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_AddMobGroup.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_AddMobGroup.cpp` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TqsAlgoAction_AddMobGroup import *  # noqa: F403 (it is fine)
from TQSNodeAction_AddMobGroup import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from Monster import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CTqsAlgoAction_Base(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CTQSNodeAction_AddMobGroup(pControlScriptNode)
    if pAction:
        m_spawnGroupId = pAction.m_spawnGroupId
        m_vLoc = pAction.m_vLoc
        m_vDir = pAction.m_vDir
        m_bRespawn = pAction.m_bRespawn
        m_dwPlayScriptNumber = pAction.m_dwPlayScriptNumber
        m_dwPlayScriptScene = pAction.m_dwPlayScriptScene
        m_bySpawnFuncFlag = pAction.m_bySpawnFuncFlag
        m_byImmortalMode = pAction.m_byImmortalMode

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CWPSNodeAction_Calculate", pControlScriptNode)
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    spawnCount = g_pTableContainer.GetMobSpawnTable(GetOwner().GetWorld().GetIdx()).GetSpawnGroupCount(m_spawnGroupId)

    spawnTbldat = g_pTableContainer.GetMobSpawnTable(GetOwner().GetWorld().GetIdx()).GetSpawnGroupFirst(m_spawnGroupId)

    for i in range(0, spawnCount):
        if spawnTbldat:
            for ii in range(0, spawnTbldat.bySpawn_Quantity):
                data: "sMOB_DATA" = None
                InitMobData(data)

                data.spawnGroupId = m_spawnGroupId
                data.worldID = GetOwner().GetWorld().GetID()
                data.worldtblidx = GetOwner().GetWorld().GetIdx()
                data.tblidx = spawnTbldat.mob_Tblidx
                spawnTbldat.vSpawn_Loc.CopyTo(data.vCurLoc)
                spawnTbldat.vSpawn_Loc.CopyTo(data.vSpawnLoc)
                spawnTbldat.vSpawn_Dir.CopyTo(data.vCurDir)
                spawnTbldat.vSpawn_Dir.CopyTo(data.vSpawnDir)
                data.bySpawnFuncFlag = m_bySpawnFuncFlag
                data.sScriptData.playScript = m_dwPlayScriptNumber
                data.sScriptData.playScriptScene = m_dwPlayScriptScene
                data.actionpatternTblIdx = spawnTbldat.actionPatternTblidx
                data.bySpawnRange = spawnTbldat.bySpawn_Loc_Range
                data.wSpawnTime = spawnTbldat.wSpawn_Cool_Time
                data.byMoveType = spawnTbldat.bySpawn_Move_Type
                data.byWanderRange = spawnTbldat.byWander_Range
                data.byMoveRange = spawnTbldat.byMove_Range
                data.pathTblidx = spawnTbldat.path_Table_Index
                data.byImmortalMode = m_byImmortalMode

                pTbldat = g_pTableContainer.GetMobTable().FindData(data.tblidx)
                if pTbldat:
                    pMob = g_pObjectManager.CreateCharacter(OBJTYPE_MOB)
                    if pMob:
                        if pMob.CreateDataAndSpawn(data, pTbldat):
                            pMob.AddScript(GetOwner())  #add script
                            pMob.SetStandAlone(False)
                            GetOwner().AddSpawnGroupMob(m_spawnGroupId, pMob.GetID())
                            m_status = COMPLETED
                        else:
                            m_status = FAILED
                            break
                    else:
                        m_status = FAILED
                        break
                else:
                    ERR_LOG(LOG_SCRIPT, "Could not find MOB-TBLDAT. Tblidx %u Grouptblidx %u", data.tblidx, m_spawnGroupId)

        spawnTbldat = g_pTableContainer.GetMobSpawnTable(GetOwner().GetWorld().GetIdx()).GetSpawnGroupNext(m_spawnGroupId)

    return m_status
