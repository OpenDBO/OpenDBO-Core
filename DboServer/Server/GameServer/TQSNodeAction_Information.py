# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeAction_Information.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeAction_Information.cpp` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TQSNodeAction_Information import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)
from NtlTimeQuest import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(TQS_NODE_ACTION_INFORMATION, lpszName)
    m_eInfoType = TIMEQUEST_INFORMATION_TYPE_SCENARIO

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetParameterMap(self) -> "CTQSNodeAction_Information.sPARAMETER_INFO":
    return None


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()
    value = pNode.GetValue()

    if _stricmp(name, "info type") == 0:
        if _stricmp(value, "stage") == 0:
            m_eInfoType = TIMEQUEST_INFORMATION_TYPE_STAGE
        return CControlScriptNode.AddParam(pNode)

    print("CTQSNodeAction_Information: [%s] not exist \n", name)
    return False
