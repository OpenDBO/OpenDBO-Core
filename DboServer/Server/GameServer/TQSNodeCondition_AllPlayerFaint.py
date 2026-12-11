# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeCondition_AllPlayerFaint.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeCondition_AllPlayerFaint.cpp` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TQSNodeCondition_AllPlayerFaint import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeCondition(TQS_NODE_CONDITION_ALL_PLAYER_FAINT, lpszName)
    m_bTmqFail = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetParameterMap(self) -> "CTQSNodeCondition_AllPlayerFaint.sPARAMETER_INFO":
    return None


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()
    value = pNode.GetValue()


    if _stricmp(name, "tmq fail") == 0:
        if _stricmp(value, "true") == 0:
            m_bTmqFail = True
        else:
            print("CTQSNodeCondition_AllPlayerFaint: name[%s] value '%s' not exist \n", name, value)

        return CControlScriptNode.AddParam(pNode)

    print("CTQSNodeCondition_AllPlayerFaint: [%s] not exist \n", name)
    return False
