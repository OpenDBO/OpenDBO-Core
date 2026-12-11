# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeCondition_CheckBattle.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeCondition_CheckBattle.cpp` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeCondition_CheckBattle import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)
from NtlObject import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeCondition(WPS_NODE_CONDITION_CHECK_BATTLE, lpszName)
    m_eObjType = INVALID_OBJTYPE
    m_index = INVALID_TBLIDX
    m_group = INVALID_SPAWNGROUPID
    m_bIsBattle = True

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "group") == 0:
        m_group = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    print("CWPSNodeCondition_CheckBattle: [%s] not exist \n", name)
    return False

def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "type") == 0:
        if _stricmp(pNode.GetValue(), "mob") == 0:
            m_eObjType = OBJTYPE_MOB
            return CControlScriptNode.AddParam(pNode)
        print("value '%s' dont exist \n", pNode.GetValue())

    if _stricmp(name, "is battle") == 0:
        if _stricmp(pNode.GetValue(), "true") == 0:
            m_bIsBattle = True
            return CControlScriptNode.AddParam(pNode)
        if _stricmp(pNode.GetValue(), "false") == 0:
            m_bIsBattle = False
            return CControlScriptNode.AddParam(pNode)
        print("value '%s' dont exist \n", pNode.GetValue())

    print("CWPSNodeCondition_CheckBattle: [%s] not exist \n", name)
    return False
