# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_TargetFixAttack.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_TargetFixAttack.cpp` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SPSNodeAction_TargetFixAttack import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)
from NtlObject import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(SPS_NODE_ACTION_TARGETFIXATTACK, lpszName)
    m_eObjType = INVALID_OBJTYPE
    m_tblidxBot = INVALID_TBLIDX
    m_fScanRange = INVALID_FLOAT
    m_fEndValue_Percent_Target_LP = INVALID_FLOAT
    m_eEndType = INVALID_ENDTYPE

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "bot tblidx") == 0:
        m_tblidxBot = floor(pNode.GetValue())
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "scan range") == 0:
        m_fScanRange = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "end value") == 0:
        if m_eEndType == ePERCENT_TARGET_LP:
            m_fEndValue_Percent_Target_LP = pNode.GetValue()
            return CControlScriptNode.AddParam(pNode)

    print("CSPSNodeAction_Escort: [%s] not exist \n", name)
    return False


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "obj type") == 0:
        sub = pNode.GetValue()

        if _stricmp(sub, "pc") == 0:
            m_eObjType = OBJTYPE_PC
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(sub, "npc") == 0:
            m_eObjType = OBJTYPE_NPC
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(sub, "mob") == 0:
            m_eObjType = OBJTYPE_MOB
            return CControlScriptNode.AddParam(pNode)

        print("CSPSNodeAction_TargetFixAttack: sub [%s] not exist \n", sub)
        return False
    elif _stricmp(name, "end type") == 0:
        sub = pNode.GetValue()

        if _stricmp(sub, "percent target lp") == 0:
            m_eEndType = ePERCENT_TARGET_LP
            return CControlScriptNode.AddParam(pNode)

        print("CSPSNodeAction_TargetFixAttack: sub [%s] not exist \n", sub)
        return False

    print("CSPSNodeAction_TargetFixAttack: [%s] not exist \n", name)
    return False
