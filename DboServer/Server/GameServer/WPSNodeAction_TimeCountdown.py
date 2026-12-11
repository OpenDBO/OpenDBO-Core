# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_TimeCountdown.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_TimeCountdown.cpp` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeAction_TimeCountdown import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(WPS_NODE_ACTION_TIME_COUNTDOWN, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetParameterMap(self) -> "CWPSNodeAction_TimeCountdown.sPARAMETER_INFO":
    return None


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    print("CWPSNodeAction_TimeCountdown: [%s] not exist \n", name)
    return False
