# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobStatusAnimSyncManager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobStatusAnimSyncManager.cpp` (630 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobStatusAnimSyncManager import *  # noqa: F403 (it is fine)


# simulation
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        m_hUnit = INVALID_SERIAL_ID
        m_iCurValue = 0
        m_iMaxValue = 0


def SetUIntHandle(self, hUnit) -> None:
    m_hUnit = hUnit

def GetUIntHandle(self) -> "SERIAL_HANDLE":
    return m_hUnit


def SetValue(self, iCurrValue, iMaxValue) -> None:
    m_iCurValue = iCurrValue
    m_iMaxValue = iMaxValue


def GetValue(self, iCurrvalue, iMaxValue) -> None:
    iCurrvalue = m_iCurValue
    iMaxValue = m_iMaxValue


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_hSerialId = INVALID_SERIAL_ID
        m_hSyncStatus = INVALID_SYNCEVENT_ID
        m_pServerSyncUnit = None
        m_fExceptTime = 0.0
        m_bFinish = False
        m_fLifeTime = 5.0

def __del__(self):
    it: "ListAnimSyncUnit.iterator" = None
    for it in range(m_listAnimSyncUnit.begin(), m_listAnimSyncUnit.end()):
        NTL_DELETE( *it )

    m_listAnimSyncUnit.clear()

    NTL_DELETE( m_pServerSyncUnit )

def Update(self, fElapsed) -> None:
    if m_listAnimSyncUnit.empty():
        m_bFinish = True
        return

    m_fExceptTime += fElapsed
    if m_fExceptTime >= m_fLifeTime:
        it: "ListAnimSyncUnit.iterator" = None
        for it in range(m_listAnimSyncUnit.begin(), m_listAnimSyncUnit.end()):
            NTL_DELETE( *it )

        m_listAnimSyncUnit.clear()

        m_bFinish = True

def SetSerialId(self, hSerialId) -> None:
    m_hSerialId = hSerialId


def SetServerSyncUnit(self, iCurrValue, iMaxValue) -> None:
    m_pServerSyncUnit = NTL_NEW CNtlSobStatusAnimSyncUnit
    m_pServerSyncUnit.SetUIntHandle(m_hSyncStatus)
    m_pServerSyncUnit.SetValue(iCurrValue, iMaxValue)


def SetSyncHandle(self, hSyncStatus) -> None:
    m_hSyncStatus = hSyncStatus

def GetSyncHandle(self) -> "SYNCEVENT_HANDLE":
    return m_hSyncStatus


def AddAnimSyncUnit(self, iCurrValue) -> "SYNCEVENT_HANDLE":
    hUnit = 0

    hUnit += 1

    pAnimSyncUnit = NTL_NEW CNtlSobStatusAnimSyncUnit
    pAnimSyncUnit.SetUIntHandle(hUnit)
    pAnimSyncUnit.SetValue(iCurrValue, 0)

    m_listAnimSyncUnit.push_back(pAnimSyncUnit)

    return hUnit

def PopAnimSyncUnit(self) -> None:
    if m_listAnimSyncUnit.empty():
        m_bFinish = True
        return

    it = m_listAnimSyncUnit.begin()
    pSyncUnit = (*it)

    # 여기에서 보낸다.
    # Event를 보낸다.
    pSobObj = GetNtlSobManager().GetSobObject(m_hSerialId)
    if pSobObj:
        RwInt32 iCurrValue, iMaxValue
        pSyncUnit.GetValue(iCurrValue, iMaxValue)
        Logic_SetLpPlusMinus(pSobObj, iCurrValue)

    NTL_DELETE( *it )

    m_listAnimSyncUnit.erase(it)

    if m_listAnimSyncUnit.empty():
        m_bFinish = True

    m_fExceptTime = 0.0

def PopAnimSyncUnitAll(self) -> None:
    while not IsFinish():
        PopAnimSyncUnit()

def SetAnimSyncUnitLifeTime(self, fLifeTime) -> None:
    m_fLifeTime = fLifeTime

def ProcFinialServerSyncUnit(self) -> None:
    if m_pServerSyncUnit:
        pSobObj = GetNtlSobManager().GetSobObject(m_hSerialId)
        if pSobObj:
            RwInt32 iCurrValue, iMaxValue
            m_pServerSyncUnit.GetValue(iCurrValue, iMaxValue)
            Logic_SetLp(pSobObj, iCurrValue, iMaxValue)


def IsFinish(self) -> "RwBool":
    return m_bFinish


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_hSerialId = INVALID_SERIAL_ID
        m_bFinish = False


def __del__(self):
    it: "ListAnimSync.iterator" = None
    for it in range(m_listAnimSync.begin(), m_listAnimSync.end()):
        NTL_DELETE( *it )

    m_listAnimSync.clear()


def Update(self, fElapsed) -> None:
    bFinialServerSync = False
    if m_listAnimSync.size() == 1:
        bFinialServerSync = True

    pAnimSync: "CNtlSobStatusAnimSync" = None
    it: "ListAnimSync.iterator" = None
    while True:  # was: for(it = m_listAnimSync.begin(); it != m_listAnimSync.end();)  TODO(snake): figure out what this loop does
        pAnimSync = (*it)
        pAnimSync.Update(fElapsed)
        if pAnimSync.IsFinish():
            # 서버 동기 처리를 한다.
            if bFinialServerSync:
                pAnimSync.ProcFinialServerSyncUnit()

            NTL_DELETE( pAnimSync )

            it = m_listAnimSync.erase(it)
        else:
            it += 1

    if m_listAnimSync.empty():
        m_bFinish = True

def FindAnimSync(self, hSyncStatus) -> "CNtlSobStatusAnimSync":
    pAnimSync: "CNtlSobStatusAnimSync" = None
    it: "ListAnimSync.iterator" = None
    for it in range(m_listAnimSync.begin(), m_listAnimSync.end()):
        pAnimSync = (*it)
        if pAnimSync.GetSyncHandle() == hSyncStatus:
            return pAnimSync

    return None

def SetSerialId(self, hSerialId) -> None:
    m_hSerialId = hSerialId

def SetFinialServerSyncUnit(self, hSyncStatus, iCurrValue, iMaxValue) -> None:
    pAnimSync = FindAnimSync(hSyncStatus)
    if pAnimSync == None:
        pAnimSync = NTL_NEW CNtlSobStatusAnimSync
        pAnimSync.SetSerialId(m_hSerialId)

        m_listAnimSync.push_back(pAnimSync)

    pAnimSync.SetServerSyncUnit(iCurrValue, iMaxValue)

def AddAnimSyncUnit(self, hSyncStatus, iValue) -> "SERIAL_HANDLE":
    pAnimSync = FindAnimSync(hSyncStatus)
    if pAnimSync == None:
        pAnimSync = NTL_NEW CNtlSobStatusAnimSync
        pAnimSync.SetSyncHandle(hSyncStatus)
        pAnimSync.SetSerialId(m_hSerialId)

        m_listAnimSync.push_back(pAnimSync)

    return pAnimSync.AddAnimSyncUnit(iValue)

def PopAnimSyncUnit(self, hSyncStatus) -> None:
    pAnimSync: "CNtlSobStatusAnimSync" = None
    it: "ListAnimSync.iterator" = None

    bFinialServerSync = False
    if m_listAnimSync.size() == 1:
        bFinialServerSync = True

    while True:  # was: for(it = m_listAnimSync.begin(); it != m_listAnimSync.end();)  TODO(snake): figure out what this loop does
        pAnimSync = (*it)
        if pAnimSync.GetSyncHandle() == hSyncStatus:
            pAnimSync.PopAnimSyncUnit()
            if pAnimSync.IsFinish():
                # 서버 동기 처리를 한다.
                if bFinialServerSync:
                    pAnimSync.ProcFinialServerSyncUnit()

                NTL_DELETE( pAnimSync )

                it = m_listAnimSync.erase(it)
            else:
                it += 1
        else:
            it += 1

    if m_listAnimSync.empty():
        m_bFinish = True

def PopAnimSyncUnitAll(self, hSyncStatus) -> None:
    pAnimSync: "CNtlSobStatusAnimSync" = None
    it: "ListAnimSync.iterator" = None

    bFinialServerSync = False
    if m_listAnimSync.size() == 1:
        bFinialServerSync = True

    while True:  # was: for(it = m_listAnimSync.begin(); it != m_listAnimSync.end();)  TODO(snake): figure out what this loop does
        pAnimSync = (*it)
        if pAnimSync.GetSyncHandle() == hSyncStatus:
            pAnimSync.PopAnimSyncUnitAll()
            if pAnimSync.IsFinish():
                # 서버 동기 처리를 한다.
                if bFinialServerSync:
                    pAnimSync.ProcFinialServerSyncUnit()

                NTL_DELETE( pAnimSync )

                it = m_listAnimSync.erase(it)
            else:
                it += 1
        else:
            it += 1

    if m_listAnimSync.empty():
        m_bFinish = True

def SetAnimSyncUnitLifeTime(self, hSyncStatus, fLifeTime) -> None:
    pAnimSync = FindAnimSync(hSyncStatus)
    if pAnimSync:
        pAnimSync.SetAnimSyncUnitLifeTime(fLifeTime)

def IsFinish(self) -> "RwBool":
    return m_bFinish



#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////
def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    it: "MapAnimSync.iterator" = None
    for it in range(m_mapLPAnimSync.begin(), m_mapLPAnimSync.end()):
        NTL_DELETE( (*it).second )

    m_mapLPAnimSync.clear()

def Update(self, fElasped) -> None:
    it: "MapAnimSync.iterator" = None
    pContainer: "CNtlSobStatusAnimSyncContainer" = None

    while True:  # was: for(it = m_mapLPAnimSync.begin(); it != m_mapLPAnimSync.end();)  TODO(snake): figure out what this loop does
        pContainer = (*it).second
        pContainer.Update(fElasped)
        if pContainer.IsFinish():
            NTL_DELETE( (*it).second )

            it = m_mapLPAnimSync.erase(it)
        else:
            it += 1

def SetFinialServerSyncUnit(self, hSerialId, hSyncStatus, iCurrValue, iMaxValue) -> None:
    if not IsActive():
        return

    if not IsExistTarget(hSerialId):
        return

    pContainer = None
    it = m_mapLPAnimSync.find(hSerialId)
    if it == m_mapLPAnimSync.end():
        pContainer = NTL_NEW CNtlSobStatusAnimSyncContainer
        pContainer.SetSerialId(hSerialId)
        m_mapLPAnimSync[hSerialId] = pContainer
    else:
        pContainer = (*it).second

    pContainer.SetFinialServerSyncUnit(hSyncStatus, iCurrValue, iMaxValue)

def AddLPAnimSyncUnit(self, hSerialId, hSyncStatus, iValue) -> "SERIAL_HANDLE":
    if not IsActive():
        return INVALID_SERIAL_ID

    if not IsExistTarget(hSerialId):
        return INVALID_SERIAL_ID

    pContainer = None
    it = m_mapLPAnimSync.find(hSerialId)
    if it != m_mapLPAnimSync.end():
        pContainer = (*it).second
    else:
        pContainer = NTL_NEW CNtlSobStatusAnimSyncContainer
        pContainer.SetSerialId(hSerialId)
        m_mapLPAnimSync[hSerialId] = pContainer

    return pContainer.AddAnimSyncUnit(hSyncStatus, iValue)

def PopLPAnimSyncUnit(self, hSerialId, hSyncStatus) -> None:
    if not IsActive():
        return

    if not IsExistTarget(hSerialId):
        return

    pContainer = None
    it = m_mapLPAnimSync.find(hSerialId)
    if it == m_mapLPAnimSync.end():
        return

    pContainer = (*it).second
    pContainer.PopAnimSyncUnit(hSyncStatus)

    if pContainer.IsFinish():
        NTL_DELETE( pContainer )
        m_mapLPAnimSync.erase(hSerialId)

def PopLPAnimSyncUnitAll(self, hSerialId, hSyncStatus) -> None:
    if not IsActive():
        return

    if not IsExistTarget(hSerialId):
        return

    pContainer = None
    it = m_mapLPAnimSync.find(hSerialId)
    if it == m_mapLPAnimSync.end():
        return

    pContainer = (*it).second
    pContainer.PopAnimSyncUnitAll(hSyncStatus)

    if pContainer.IsFinish():
        NTL_DELETE( pContainer )

        m_mapLPAnimSync.erase(hSerialId)

def SetLPAnimSyncUnitLifeTime(self, hSerialId, hSyncStatus, fLifeTime) -> None:
    if not IsActive():
        return

    if not IsExistTarget(hSerialId):
        return

    pContainer = None
    it = m_mapLPAnimSync.find(hSerialId)
    if it == m_mapLPAnimSync.end():
        return

    pContainer = (*it).second
    pContainer.SetAnimSyncUnitLifeTime(hSyncStatus, fLifeTime)

def RemoveLPAnimSyncContainer(self, hSerialId) -> None:
    if not IsActive():
        return

    it = m_mapLPAnimSync.find(hSerialId)
    if it != m_mapLPAnimSync.end():
        NTL_DELETE( (*it).second )

        m_mapLPAnimSync.erase(it)

def IsActive(self) -> "RwBool":
    return g_bActiveAnimSync


def IsExistTarget(self, hSerialId) -> "RwBool":
    it: "ListAnimSyncTarget.iterator" = None
    for it in range(m_listAnimSyncTarget.begin(), m_listAnimSyncTarget.end()):
        if (*it) == hSerialId:
            return True

    return False

def AddAnimSyncTarget(self, hSerialId) -> None:
    if not IsActive():
        return

    if IsExistTarget(hSerialId):
        return

    m_listAnimSyncTarget.push_back(hSerialId)

def RemoveAnimSyncTarget(self, hSerialId) -> None:
    if not IsActive():
        return

    it: "ListAnimSyncTarget.iterator" = None
    while True:  # was: for(it = m_listAnimSyncTarget.begin(); it != m_listAnimSyncTarget.end();)  TODO(snake): figure out what this loop does
        if (*it) == hSerialId:
            RemoveLPAnimSyncContainer(hSerialId)
            it = m_listAnimSyncTarget.erase(it)
        else:
            it += 1
