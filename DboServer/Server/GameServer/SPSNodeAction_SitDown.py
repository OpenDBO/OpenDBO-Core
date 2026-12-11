# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_SitDown.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_SitDown.cpp` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SPSNodeAction_SitDown import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(SPS_NODE_ACTION_SITDOWN, lpszName)
    m_bSitDown = True

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetParameterMap(self) -> "CControlScriptNode.sPARAMETER_INFO":
    return None

def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "sitdown") == 0:
        if _stricmp(pNode.GetValue(), "true") == 0:
            m_bSitDown = True
        elif _stricmp(pNode.GetValue(), "false") == 0:
            m_bSitDown = False
        else:
            print("CSPSNodeAction_SitDown: sitdown is not true or false. [%s] \n", pNode.GetValue())
            return False

        return CControlScriptNode.AddParam(pNode)

    print("CSPSNodeAction_SitDown: [%s] not exist \n", name)
    return False
