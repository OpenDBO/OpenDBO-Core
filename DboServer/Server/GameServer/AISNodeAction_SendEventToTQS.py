# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeAction_SendEventToTQS.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/AISNodeAction_SendEventToTQS.cpp` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from AISNodeAction_SendEventToTQS import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(AIS_NODE_ACTION_SENDEVENTTOTQS, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetParameterMap(self) -> "CControlScriptNode.sPARAMETER_INFO":
    return None

def AddParam(self, pNode) -> "bool":
    return CControlScriptNode.AddParam(pNode)
