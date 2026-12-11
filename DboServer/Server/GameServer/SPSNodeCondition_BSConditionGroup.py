# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeCondition_BSConditionGroup.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeCondition_BSConditionGroup.cpp` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SPSNodeCondition_BSConditionGroup import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeCondition(SPS_NODE_CONDITION_BS_CONDITION_GROUP, lpszName)
    m_bOperatorAnd = True

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "operation") == 0:
        sub = pNode.GetName()

        if _stricmp(sub, "and") == 0:
            m_bOperatorAnd = True
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(sub, "or") == 0:
            m_bOperatorAnd = False
            return CControlScriptNode.AddParam(pNode)

        print("CSPSNodeCondition_BSConditionGroup: sub [%s] not exist \n", sub)
        return False

    print("CSPSNodeCondition_BSConditionGroup: [%s] not exist \n", name)
    return False
