# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_SendEventToTqs.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_SendEventToTqs.cpp` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeAction_SendEventToTqs import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(WPS_NODE_ACTION_SEND_EVENT_TO_TQS, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetParameterMap(self) -> "CWPSNodeAction_SendEventToTqs.sPARAMETER_INFO":
    return None


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()


    print("CWPSNodeAction_SendEventToTqs: [%s] not exist \n", name)
    return False
