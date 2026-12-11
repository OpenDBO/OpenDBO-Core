# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeAction_SendEventToWPS.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/AISNodeAction_SendEventToWPS.cpp` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from AISNodeAction_SendEventToWPS import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(AIS_NODE_ACTION_SENDEVENTTOWPS, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetParameterMap(self) -> "CControlScriptNode.sPARAMETER_INFO":
    return None

def AddParam(self, pNode) -> "bool":
    return CControlScriptNode.AddParam(pNode)
