# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeAction_Teleport.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeAction_Teleport.cpp` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TQSNodeAction_Teleport import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(TQS_NODE_ACTION_TELEPORT, lpszName)
    m_vLoc.Reset()
    m_vDir.Reset()

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetParameterMap(self) -> "CTQSNodeAction_Teleport.sPARAMETER_INFO":
    return None


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "loc x") == 0:
        m_vLoc.x = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "loc y") == 0:
        m_vLoc.y = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "loc z") == 0:
        m_vLoc.z = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "dir x") == 0:
        m_vDir.x = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "dir z") == 0:
        m_vDir.z = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    print("CTQSNodeAction_Teleport: [%s] not exist \n", name)
    return False
