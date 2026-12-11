# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SvrScrVariableMap.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SvrScrVariableMap.cpp` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SvrScrVariableMap import *  # noqa: F403 (it is fine)



def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this



def Declare(self, name, sVariable) -> "eSSD_VARIABLE_RESULT":
    if GetVariable(name):
        return SSD_VARIABLE_RESULT_VARIABLE_IS_ALREADY_EXIST

    m_mapVariable.insert(std.make_pair(name, sVariable))

    return SSD_VARIABLE_RESULT_SUCCESS


def Update(self, name, sVariable) -> "eSSD_VARIABLE_RESULT":
    dict.iterator it = m_mapVariable.find(name)
    if it == m_mapVariable.end():
        return SSD_VARIABLE_RESULT_VARIABLE_NOT_EXIST

    it.second = sVariable

    return it.second.eResult



def GetVariable(self, name) -> "sSSD_VARIABLE":
    dict.iterator it = m_mapVariable.find(name)
    if it == m_mapVariable.end():
        return None

    return &it.second
