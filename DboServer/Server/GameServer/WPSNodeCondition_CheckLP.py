# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeCondition_CheckLP.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeCondition_CheckLP.cpp` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeCondition_CheckLP import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)
from NtlObject import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeCondition(WPS_NODE_CONDITION_CHECK_LP, lpszName)
    m_eObjType = INVALID_OBJTYPE
    m_index = INVALID_TBLIDX
    m_group = INVALID_SPAWNGROUPID
    m_byPercent = INVALID_BYTE

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "index") == 0:
        m_index = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "group") == 0:
        m_group = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "lp") == 0:
        m_byPercent = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    print("CWPSNodeCondition_CheckLP: [%s] not exist \n", name)
    return False

def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "type") == 0:
        if _stricmp(pNode.GetValue(), "mob") == 0:
            m_eObjType = OBJTYPE_MOB
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(pNode.GetValue(), "npc") == 0:
            m_eObjType = OBJTYPE_NPC
            return CControlScriptNode.AddParam(pNode)

        print("value '%s' dont exist \n", pNode.GetValue())

    print("CWPSNodeCondition_CheckLP: [%s] not exist \n", name)
    return False
