# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeCondition_RecvEventFromTQS.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/AISNodeCondition_RecvEventFromTQS.cpp` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from AISNodeCondition_RecvEventFromTQS import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeCondition(AIS_NODE_CONDITION_RECV_EVENT_FROM_TQS, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetParameterMap(self) -> "CControlScriptNode.sPARAMETER_INFO":
    return None

def AddParam(self, pNode) -> "bool":
    return CControlScriptNode.AddParam(pNode)
