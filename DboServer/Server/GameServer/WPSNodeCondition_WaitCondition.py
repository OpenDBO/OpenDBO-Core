# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeCondition_WaitCondition.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeCondition_WaitCondition.cpp` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeCondition_WaitCondition import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeCondition(WPS_NODE_CONDITION_WAIT_CONDITION, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this



def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "operation") == 0:
        if _stricmp(pNode.GetValue(), "and") == 0:
            m_bOperationAND = True
            return CControlScriptNode.AddParam(pNode)
        if _stricmp(pNode.GetValue(), "or") == 0:
            m_bOperationAND = False
            return CControlScriptNode.AddParam(pNode)
        print("value '%s' dont exist \n", pNode.GetValue())

    print("CWPSNodeCondition_WaitCondition: [%s] not exist \n", name)
    return False
