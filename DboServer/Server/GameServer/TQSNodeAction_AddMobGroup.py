# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeAction_AddMobGroup.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeAction_AddMobGroup.cpp` (123 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TQSNodeAction_AddMobGroup import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)
from NtlObject import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(TQS_NODE_ACTION_ADD_MOB_GROUP, lpszName)
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetParameterMap(self) -> "CTQSNodeAction_AddMobGroup.sPARAMETER_INFO":
    return None


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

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

    print("CTQSNodeAction_AddMobGroup: [%s] not exist \n", name)
    return False

def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()
    value = pNode.GetValue()

    if _stricmp(name, "no spawn wait") == 0:
        if _stricmp(value, "true") == 0:
            BIT_FLAG_SET(m_bySpawnFuncFlag, SPAWN_FUNC_FLAG_NO_SPAWN_WAIT)
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "respawn") == 0:
        if _stricmp(value, "true") == 0:
            m_bRespawn = True
            BIT_FLAG_SET(m_bySpawnFuncFlag, SPAWN_FUNC_FLAG_RESPAWN)
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "immortal") == 0:
        if _stricmp(value, "normal") == 0:
            m_byImmortalMode = eIMMORTAL_MODE_NORMAL
        return CControlScriptNode.AddParam(pNode)

    print("CTQSNodeAction_AddMobGroup: [%s] not exist \n", name)
    return False

def Init(self) -> None:
    m_spawnGroupId = INVALID_GROUPID
    m_vLoc.Reset()
    m_vDir.Reset()
    m_bRespawn = False
    m_dwPlayScriptNumber = INVALID_DWORD
    m_dwPlayScriptScene = INVALID_DWORD
    m_bySpawnFuncFlag = 0
    m_byImmortalMode = eIMMORTAL_MODE_OFF
