# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLCullingScheduling.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLCullingScheduling.cpp` (282 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLCullingScheduling import *  # noqa: F403 (it is fine)


from NtlTimer import *  # noqa: F403 (it is fine)

from NtlMath import *  # noqa: F403 (it is fine)
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)

# #ifndef dNTL_WORLD_CULLING_NEW  (preprocessor? i barely know her)

def __init__(self):
    m_iMaxCullAtomicNum = 500
    m_iCurrAtomicNum = 0

    m_sCullOp.iStartPointer = 0
    m_sCullOp.iEndPointer = 0

    m_bFpsRatio = True

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetCullingFpsRatio(self) -> "RwReal":
    if not m_bFpsRatio:
        return 1.0

    fFps = CNtlTimer.GetFps()

    if fFps < 5.0:
        return 0.3
    elif fFps < 10.0:
        return 0.5
    elif fFps < 20.0:
        return 0.85

    return 1.0

def Update(self, fElapsed) -> None:
    if IsFinish():
        return

    m_iCurrAtomicNum = 0

    iMaxCullAtomicNum = ( GetCullingFpsRatio() * m_iMaxCullAtomicNum )

    pPLEntity: "CNtlPLEntity" = None

    while 1:
        pPLEntity = m_sCullOp.pPLEntity[m_sCullOp.iStartPointer]
        if pPLEntity:
            pPLEntity.CullingTest(CNtlPLGlobal.m_RwCamera)

        m_sCullOp.iStartPointer += 1

        if m_sCullOp.iStartPointer >= m_sCullOp.iEndPointer:
            m_sCullOp.iStartPointer = 0
            m_sCullOp.iEndPointer = 0
            break

        # 스케쥴 갯수를 넘어서면...
        if m_iCurrAtomicNum >= iMaxCullAtomicNum:
            break

def AddCulling(self, pPLEntity) -> None:
    pPLEntity.SetCullingID(m_sCullOp.iEndPointer)

    m_sCullOp.pPLEntity[m_sCullOp.iEndPointer += 1] = pPLEntity

def RemoveCulling(self, pPLEntity) -> None:
    if pPLEntity == None:
        return

    iCullID = pPLEntity.GetCullingID()
    if iCullID == 0xffffffff:
        return

    m_sCullOp.pPLEntity[iCullID] = None

def EnableFpsRatio(self, bEnable) -> None:
    m_bFpsRatio = bEnable

def IsFinish(self) -> "RwBool":
    if m_sCullOp.iStartPointer >= m_sCullOp.iEndPointer:
        return True

    return False

def SetMaxCullAtomicNum(self, iNum) -> None:
    m_iMaxCullAtomicNum = iNum

def IncAtomicOperator(self) -> None:
    m_iCurrAtomicNum += 1

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////

CNtlPLCullingScheduling* CNtlPLCullingScheduling.m_pInstance = None


def __init__(self):
    m_CullObjOp.SetMaxCullAtomicNum(1000)
    m_CullObjOp.EnableFpsRatio(False)

    m_pInstance = self

def __del__(self):
    m_pInstance = None

def GetInstance(self) -> "CNtlPLCullingScheduling":
    return m_pInstance

def FillObjOp(self) -> None:
    it: "MapCulling.iterator" = None

    for it in range(m_mapObjCulling.begin(), m_mapObjCulling.end()):
        m_CullObjOp.AddCulling( (*it).second )

def FillOp(self) -> None:
    it: "MapCulling.iterator" = None

    for it in range(m_mapCharCulling.begin(), m_mapCharCulling.end()):
        m_CullOp.AddCulling( (*it).second )

    for it in range(m_mapEffCulling.begin(), m_mapEffCulling.end()):
        m_CullOp.AddCulling( (*it).second )

def Update(self, fElapsed) -> None:
    # object culling

    m_CullObjOp.Update(fElapsed)

    if m_CullObjOp.IsFinish():
        FillObjOp()

    #
    m_CullOp.Update(fElapsed)

    if m_CullOp.IsFinish():
        FillOp()

def AddCulling(self, pPLEntity) -> None:
    if pPLEntity == None:
        return

    it: "MapCulling.iterator" = None

    eType = pPLEntity.GetClassType()

    if eType == PLENTITY_OBJECT:
        it = m_mapObjCulling.find(pPLEntity)
        if it != m_mapObjCulling.end():
            return
        m_mapObjCulling[pPLEntity] = pPLEntity
    elif eType == PLENTITY_CHARACTER:
        it = m_mapCharCulling.find(pPLEntity)
        if it != m_mapCharCulling.end():
            return
        m_mapCharCulling[pPLEntity] = pPLEntity
    elif eType == PLENTITY_EFFECT:
        it = m_mapEffCulling.find(pPLEntity)
        if it != m_mapEffCulling.end():
            return
        m_mapEffCulling[pPLEntity] = pPLEntity

def RemoveCulling(self, uiClassType, pPLEntity) -> None:
    it: "MapCulling.iterator" = None

    if uiClassType == PLENTITY_OBJECT:
        it = m_mapObjCulling.find(pPLEntity)
        if it == m_mapObjCulling.end():
            return

        m_mapObjCulling.erase(it)

        m_CullObjOp.RemoveCulling(pPLEntity)
    elif uiClassType == PLENTITY_CHARACTER:
        it = m_mapCharCulling.find(pPLEntity)
        if it == m_mapCharCulling.end():
            return

        m_mapCharCulling.erase(it)

        m_CullOp.RemoveCulling(pPLEntity)
    elif uiClassType == PLENTITY_EFFECT:
        it = m_mapEffCulling.find(pPLEntity)
        if it == m_mapEffCulling.end():
            return

        m_mapEffCulling.erase(it)

        m_CullOp.RemoveCulling(pPLEntity)


def SetMaxCullAtomicNum(self, uiClassType, iNum) -> None:
    if uiClassType == PLENTITY_OBJECT:
        m_CullObjOp.SetMaxCullAtomicNum(iNum)
    else:
        m_CullOp.SetMaxCullAtomicNum(iNum)

def IncAtomicOperator(self, uiClassType) -> None:
    if uiClassType == PLENTITY_OBJECT:
        m_CullObjOp.IncAtomicOperator()
    else:
        m_CullOp.IncAtomicOperator()

# #endif
