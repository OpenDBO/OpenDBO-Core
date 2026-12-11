# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsNodeCondition_CCBD_pattern.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WpsNodeCondition_CCBD_pattern.cpp` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WpsNodeCondition_CCBD_pattern import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeCondition(WPS_NODE_CONDITION_CCBD_PATTERN, lpszName)
    m_byIndex = INVALID_BYTE
    m_titleIdx = INVALID_TBLIDX
    m_subTitleIdx = INVALID_TBLIDX
    m_bUseTimeLimit = False

def __del__(self):
    pass  # TODO(snake): port the rest of this




def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "index") == 0:
        m_byIndex = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "title tblidx") == 0:
        m_titleIdx = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "sub title tblidx") == 0:
        m_subTitleIdx = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    print("CWpsNodeAction_CCBD_pattern: [%s] not exist \n", name)
    return False

def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()
    value = pNode.GetValue()

    if _stricmp(name, "use limit timer") == 0:
        if _stricmp(value, "true") == 0:
            m_bUseTimeLimit = True
        return CControlScriptNode.AddParam(pNode)

    print("CWpsNodeAction_CCBD_pattern: [%s] not exist \n", name)
    return False
