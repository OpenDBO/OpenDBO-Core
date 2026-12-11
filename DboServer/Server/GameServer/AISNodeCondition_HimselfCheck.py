# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeCondition_HimselfCheck.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/AISNodeCondition_HimselfCheck.cpp` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from AISNodeCondition_HimselfCheck import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeCondition(AIS_NODE_CONDITION_HIMSELF_CHECK, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetParameterMap(self) -> "CControlScriptNode.sPARAMETER_INFO":
    return None

def AddParam(self, pNode) -> "bool":
    return CControlScriptNode.AddParam(pNode)

def AddParam(self, pNode) -> "bool":
    return CControlScriptNode.AddParam(pNode)
