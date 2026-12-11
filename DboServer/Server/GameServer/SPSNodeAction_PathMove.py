# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_PathMove.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_PathMove.cpp` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SPSNodeAction_PathMove import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(SPS_NODE_ACTION_PATH_MOVE, lpszName)
    m_pathTblidx = INVALID_TBLIDX
    m_bRunMode = False
    m_fPointRadius = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "tblidx") == 0:
        m_pathTblidx = floor(pNode.GetValue())
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "run mode") == 0:
        m_bRunMode = pNode.GetValue() != 0.0
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "radius") == 0:
        m_fPointRadius = float(pNode.GetValue())
        return CControlScriptNode.AddParam(pNode)

    print("CSPSNodeAction_PathMove: [%s] not exist \n", name)

    return False
