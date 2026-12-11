# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_AddMob.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_AddMob.cpp` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TqsAlgoAction_AddMob import *  # noqa: F403 (it is fine)
from TQSNodeAction_AddMob import *  # noqa: F403 (it is fine)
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
    pAction = CTQSNodeAction_AddMob(pControlScriptNode)
    if pAction:
        m_mobTblidx = pAction.m_mobTblidx
        m_vLoc = pAction.m_vLoc
        m_vDir = pAction.m_vDir

        m_bRespawn = pAction.m_bRespawn

        m_dwPlayScriptNumber = pAction.m_dwPlayScriptNumber
        m_dwPlayScriptScene = pAction.m_dwPlayScriptScene
        m_bySpawnFuncFlag = pAction.m_bySpawnFuncFlag
        m_partyId = pAction.m_partyId
        m_bPartyLeader = pAction.m_bPartyLeader

        return True

    ERR_LOG(LOG_SCRIPT, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CTQSNodeAction_AddMob", pControlScriptNode)
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    data: "sMOB_DATA" = None
    InitMobData(data)

    data.spawnGroupId = INVALID_SPAWNGROUPID

    if GetOwner().GetWorld():
        data.worldID = GetOwner().GetWorld().GetID()
        data.worldtblidx = GetOwner().GetWorld().GetIdx()
    else:
        ERR_LOG(LOG_SCRIPT, "fail : CTqsAlgoAction_AddMob does not have WORLD! ")
        return SYSTEMERROR

    data.tblidx = m_mobTblidx

    m_vLoc.CopyTo(data.vCurLoc)
    m_vLoc.CopyTo(data.vSpawnLoc)
    m_vDir.CopyTo(data.vCurDir)
    m_vDir.CopyTo(data.vSpawnDir)
    data.wSpawnTime = 1000
    data.bySpawnFuncFlag = m_bySpawnFuncFlag
    data.sScriptData.playScript = m_dwPlayScriptNumber
    data.sScriptData.playScriptScene = m_dwPlayScriptScene
    data.partyID = m_partyId
    data.bPartyLeader = m_bPartyLeader
    data.actionpatternTblIdx = 1
    data.byMoveType = SPAWN_MOVE_WANDER


    pTbldat = g_pTableContainer.GetMobTable().FindData(m_mobTblidx)
    if pTbldat:
        pMob = g_pObjectManager.CreateCharacter(OBJTYPE_MOB)
        if pMob:
            if pMob.CreateDataAndSpawn(data, pTbldat):
                pMob.AddScript(GetOwner())  #add script
                pMob.SetStandAlone(False)

                m_status = COMPLETED
            else:
                m_status = FAILED
        else:
            m_status = FAILED
    else:
        ERR_LOG(LOG_SCRIPT, "Could not find MOB-TBLDAT. Tblidx %u", m_mobTblidx)
        m_status = SYSTEMERROR

    return m_status
