# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeCondition_LoopCond.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeCondition_LoopCond.cpp` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeCondition_LoopCond import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeCondition(WPS_NODE_CONDITION_LOOP_COND, lpszName)
    m_bOperationAND = False
    m_bReverse = True

def __del__(self):
    pass  # TODO(snake): port the rest of this



def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "reverse") == 0:
        if _stricmp(pNode.GetValue(), "true") == 0:
            m_bReverse = True
        elif _stricmp(pNode.GetValue(), "false") == 0:
            m_bReverse = False
        else:
            print("CWPSNodeCondition_LoopCond::AddParam reverse: [%s] not available \n", pNode.GetValue())
            return False

        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "operation") == 0:
        if _stricmp(pNode.GetValue(), "true") == 0:
            m_bOperationAND = True
        elif _stricmp(pNode.GetValue(), "false") == 0:
            m_bOperationAND = False
        else:
            print("CWPSNodeCondition_LoopCond::AddParam reverse: [%s] not available \n", pNode.GetValue())
            return False

        return CControlScriptNode.AddParam(pNode)

    print("CWPSNodeCondition_LoopCond: [%s] not exist \n", name)

    return False
