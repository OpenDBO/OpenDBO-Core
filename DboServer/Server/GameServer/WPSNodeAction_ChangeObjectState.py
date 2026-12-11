# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_ChangeObjectState.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_ChangeObjectState.cpp` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeAction_ChangeObjectState import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)
from NtlQuest import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(WPS_NODE_ACTION_CHANGE_OBJECT_STATE, lpszName)
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetParameterMap(self) -> "CWPSNodeAction_ChangeObjectState.sPARAMETER_INFO":
    return None


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "index") == 0:
        m_objectTblidx = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "state") == 0:
        m_mainState = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "substate show") == 0:
        if pNode.GetValue() == 0.0:
            BIT_FLAG_SET(m_subStateUnset, TOBJECT_SUBSTATE_FLAG_SHOW)
        else:
            BIT_FLAG_SET(m_subStateSet, TOBJECT_SUBSTATE_FLAG_SHOW)

        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "substate unselect") == 0:
        if pNode.GetValue() == 0.0:
            BIT_FLAG_SET(m_subStateUnset, TOBJECT_SUBSTATE_FLAG_UNSELECT)
        else:
            BIT_FLAG_SET(m_subStateSet, TOBJECT_SUBSTATE_FLAG_UNSELECT)

        return CControlScriptNode.AddParam(pNode)


    print("CWPSNodeAction_ChangeObjectState: [%s] not exist \n", name)
    return False


def Init(self) -> None:
    m_objectTblidx = INVALID_TBLIDX
    m_mainState = TOBJECT_STATE_NONE
    m_subStateSet = 0
    m_subStateUnset = 0
