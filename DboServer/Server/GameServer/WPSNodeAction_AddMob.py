# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_AddMob.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_AddMob.cpp` (249 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeAction_AddMob import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)
from NtlBattle import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(WPS_NODE_ACTION_ADD_MOB, lpszName)
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetParameterMap(self) -> "CWPSNodeAction_AddMob.sPARAMETER_INFO":
    return None


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "index") == 0:
        m_mobTblidx = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "group") == 0:
        m_spawnGroupId = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "loc x") == 0:
        m_vLoc.x = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "loc y") == 0:
        m_vLoc.y = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "loc z") == 0:
        m_vLoc.z = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "dir x") == 0:
        m_vDir.x = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "dir y") == 0:
        m_vDir.y = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "dir z") == 0:
        m_vDir.z = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "play script") == 0:
        m_dwPlayScriptNumber = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "play scene") == 0:
        m_dwPlayScriptScene = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "party id") == 0:
        m_partyId = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "spawn time") == 0:
        m_wSpawnTime = pNode.GetValue() * 1000
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "spawn loc range") == 0:
        m_bySpawn_Loc_Range = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "spawn count") == 0:
        m_bySpawnCount = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "nest range") == 0:
        m_byNestRange = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "ais script") == 0:
        m_dwAIScriptNumber = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "ais scene") == 0:
        m_dwAIScriptScene = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "faint buff index") == 0:
        m_faintBuffIndex = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "faint buff range") == 0:
        m_fFaintBuffRange = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    print("CWPSNodeAction_AddMob: [%s] not exist \n", name)
    return False

def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()
    value = pNode.GetValue()

    if _stricmp(name, "no spawn wait") == 0:
        if _stricmp(value, "true") == 0:
            BIT_FLAG_SET(m_bySpawnFuncFlag, SPAWN_FUNC_FLAG_NO_SPAWN_WAIT)
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "party leader") == 0:
        if _stricmp(value, "true") == 0:
            m_bPartyLeader = True
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "immortal") == 0:
        if _stricmp(value, "true") == 0:
            m_byImmortalMode = eIMMORTAL_MODE_NORMAL
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "respawn") == 0:
        if _stricmp(value, "true") == 0:
            BIT_FLAG_SET(m_bySpawnFuncFlag, SPAWN_FUNC_FLAG_RESPAWN)
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "use loc var") == 0:
        if _stricmp(value, "true") == 0:
            m_bUseLocVar = True
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "loc var") == 0:
        m_strLocVar = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "dir var") == 0:
        m_strDirVar = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "nest type") == 0:
        if _stricmp(value, "fix") == 0:
            m_eNestType = NPC_NEST_TYPE_FIX
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "faint buff apply type") == 0:
        if _stricmp(value, "party") == 0:
            m_byFaintBuffApplyType = eMOB_FAINT_BUFF_PARTY
        return CControlScriptNode.AddParam(pNode)

    print("CWPSNodeAction_AddMob: [%s] not exist \n", name)
    return False


def CheckParameter(self) -> "bool":
    if m_bUseLocVar:
        pLocVar = GetVariable(m_strLocVar)
        if not pLocVar:
            ERR_LOG(LOG_SCRIPT, "Could not find m_strLocVar %s \n", m_strLocVar.c_str())
            return False
        pDirVar = GetVariable(m_strDirVar)
        if not pDirVar:
            ERR_LOG(LOG_SCRIPT, "Could not find m_strDirVar %s \n", m_strDirVar.c_str())
            return False

        m_vLoc = pLocVar.sVector
        m_vDir = pDirVar.sVector

    return True


def Init(self) -> None:
    m_spawnGroupId = INVALID_SPAWNGROUPID
    m_mobTblidx = INVALID_TBLIDX
    m_bySpawnCount = 1
    m_wSpawnTime = 0
    m_bySpawn_Loc_Range = 0
    m_bUseLocVar = False
    m_dwPlayScriptNumber = INVALID_DWORD
    m_dwPlayScriptScene = INVALID_DWORD
    m_battleScriptNumber = -1
    m_dwBattleScriptScene = INVALID_DWORD
    m_dwAIScriptNumber = INVALID_DWORD
    m_dwAIScriptScene = INVALID_DWORD
    m_qwCharConditionFlag = 0
    m_bySpawnFuncFlag = 0
    m_partyId = INVALID_PARTYID
    m_bPartyLeader = False
    m_dropItem_ProbabilityTblidx = INVALID_TBLIDX
    m_bExecuterTargetFix = False
    m_byImmortalMode = eIMMORTAL_MODE_OFF
    m_byNestRange = 80
    m_eNestType = NPC_NEST_TYPE_DEFAULT
    m_faintBuffIndex = INVALID_TBLIDX
    m_byFaintBuffApplyType = eMOB_FAINT_BUFF_SLAYER
    m_fFaintBuffRange = 0.0
