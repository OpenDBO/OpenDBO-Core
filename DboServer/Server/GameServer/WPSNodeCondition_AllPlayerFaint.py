# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeCondition_AllPlayerFaint.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeCondition_AllPlayerFaint.cpp` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeCondition_AllPlayerFaint import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeCondition(WPS_NODE_CONDITION_ALL_PLAYER_FAINT, lpszName)
    m_bWpsFail = False

def __del__(self):
    pass  # TODO(snake): port the rest of this



def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()


    print("CWPSNodeCondition_AllPlayerFaint: [%s] not exist \n", name)
    return False
