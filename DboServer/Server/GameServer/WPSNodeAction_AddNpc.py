# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_AddNpc.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_AddNpc.cpp` (214 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeAction_AddNpc import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)
from NtlBattle import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(WPS_NODE_ACTION_ADD_NPC, lpszName)
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetParameterMap(self) -> "CWPSNodeAction_AddNpc.sPARAMETER_INFO":
    return None


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "index") == 0:
        m_npcTblidx = pNode.GetValue()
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

    print("CWPSNodeAction_AddNpc(number): [%s] not exist \n", name)

    return False

def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "use loc var") == 0:
        if _stricmp(pNode.GetValue(), "true") == 0:
            m_bUseLocVar = True

        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "loc var") == 0:
        m_strLocVar = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "dir var") == 0:
        m_strDirVar = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "respawn") == 0:
        if _stricmp(pNode.GetValue(), "true") == 0:
            BIT_FLAG_SET(m_bySpawnFuncFlag, SPAWN_FUNC_FLAG_RESPAWN)

        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "no spawn wait") == 0:
        if _stricmp(pNode.GetValue(), "true") == 0:
            BIT_FLAG_SET(m_bySpawnFuncFlag, SPAWN_FUNC_FLAG_NO_SPAWN_WAIT)

        return CControlScriptNode.AddParam(pNode)


    if _stricmp(name, "stand alone") == 0:
        if _stricmp(pNode.GetValue(), "true") == 0:
            m_bStandAlone = True

        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "char condition") == 0:
        if _stricmp(pNode.GetValue(), "click disable") == 0:
            BIT_FLAG_SET(m_qwCharConditionFlag, MAKE_BIT_FLAG(CHARCOND_CLICK_DISABLE))
        else:
            print("CWPSNodeAction_AddNpc: invalid char condition [%s] \n", pNode.GetValue())

        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "party leader") == 0:
        if _stricmp(pNode.GetValue(), "true") == 0:
            m_bPartyLeader = True

        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "immortal") == 0:
        if _stricmp(pNode.GetValue(), "true") == 0:
            m_byImmortalMode = eIMMORTAL_MODE_NORMAL

        return CControlScriptNode.AddParam(pNode)


    print("CWPSNodeAction_AddNpc(string): [%s] not exist \n", name)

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
    m_npcTblidx = INVALID_TBLIDX

    m_bUseLocVar = False

    m_bySpawnFuncFlag = 0

    m_dwPlayScriptNumber = INVALID_DWORD
    m_dwPlayScriptScene = INVALID_DWORD

    m_dwAISNumber = INVALID_DWORD
    m_dwAISScene = INVALID_DWORD

    m_qwCharConditionFlag = 0

    m_bStandAlone = False

    m_partyId = INVALID_PARTYID
    m_bPartyLeader = False

    m_byImmortalMode = eIMMORTAL_MODE_OFF
