# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_ChangeTimidAttribute.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_ChangeTimidAttribute.cpp` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SPSNodeAction_ChangeTimidAttribute import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(SPS_NODE_ACTION_CHANGE_TIMID_ATTRIBUTE, lpszName)
    m_eTimidType = TIMID_NORMAL
    m_fRange = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "range") == 0:
        m_fRange = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    print("CSPSNodeAction_ChangeTimidAttribute: [%s] not exist \n", name)
    return False

def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "timid type") == 0:
        value = pNode.GetValue()

        if _stricmp(value, "normal") == 0:
            m_eTimidType = TIMID_NORMAL
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(value, "spawn area") == 0:
            m_eTimidType = TIMID_SPAWN_AREA
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(value, "fight area") == 0:
            m_eTimidType = TIMID_FIGHT_AREA
            return CControlScriptNode.AddParam(pNode)

    print("CSPSNodeAction_ChangeTimidAttribute: [%s] not exist \n", name)
    return False
