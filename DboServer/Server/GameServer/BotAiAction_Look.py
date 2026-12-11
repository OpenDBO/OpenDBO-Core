# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_Look.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_Look.cpp` (95 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_Look import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)


def __init__(self, pBot, hTarget, dwWaitTime):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_LOOK, "BOTCONTROL_ACTION_LOOK"),
    m_sAggroData(hTarget, 0, 0)
    m_hTarget = hTarget
    m_bIsAggroData = False
    m_dwWaitTime = dwWaitTime
    m_dwTime = 0


def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    sAggro = GetBot().GetTargetListManager().GetAggroPoint(GetBot().GetTargetHandle())
    if sAggro:
        m_bIsAggroData = True
        m_sAggroData = *sAggro
    else:
        m_bIsAggroData = False

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if not m_bIsAggroData:
        m_status = COMPLETED
        return m_status

    if m_hTarget != GetBot().GetTargetHandle():
        m_status = COMPLETED
        return m_status

    sAggro = GetBot().GetTargetListManager().GetAggroPoint(GetBot().GetTargetHandle())
    if not sAggro:
        m_status = COMPLETED
        return m_status

    if m_sAggroData.hObject == sAggro.hObject and m_sAggroData.dwAggroPoint == sAggro.dwAggroPoint:
        pTarget = g_pObjectManager.GetChar(m_hTarget)
        if pTarget and pTarget.IsInitialized():
            CNtlVector vLookDir(pTarget.GetCurLoc().operator-(GetBot().GetCurLoc()))
            vLookDir.y = 0.0

            if vLookDir.SafeNormalize() and m_vBackupLookDir.operator!=(vLookDir):
                m_vBackupLookDir.operator=(vLookDir)
                GetBot().SetCurDir(vLookDir)

            m_dwTime = UnsignedSafeIncrease<DWORD>(m_dwTime, dwTickDiff)
            if m_dwWaitTime <= m_dwTime:
                m_dwTime = 0
                m_status = COMPLETED
        else:
            m_status = COMPLETED
    else:
        m_status = COMPLETED

    return m_status
