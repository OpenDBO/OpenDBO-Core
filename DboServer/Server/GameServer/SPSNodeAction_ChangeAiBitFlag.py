# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_ChangeAiBitFlag.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_ChangeAiBitFlag.cpp` (261 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SPSNodeAction_ChangeAiBitFlag import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)



def __init__(self, lpszName, eScriptType):
    super().__init__()  # was a C++ initializer list: m_eScriptType(eScriptType), CControlScriptNodeAction(SPS_NODE_ACTION_CHANGEAIBITFLAG, lpszName)
    m_dwAi_Bit_Flag = 0
    m_dwAi_Bit_Mask = 0
    m_eScriptType = eScriptType

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetParameterMap(self) -> "CControlScriptNode.sPARAMETER_INFO":
    return None


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "attack type") == 0:
        m_dwAi_Bit_Flag &= 0xFFFFFFFE
        m_dwAi_Bit_Flag &= 0xFFFFFFFD
        m_dwAi_Bit_Flag &= 0xFFFFFFFB
        m_dwAi_Bit_Flag &= 0xFFFFFFF7
        m_dwAi_Bit_Mask |= 1
        m_dwAi_Bit_Mask |= 2
        m_dwAi_Bit_Mask |= 4
        m_dwAi_Bit_Mask |= 8

        value = pNode.GetValue()

        if _stricmp(value, "defensive") == 0:
            m_dwAi_Bit_Mask |= 1
            m_dwAi_Bit_Flag |= 1
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(value, "timid") == 0:
            m_dwAi_Bit_Mask |= 2
            m_dwAi_Bit_Flag |= 2
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(value, "offensive") == 0:
            m_dwAi_Bit_Mask |= 4
            m_dwAi_Bit_Flag |= 4
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(value, "smart offensive") == 0:
            m_dwAi_Bit_Mask |= 8
            m_dwAi_Bit_Flag |= 8
            return CControlScriptNode.AddParam(pNode)

        print("CSPSNodeAction_ChangeAiBitFlag: value [%s] not exist \n", value)
        return False


    if _stricmp(name, "flee type") == 0:
        value = pNode.GetValue()

        if _stricmp(value, "desperation off") == 0:
            m_dwAi_Bit_Mask |= 0x20
            m_dwAi_Bit_Flag &= 0xFFFFFFDF
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(value, "flee off") == 0:
            m_dwAi_Bit_Mask |= 0x40
            m_dwAi_Bit_Flag &= 0xFFFFFFBF
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(value, "retreat off") == 0:
            m_dwAi_Bit_Mask |= 0x80
            m_dwAi_Bit_Flag &= 0xFFFFFF7F
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(value, "desperation on") == 0:
            m_dwAi_Bit_Mask |= 0x20
            m_dwAi_Bit_Flag |= 0x20
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(value, "flee on") == 0:
            m_dwAi_Bit_Mask |= 0x40
            m_dwAi_Bit_Flag |= 0x40
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(value, "retreat on") == 0:
            m_dwAi_Bit_Mask |= 0x80
            m_dwAi_Bit_Flag |= 0x80
            return CControlScriptNode.AddParam(pNode)

        print("CSPSNodeAction_ChangeAiBitFlag: value [%s] not exist \n", value)
        return False


    if _stricmp(name, "targetting type") == 0:
        m_dwAi_Bit_Flag &= 0xFFFFFDFF
        m_dwAi_Bit_Flag &= 0xFFFFFBFF
        m_dwAi_Bit_Flag &= 0xFFFFF7FF
        m_dwAi_Bit_Flag &= 0xFFFFEFFF
        m_dwAi_Bit_Mask |= 0x200
        m_dwAi_Bit_Mask |= 0x400
        m_dwAi_Bit_Mask |= 0x800
        m_dwAi_Bit_Mask |= 0x1000

        value = pNode.GetValue()

        if _stricmp(value, "revenge") == 0:
            m_dwAi_Bit_Flag |= 0x400
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(value, "mean") == 0:
            m_dwAi_Bit_Flag |= 0x800
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(value, "brave") == 0:
            m_dwAi_Bit_Flag |= 0x1000
            return CControlScriptNode.AddParam(pNode)

        print("CSPSNodeAction_ChangeAiBitFlag: value [%s] not exist \n", value)
        return False

    if _stricmp(name, "help type") == 0:
        value = pNode.GetValue()

        if _stricmp(value, "alliance help off") == 0:
            m_dwAi_Bit_Mask |= 0x8000
            m_dwAi_Bit_Flag &= 0xFFFF7FFF
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(value, "defend off") == 0:
            m_dwAi_Bit_Mask |= 0x10000
            m_dwAi_Bit_Flag &= 0xFFFEFFFF
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(value, "alliance help on") == 0:
            m_dwAi_Bit_Mask |= 0x8000
            m_dwAi_Bit_Flag |= 0x8000
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(value, "defend on") == 0:
            m_dwAi_Bit_Mask |= 0x10000
            m_dwAi_Bit_Flag |= 0x10000
            return CControlScriptNode.AddParam(pNode)

        print("CSPSNodeAction_ChangeAiBitFlag: value [%s] not exist \n", value)
        return False


    if _stricmp(name, "move type") == 0:
        value = pNode.GetValue()

        if _stricmp(value, "chace on") == 0:
            m_dwAi_Bit_Mask |= 0x100000
            m_dwAi_Bit_Flag &= 0xFFEFFFFF
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(value, "move on") == 0:
            m_dwAi_Bit_Mask |= 0x200000
            m_dwAi_Bit_Flag &= 0xFFDFFFFF
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(value, "chace off") == 0:
            m_dwAi_Bit_Mask |= 0x100000
            m_dwAi_Bit_Flag |= 0x100000
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(value, "move off") == 0:
            m_dwAi_Bit_Mask |= 0x200000
            m_dwAi_Bit_Flag |= 0x200000
            return CControlScriptNode.AddParam(pNode)

        print("CSPSNodeAction_ChangeAiBitFlag: value [%s] not exist \n", value)
        return False


    if _stricmp(name, "only skill") == 0:
        value = pNode.GetValue()

        if _stricmp(value, "on") == 0:
            m_dwAi_Bit_Mask |= 0x10
            m_dwAi_Bit_Flag |= 0x10
            return CControlScriptNode.AddParam(pNode)

        if _stricmp(value, "off") == 0:
            m_dwAi_Bit_Mask |= 0x10
            m_dwAi_Bit_Flag &= 0xFFFFFFEF
            return CControlScriptNode.AddParam(pNode)

        print("CSPSNodeAction_ChangeAiBitFlag: value [%s] not exist \n", value)
        return False


    print("CSPSNodeAction_ChangeAiBitFlag: [%s] not exist \n", name)
    return False
