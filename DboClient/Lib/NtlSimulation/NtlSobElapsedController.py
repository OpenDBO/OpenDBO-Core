# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobElapsedController.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobElapsedController.cpp` (343 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobElapsedController import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simulation
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_hSerialId = INVALID_SERIAL_ID
        m_fCurrTime = 0.0
        m_fLifeTime = 0.0
        m_fWeightValue = 1.0

        m_bFinish = False


def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self, hSerialId, fLifeTime, fWeightValue) -> None:
    m_hSerialId = hSerialId
    m_fLifeTime = fLifeTime
    m_fWeightValue = fWeightValue

    pSobObj = GetNtlSobManager().GetSobObject(hSerialId)
    if pSobObj:
        fSobWeightValue = pSobObj.GetWeightElapsedTime()
        pSobObj.SetWeightElapsedTime(fSobWeightValue*fWeightValue)

def Update(self, fElapsed) -> None:
    m_fCurrTime += fElapsed

    if m_fCurrTime >= m_fLifeTime:
        m_bFinish = True

def Exit(self) -> None:
    pSobObj = GetNtlSobManager().GetSobObject(m_hSerialId)
    fSobWeightValue = pSobObj.GetWeightElapsedTime()
    pSobObj.SetWeightElapsedTime(fSobWeightValue/m_fWeightValue)

def IsFinish(self) -> "RwBool":
    return m_bFinish

#////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    NTL_ASSERT(m_mmapController.size() <= 0, "CNtlSobElapsedControlManager::~CNtlSobElapsedControlManager")

def GetInstance(self) -> "CNtlSobElapsedControlManager":
    Instance: "CNtlSobElapsedControlManager" = None
    return &Instance


def Reset(self) -> None:
    reserit: "ListReserved.iterator" = None
    for reserit in range(m_listReserved.begin(), m_listReserved.end()):
        # 아래의 delete pController를 NTL_DELETE로 바꾸지 말아 주세요. Memory Pool을 사용합니다.
        # by Jang HyungSuk

        del (*reserit).pController

    m_listReserved.clear()


    it: "MultiMapController.iterator" = None
    while not m_mmapController.empty():
        it = m_mmapController.begin()
        DeleteController((*it).second)

    m_mmapController.clear()

def AddController(self, pController, pSobObj, fLifeTime, fWeightValue) -> None:
    hSerialId = pSobObj.GetSerialID()

    it = m_mmapController.find(hSerialId)
    if it == m_mmapController.end():
        pSobObj.EnableWeightElapsedTime(True)

    pController.Enter(hSerialId, fLifeTime, fWeightValue)

    m_mmapController.insert(MultiMapController.value_type(hSerialId, pController))

    pSobObj.GetSobProxy().CreateElapsedController(fLifeTime, fWeightValue)

def CreateController(self, pSobObj, fLifeTime, fWeightValue, fDelayTime) -> "CNtlSobElapsedController":
    # 아래의 new CNtlSobElapsedController 에서 new를 NTL_NEW로 바꾸지 말아 주세요. memory pool 사용합니다.
    # by Jang HyungSuk

    pController = CNtlSobElapsedController

    if fDelayTime >= 0.000001:
        sElapsedDelay: "SSobElapsedDelay" = None
        sElapsedDelay.pSobObj = pSobObj
        sElapsedDelay.fLifeTime = fLifeTime
        sElapsedDelay.fWeightValue = fWeightValue
        sElapsedDelay.fDelayTime = fDelayTime
        sElapsedDelay.fCurrTime = 0.0
        sElapsedDelay.pController = pController

        m_listReserved.push_back(sElapsedDelay)

        return pController

    AddController(pController, pSobObj, fLifeTime, fWeightValue)

    return pController

def CreateController(self, pSobObj, pReferSobObj) -> None:
    referit = m_mmapController.find(pReferSobObj.GetSerialID())
    if referit == m_mmapController.end():
        return

    hSerialId = pSobObj.GetSerialID()

    it = m_mmapController.find(hSerialId)
    if it == m_mmapController.end():
        pSobObj.EnableWeightElapsedTime(True)

    RwReal fLifeTime, fWeightValue
    fSumLifeTime = 0.0, fSumWeightValue = 0.0
    iCount = m_mmapController.count(pReferSobObj.GetSerialID())
    while True:  # was: for(RwInt32 i = 0; i < iCount; ++i, ++referit)  TODO(snake): figure out what this loop does
        pController = (*referit).second

        # 아래의 new CNtlSobElapsedController 에서 new를 NTL_NEW로 바꾸지 말아 주세요. memory pool 사용합니다.
        # by Jang HyungSuk

        pCopyController = CNtlSobElapsedController
        fLifeTime = pController.m_fLifeTime - pController.m_fCurrTime
        if fLifeTime <= 0.0:
            fLifeTime = 0.0

        pCopyController.Enter(hSerialId, fLifeTime, pController.m_fWeightValue)

        m_mmapController.insert(MultiMapController.value_type(hSerialId, pCopyController))

        fSumLifeTime += fLifeTime
        fSumWeightValue += pController.m_fWeightValue

    fLifeTime = fSumLifeTime/iCount
    fWeightValue = fSumWeightValue/iCount

    pSobObj.GetSobProxy().CreateElapsedController(fLifeTime, fWeightValue)


def DeleteController(self, pController) -> None:
    #-----------------------------------------------------------------------
    # reserved find
    reserit: "ListReserved.iterator" = None
    for reserit in range(m_listReserved.begin(), m_listReserved.end()):
        if (*reserit).pController == pController:
            # 아래의 delete pController를 NTL_DELETE로 바꾸지 말아 주세요. Memory Pool을 사용합니다.
            # by Jang HyungSuk
            del pController
            m_listReserved.erase(reserit)
            return

    #-----------------------------------------------------------------------
    # controller
    hSerialId = pController.GetSeiralID()

    it = m_mmapController.find(hSerialId)
    if it == m_mmapController.end():
        return

    pController.Exit()

    # 아래의 delete pController를 NTL_DELETE로 바꾸지 말아 주세요. Memory Pool을 사용합니다.
    # by Jang HyungSuk

    del pController

    iCount = m_mmapController.count(hSerialId)
    for i in range(0, iCount):
        if (*it).second == pController:
            it = m_mmapController.erase(it)
            break
        else:
            it += 1

    it = m_mmapController.find(hSerialId)
    if it == m_mmapController.end():
        pSobObj = GetNtlSobManager().GetSobObject(hSerialId)
        pSobObj.EnableWeightElapsedTime(False)
        pSobObj.SetWeightElapsedTime(1.0)
        pSobObj.GetSobProxy().DeleteElapsedController()

def UpdateReserved(self, fElapsed) -> None:
    it: "ListReserved.iterator" = None
    while True:  # was: for(it = m_listReserved.begin(); it != m_listReserved.end();)  TODO(snake): figure out what this loop does
        (*it).fCurrTime += fElapsed
        if (*it).fCurrTime >= (*it).fDelayTime:
            AddController( (*it).pController, (*it).pSobObj, (*it).fLifeTime, (*it).fWeightValue )
            it = m_listReserved.erase(it)
        else:
            it += 1

def UpdateController(self, fElapsed) -> None:
    pController: "CNtlSobElapsedController" = None
    pSobObj: "CNtlSob" = None

    MultiMapController.iterator it, currit
    while True:  # was: for(it = m_mmapController.begin(); it != m_mmapController.end();)  TODO(snake): figure out what this loop does
        pController = (*it).second
        pSobObj = GetNtlSobManager().GetSobObject(pController.GetSeiralID())
        if pSobObj == None:
            # 아래의 delete pController를 NTL_DELETE로 바꾸지 말아 주세요. Memory Pool을 사용합니다.
            # by Jang HyungSuk

            del pController

            it = m_mmapController.erase(it)
        else:
            pController.Update(fElapsed*pSobObj.GetWeightElapsedTime())
            if pController.IsFinish():
                pController.Exit()

                # 아래의 delete pController를 NTL_DELETE로 바꾸지 말아 주세요. Memory Pool을 사용합니다.
                # by Jang HyungSuk

                del pController

                it = m_mmapController.erase(it)

                currit = m_mmapController.find(pSobObj.GetSerialID())
                if currit == m_mmapController.end():
                    pSobObj.EnableWeightElapsedTime(False)
                    pSobObj.SetWeightElapsedTime(1.0)
                    pSobObj.GetSobProxy().DeleteElapsedController()
            else:
                it += 1

def Update(self, fElapsed) -> None:
    UpdateReserved(fElapsed)
    UpdateController(fElapsed)


def GetControlFactor(self, pSobObj, fLifeTime, fWeightValue) -> "RwBool":
    referit = m_mmapController.find(pSobObj.GetSerialID())
    if referit == m_mmapController.end():
        return False

    fSumLifeTime = 0.0, fSumWeightValue = 0.0

    iCount = m_mmapController.count(pSobObj.GetSerialID())

    while True:  # was: for(RwInt32 i = 0; i < iCount; ++i, ++referit)  TODO(snake): figure out what this loop does
        pController = (*referit).second

        fLifeTime = pController.m_fLifeTime - pController.m_fCurrTime
        if fLifeTime <= 0.0:
            fLifeTime = 0.0

        fSumLifeTime += fLifeTime
        fSumWeightValue += pController.m_fWeightValue

    fLifeTime = fSumLifeTime/iCount
    fWeightValue = fSumWeightValue/iCount

    return True
