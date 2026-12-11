# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsNodeAction_DWC_reward.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WpsNodeAction_DWC_reward.cpp` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WpsNodeAction_DWC_reward import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(WPS_NODE_ACTION_DWC_REWARD, lpszName)
    m_dwcTblidx = INVALID_TBLIDX
    m_byMissionIndex = INVALID_BYTE

def __del__(self):
    pass  # TODO(snake): port the rest of this




def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "dwc tblidx") == 0:
        m_dwcTblidx = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "mission index") == 0:
        byMission = pNode.GetValue()
        m_byMissionIndex = byMission > 0 ? byMission - 1 : INVALID_BYTE
        return CControlScriptNode.AddParam(pNode)

    print("CWpsNodeAction_DWC_reward: [%s] not exist \n", name)
    return False
