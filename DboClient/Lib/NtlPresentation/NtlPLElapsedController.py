# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLElapsedController.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLElapsedController.cpp` (161 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLElapsedController import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEntity import *  # noqa: F403 (it is fine)


def __init__(self):
    m_fCurrTime = 0.0
    m_fLifeTime = 0.0
    m_fWeightValue = 1.0

    m_pPLEntity = None
    m_bFinish = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self, pPLEntity, fLifeTime, fWeightValue) -> None:
    NTL_PRE("CNtlElapsedController::Enter => pPLEntity is null ")

    m_pPLEntity = pPLEntity
    m_fLifeTime = fLifeTime
    m_fWeightValue = fWeightValue

    fPLWeightValue = m_pPLEntity.GetWeightElapsedTime()
    m_pPLEntity.SetWeightElapsedTime(fPLWeightValue*fWeightValue)

def Update(self, fElapsed) -> None:
    m_fCurrTime += fElapsed
    if m_fCurrTime >= m_fLifeTime:
        m_bFinish = True

def Exit(self) -> None:
    fPLWeightValue = m_pPLEntity.GetWeightElapsedTime()
    m_pPLEntity.SetWeightElapsedTime(fPLWeightValue/m_fWeightValue)

def IsFinish(self) -> "RwBool":
    return m_bFinish

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_pPLEntity = None
    memset(m_pController, 0, len(CNtlElapsedController*)*MAX_ELAP_CONTROLLER)
    m_chRef = 0
    m_bFinish = False

def __del__(self):
    if m_chRef > 0:
        for i in range(0, MAX_ELAP_CONTROLLER):
            if m_pController[i]:
                NTL_DELETE(m_pController[i])

    m_pPLEntity.EnableWeightElapsedTime(False)
    m_pPLEntity.SetWeightElapsedTime(1.0)

def DeleteLongTimeController(self) -> "RwInt32":
    iIdx = 0
    fLongTime = 0.0

    for i in range(0, MAX_ELAP_CONTROLLER):
        if m_pController[i]:
            if m_pController[i].m_fCurrTime >= fLongTime:
                iIdx = i

    m_pController[iIdx].Exit()
    NTL_DELETE(m_pController[iIdx])

    m_chRef -= 1

    return iIdx

def CreateController(self, fLifeTime, fWeightValue) -> None:
    iIdx = 0

    if m_chRef >= MAX_ELAP_CONTROLLER:
        iIdx = DeleteLongTimeController()
    else:
        for i in range(0, MAX_ELAP_CONTROLLER):
            if m_pController[i] == None:
                iIdx = i
                break

    m_pController[iIdx] = NTL_NEW CNtlElapsedController
    m_pController[iIdx].Enter(m_pPLEntity, fLifeTime, fWeightValue)

    if m_chRef == 0:
        m_pPLEntity.EnableWeightElapsedTime(True)

    m_chRef += 1

def Update(self, fElapsed) -> None:
    for i in range(0, MAX_ELAP_CONTROLLER):
        if m_pController[i]:
            m_pController[i].Update(fElapsed)
            if m_pController[i].IsFinish():
                m_pController[i].Exit()
                NTL_DELETE(m_pController[i])

                m_chRef -= 1

def SetControlEntity(self, pPLEntity) -> None:
    m_pPLEntity = pPLEntity

def IsFinish(self) -> "RwBool":
    if m_chRef <= 0:
        return True

    return False
