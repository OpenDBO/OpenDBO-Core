# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_Scan.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_Scan.cpp` (85 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiCondition_Scan import *  # noqa: F403 (it is fine)
from AISNodeCondition_Scan import *  # noqa: F403 (it is fine)
from AIScriptControlFactoy import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiCondition(pBot, BOTCONTROL_CONDITION_SCAN, "BOTCONTROL_CONDITION_SCAN")
    m_eObjType = INVALID_OBJTYPE
    m_tblidx = INVALID_TBLIDX
    m_wRange = 255
    m_dwTime = 0
    m_scriptnodeID = INVALID_DWORD

def __del__(self):
    pass  # TODO(snake): port the rest of this

def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pCond = CAISNodeCondition_Scan(pControlScriptNode)
    if pCond:
        m_eObjType = pCond.m_eObjType
        m_tblidx = pCond.m_tblidx
        m_wRange = pCond.m_wRange
        m_scriptnodeID = pControlScriptNode.GetNodeIndex()

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CAISNodeCondition_Scan", pControlScriptNode)
    return False

def CopyTo(self, pTo) -> None:
    pCond = CBotAiCondition_Scan(pTo)
    if pCond:
        pCond.m_eObjType = m_eObjType
        pCond.m_tblidx = m_tblidx
        pCond.m_wRange = m_wRange
        pCond.m_dwTime = m_dwTime
        pCond.m_scriptnodeID = m_scriptnodeID

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    m_dwTime = UnsignedSafeIncrease<DWORD>(m_dwTime, dwTickDiff)
    if m_dwTime < 1000:
        return m_status

    m_dwTime = 0

    if m_eObjType == OBJTYPE_PC:
        if GetBot().ConsiderScanTarget(m_wRange) == INVALID_HOBJECT:
            return m_status
    elif m_eObjType == OBJTYPE_NPC or m_eObjType == OBJTYPE_MOB:
        if GetBot().ConsiderScanObject(m_tblidx, m_wRange) == INVALID_HOBJECT:
            return m_status
    else:
        m_status = FAILED
        return m_status

    CAIScriptControlFactoy mFactory(GetBot())

    if not GetBot().GetControlStateManager().CopySubControl(m_scriptnodeID, self, GetBot().GetBotController().GetCurrentState(), mFactory):
        m_status = FAILED
        return m_status

    return m_status
