# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_SendEventToTs.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_SendEventToTs.cpp` (84 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeAction_SendEventToTs import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(WPS_NODE_ACTION_SEND_EVENT_TO_TS, lpszName)
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetParameterMap(self) -> "CWPSNodeAction_SendEventToTs.sPARAMETER_INFO":
    return None


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "event id") == 0:
        m_teId = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)


    print("CWPSNodeAction_SendEventToTs: [%s] not exist \n", name)
    return False

def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "trigger type") == 0:
        if _stricmp(pNode.GetValue(), "quest") == 0:
            m_byTriggerType = 0  #TRIGGER_TYPE_QUEST (CSPSNodeAction_SendEventToTs::eTRIGGER_TYPE)
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(pNode.GetValue(), "pc") == 0:
            m_byTriggerType = 1  #TRIGGER_TYPE_PC (CSPSNodeAction_SendEventToTs::eTRIGGER_TYPE)
            return CControlScriptNode.AddParam(pNode)

        print("value '%s' dont exist \n", pNode.GetValue())

    if _stricmp(name, "apply type") == 0:
        if _stricmp(pNode.GetValue(), "register all") == 0:
            m_eApplyType = SSD_TSEVENT_APPLY_TYPE_REGISTER_ALL
            return CControlScriptNode.AddParam(pNode)

        print("value '%s' dont exist \n", pNode.GetValue())

    print("CWPSNodeAction_SendEventToTs: [%s] not exist \n", name)
    return False


def Init(self) -> None:
    m_byTriggerType = INVALID_BYTE
    m_eApplyType = INVALID_SSD_TSEVENT_APPLY_TYPE
    m_byTargetType = SSD_TARGET_SELF
    m_targetTblidx = INVALID_TBLIDX
    m_fRadius = 0.0
    m_teId = -1
