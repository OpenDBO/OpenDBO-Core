# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeAction_AddNpc.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeAction_AddNpc.cpp` (126 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TQSNodeAction_AddNpc import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(TQS_NODE_ACTION_ADD_NPC, lpszName)
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetParameterMap(self) -> "CTQSNodeAction_AddNpc.sPARAMETER_INFO":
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
        m_vDir.x = (pNode.GetValue())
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

    print("CTQSNodeAction_AddNpc: [%s] not exist \n", name)
    return False

def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "respawn") == 0:
        if _stricmp(pNode.GetValue(), "true") == 0:
            BIT_FLAG_SET(m_bySpawnFuncFlag, SPAWN_FUNC_FLAG_RESPAWN)

        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "no spawn wait") == 0:
        if _stricmp(pNode.GetValue(), "true") == 0:
            BIT_FLAG_SET(m_bySpawnFuncFlag, SPAWN_FUNC_FLAG_NO_SPAWN_WAIT)

        return CControlScriptNode.AddParam(pNode)
    if _stricmp(name, "char condition") == 0:
        if _stricmp(pNode.GetValue(), "click disable") == 0:
            BIT_FLAG_SET(m_qwCharConditionFlag, MAKE_BIT_FLAG64(CHARCOND_CLICK_DISABLE))
        elif _stricmp(pNode.GetValue(), "direct play") == 0:
            BIT_FLAG_SET(m_qwCharConditionFlag, MAKE_BIT_FLAG64(CHARCOND_DIRECT_PLAY))
        elif _stricmp(pNode.GetValue(), "invincible") == 0:
            BIT_FLAG_SET(m_qwCharConditionFlag, MAKE_BIT_FLAG64(CHARCOND_INVINCIBLE))
        else:
            print("CTQSNodeAction_AddNpc: invalid char condition [%s] \n", pNode.GetValue())

        return CControlScriptNode.AddParam(pNode)

    print("CTQSNodeAction_AddNpc: [%s] not exist \n", name)
    return False

def Init(self) -> None:
    m_npcTblidx = INVALID_TBLIDX
    m_vLoc.Reset()
    m_vDir.Reset()
    m_bySpawnFuncFlag = 0
    m_dwPlayScriptNumber = INVALID_DWORD
    m_dwPlayScriptScene = INVALID_DWORD
    m_qwCharConditionFlag = 0
