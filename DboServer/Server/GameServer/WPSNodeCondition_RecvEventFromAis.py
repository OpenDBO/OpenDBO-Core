# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeCondition_RecvEventFromAis.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeCondition_RecvEventFromAis.cpp` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeCondition_RecvEventFromAis import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)
from NtlObject import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeCondition(WPS_NODE_CONDITION_RECV_EVENT_FROM_AIS, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    print("CWPSNodeCondition_RecvEventFromAis: [%s] not exist \n", name)
    return False

def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    print("CWPSNodeCondition_RecvEventFromAis: [%s] not exist \n", name)
    return False
