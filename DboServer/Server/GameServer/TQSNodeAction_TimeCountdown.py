# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeAction_TimeCountdown.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeAction_TimeCountdown.cpp` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TQSNodeAction_TimeCountdown import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(TQS_NODE_ACTION_TIME_COUNTDOWN, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetParameterMap(self) -> "CTQSNodeAction_TimeCountdown.sPARAMETER_INFO":
    return None


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()
    value = pNode.GetValue()


    if _stricmp(name, "mode") == 0:
        if _stricmp(value, "start") == 0:
            m_bCountdown = True
        elif _stricmp(value, "stop") == 0:
            m_bCountdown = False
        else:
            print("CTQSNodeAction_TimeCountdown: name[%s] value '%s' not exist \n", name, value)

        return CControlScriptNode.AddParam(pNode)

    print("CTQSNodeAction_TimeCountdown: [%s] not exist \n", name)
    return False
