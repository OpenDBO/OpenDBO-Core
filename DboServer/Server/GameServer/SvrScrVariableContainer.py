# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SvrScrVariableContainer.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SvrScrVariableContainer.cpp` (78 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SvrScrVariableContainer import *  # noqa: F403 (it is fine)
from ControlScriptNode import *  # noqa: F403 (it is fine)
from ControlStateEx import *  # noqa: F403 (it is fine)
from SvrScrVariableMap import *  # noqa: F403 (it is fine)



def __init__(self, pControlSate):
    m_eContainerType = CONTAINER_CONTROLSTATE
    m_pVarialbeMap = None
    m_pScriptNode = None
    m_pControlState = pControlSate
def __init__(self, pScriptNode):
    m_eContainerType = CONTAINER_SCRIPTNODE
    m_pVarialbeMap = None
    m_pScriptNode = pScriptNode
    m_pControlState = None

def __del__(self):
    pass  # TODO(snake): port the rest of this



def GetVariable(self, name) -> "sSSD_VARIABLE":
    if m_eContainerType:
        if m_eContainerType == CONTAINER_SCRIPTNODE:
            if m_pScriptNode:
                return m_pScriptNode.GetVariable(name)
        elif m_eContainerType == CONTAINER_CONTROLSTATE and m_pControlState:
            return m_pControlState.GetVariable(name)
    elif m_pVarialbeMap:
        return m_pVarialbeMap.GetVariable(name)

    return None


def UpdateVariable(self, name, sVariable) -> "eSSD_VARIABLE_RESULT":
    if m_eContainerType:
        if m_eContainerType == CONTAINER_SCRIPTNODE:
            if m_pScriptNode:
                return m_pScriptNode.UpdateVariable(name, sVariable)
        elif m_eContainerType == CONTAINER_CONTROLSTATE:
            if m_pControlState:
                return m_pControlState.UpdateVariable(name, sVariable)
    elif m_pVarialbeMap:
        return m_pVarialbeMap.Update(name, sVariable)

    return SSD_VARIABLE_RESULT_VARIABLE_NOT_EXIST
