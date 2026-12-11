# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_SkillUse.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_SkillUse.cpp` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SPSNodeAction_SkillUse import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(SPS_NODE_ACTION_SKILLUSE, lpszName)
    m_bySkillIndex = INVALID_BYTE

def __del__(self):
    pass  # TODO(snake): port the rest of this



def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "skill index") == 0:
        m_bySkillIndex = floor(pNode.GetValue())
        return CControlScriptNode.AddParam(pNode)

    print("CSPSNodeAction_SkillUse: [%s] not exist \n", name)
    return False
