# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLAtomicSorter.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLAtomicSorter.cpp` (501 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLAtomicSorter import *  # noqa: F403 (it is fine)
from NtlDepthAtmosphere import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlAtomic import *  # noqa: F403 (it is fine)
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from ntlworldplugin import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlProfiler import *  # noqa: F403 (it is fine)


def SortedAtomicRender(pAtomic) -> None:
    def NTL_SPROFILE(arg0):

        uiRenderFlags = RpNtlAtomicGetFlag( pAtomic )
    pEntity = RpNtlAtomicGetData(pAtomic)

    if uiRenderFlags & NTL_ALPHATEST:
        BeginNtlAotmicAlphaTestState()
    if uiRenderFlags & NTL_TWOSIDE:
        BeginNtlAtomicTwoSideState()

    if uiRenderFlags & NTL_ALPHA:
        UpdateAlphaState(True)

    pAtomic.renderCallBack( pAtomic )

    if uiRenderFlags & NTL_ALPHA:
        UpdateAlphaState(False)

    if uiRenderFlags & NTL_TWOSIDE:
        EndNtlAtomicTwoSideState()
    if uiRenderFlags & NTL_ALPHATEST:
        EndNtlAtomicAlphaTestState()

    def NTL_EPROFILE():
        pass  # TODO(snake): port the rest of this

    def DepthSortFunc(a, b) -> "int":
        ptrA = (const CNtlPLAtomicSorter.SSortData**)(a)
        ptrB = (const CNtlPLAtomicSorter.SSortData**)(b)

        fDepthA = (*ptrA).fDepth
        fDepthB = (*ptrB).fDepth

        if fDepthA > fDepthB:
            return -1
        elif fDepthA == fDepthB:
            return 0
        else:
            return 1

def __init__(self):
    m_uiNumItems = 0
    m_pSortData = None
    m_pSortList = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, uiSizeSortList) -> None:
    if m_pSortList == None:
        m_uiGrowSize = uiSizeSortList
        m_uiSizeSortList = uiSizeSortList
        m_pSortData = SSortData(RwMalloc(len(SSortData) * m_uiSizeSortList, rwMEMHINTDUR_GLOBAL))
        m_pSortList = SSortData(RwMalloc(len(SSortData*) * m_uiSizeSortList, rwMEMHINTDUR_GLOBAL))

def Destroy(self) -> None:
    if m_pSortData:
        RwFree(m_pSortData)

    if m_pSortList:
        RwFree(m_pSortList)

def Reset(self) -> None:
    m_uiNumItems = 0

def PreSort(self) -> None:
    if m_uiNumItems >= m_uiSizeSortList:
        m_uiSizeSortList += m_uiGrowSize

        pTempSortData = SSortData(RwMalloc(len(SSortData) * m_uiSizeSortList, rwMEMHINTDUR_GLOBAL))
        memcpy(pTempSortData, m_pSortData, len(SSortData)*m_uiNumItems)

        RwFree(m_pSortData)
        RwFree(m_pSortList)

        m_pSortData = pTempSortData

        m_pSortList = SSortData(RwMalloc(len(SSortData*) * m_uiSizeSortList, rwMEMHINTDUR_GLOBAL))

        for i in range(0, m_uiNumItems):
            m_pSortList[i] = m_pSortData[i]

def DepthSort(self) -> None:
    qsort(m_pSortList, m_uiNumItems, len(SSortData**), DepthSortFunc)

def Push(self, eType, pRenderEntity, fDepth) -> None:
    PreSort()

    m_pSortList[m_uiNumItems] = m_pSortData[m_uiNumItems]
    m_pSortList[m_uiNumItems].eSortType = eType
    m_pSortList[m_uiNumItems].pRenderEntity = pRenderEntity
    m_pSortList[m_uiNumItems].fDepth = fDepth

    m_uiNumItems += 1

def GetSortNum(self) -> "RwUInt32":
    return m_uiNumItems

def GetSortList(self) -> "CNtlPLAtomicSorter.SSortData":
    return m_pSortList

#////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////
#

CNtlPLAtomicSorterContainter* CNtlPLAtomicSorterContainter.m_pInstance = None

def __init__(self):
    NTL_ASSERTE(m_pInstance == None)

    m_pInstance = self

    m_pWaterInAlphaSorter = None
    m_pWaterSorter = None
    m_pWaterWaveSorter = None
    m_pWaterOutAlphaSorter = None


def __del__(self):
    Destroy()

    m_pInstance = None

def GetInstance(self) -> "CNtlPLAtomicSorterContainter":
    return m_pInstance

def Crete(self) -> "RwBool":
    NTL_FUNCTION("CNtlPLAtomicSorterContainter::Crete")

    CreatSorter()

    NTL_RETURN(True)

def Destroy(self) -> None:
    if m_pWaterInAlphaSorter:
        m_pWaterInAlphaSorter.Destroy()
        NTL_DELETE(m_pWaterInAlphaSorter)
        m_pWaterInAlphaSorter = None

    if m_pWaterSorter:
        m_pWaterSorter.Destroy()
        NTL_DELETE(m_pWaterSorter)
        m_pWaterSorter = None

    if m_pWaterWaveSorter:
        m_pWaterWaveSorter.Destroy()
        NTL_DELETE(m_pWaterWaveSorter)
        m_pWaterWaveSorter = None

    if m_pWaterOutAlphaSorter:
        m_pWaterOutAlphaSorter.Destroy()
        NTL_DELETE(m_pWaterOutAlphaSorter)
        m_pWaterOutAlphaSorter = None

def Reset(self) -> None:
    NTL_SPROFILE("CNtlPLAtomicSorterContainter::Reset")

    if m_pWaterInAlphaSorter:
        m_pWaterInAlphaSorter.Reset()

    if m_pWaterSorter:
        m_pWaterSorter.Reset()

    if m_pWaterWaveSorter:
        m_pWaterWaveSorter.Reset()

    if m_pWaterOutAlphaSorter:
        m_pWaterOutAlphaSorter.Reset()

    def NTL_EPROFILE():
        pass  # TODO(snake): port the rest of this

    def CreatSorter(self) -> None:
        NTL_FUNCTION("CNtlPLAtomicSorterContainter::CreatSorter")

        if None == m_pWaterInAlphaSorter:
            m_pWaterInAlphaSorter = NTL_NEW CNtlPLAtomicSorter
            m_pWaterInAlphaSorter.Create(100)

        if None == m_pWaterSorter:
            m_pWaterSorter = NTL_NEW CNtlPLAtomicSorter
            m_pWaterSorter.Create(20)

        if None == m_pWaterWaveSorter:
            m_pWaterWaveSorter = NTL_NEW CNtlPLAtomicSorter
            m_pWaterWaveSorter.Create(50)

        if None == m_pWaterOutAlphaSorter:
            m_pWaterOutAlphaSorter = NTL_NEW CNtlPLAtomicSorter
            m_pWaterOutAlphaSorter.Create(100)

        NTL_RETURNVOID()

def DestroySorter(self) -> None:
    NTL_FUNCTION("CNtlPLAtomicSorterContainter::DestroySorter")

    if m_pWaterInAlphaSorter:
        m_pWaterInAlphaSorter.Destroy()
        NTL_DELETE(m_pWaterInAlphaSorter)
        m_pWaterInAlphaSorter = None

    if m_pWaterSorter:
        m_pWaterSorter.Destroy()
        NTL_DELETE(m_pWaterSorter)
        m_pWaterSorter = None

    if m_pWaterWaveSorter:
        m_pWaterWaveSorter.Destroy()
        NTL_DELETE(m_pWaterWaveSorter)
        m_pWaterWaveSorter = None

    if m_pWaterOutAlphaSorter:
        m_pWaterOutAlphaSorter.Destroy()
        NTL_DELETE(m_pWaterOutAlphaSorter)
        m_pWaterOutAlphaSorter = None

    NTL_RETURNVOID()


def Push(self, eType, pRenderEntity, fDepth) -> None:
    if eType == PLSORT_ATOMIC:
        fDist = 0.0
        fWaterHeight = 0.0
        pPLEntity = CNtlPLEntity(RpNtlAtomicGetData(pRenderEntity))

        if pPLEntity and pPLEntity.GetClassType() == PLENTITY_OBJECT and CNtlPLObject(pPLEntity).GetProperty().IsSortByPos():
            vPos = pPLEntity.GetPosition()

            fDist = vPos.y
            fWaterHeight = GetSceneManager().GetWorldWaterHeight(vPos)
        else:
            atomicBoundingSphere = RpAtomicGetWorldBoundingSphere(pRenderEntity)

            fDist = atomicBoundingSphere.center.y + atomicBoundingSphere.radius + 0.1
            fWaterHeight = GetSceneManager().GetWorldWaterHeight(atomicBoundingSphere.center)

        if fWaterHeight > fDist:
            m_pWaterInAlphaSorter.Push(eType, pRenderEntity, fDepth)
        else:
            m_pWaterOutAlphaSorter.Push(eType, pRenderEntity, fDepth)
    elif eType == PLSORT_WATER:
        m_pWaterSorter.Push(eType, pRenderEntity, fDepth)
    elif eType == PLSORT_ENTITY:
        pPLEntity = (pRenderEntity)

        if pPLEntity.GetClassType() == PLENTITY_SHORELINE:
            m_pWaterWaveSorter.Push(eType, pRenderEntity, fDepth)
        if pPLEntity.GetClassType() == PLENTITY_WEATHER:
            m_pWaterOutAlphaSorter.Push(eType, pRenderEntity, RwRealMINVAL)
        else:
            # 			const RwSphere *pSphere = pPLEntity->GetBoundingSphere();
            # 			if(pSphere)
            # 			{
            # 			}
            # 			else
            # 			{
            vPos = pPLEntity.GetPosition()

            # water height 빠르게 구하는 방식을 써야 한다.
            fWaterHeight = GetSceneManager().GetWorldWaterHeight(vPos)

            if fWaterHeight > vPos.y:
                m_pWaterInAlphaSorter.Push(eType, pRenderEntity, fDepth)
            else:
                m_pWaterOutAlphaSorter.Push(eType, pRenderEntity, fDepth)
            #			}

def Push(self, eType, pRenderEntity, pCameraPos) -> None:
    if eType == PLSORT_ENTITY:
        pPLEntity = pRenderEntity
        RwV3d vPos, temp
        vPos = pPLEntity.GetPosition()

        RwV3dSubMacro(temp, vPos, pCameraPos)
        fDepth = RwV3dDotProduct(temp, temp)

        Push(eType, pRenderEntity, fDepth)
    elif eType == PLSORT_WATER:
        Push(eType, pRenderEntity, 0.0)
    elif eType == PLSORT_ATOMIC:
        RwV3d atomicPos, temp

        atomicBSphere = RpAtomicGetBoundingSphere(pRenderEntity)
        RwV3dTransformPoints(atomicPos, atomicBSphere.center, 1, RwFrameGetLTM(RpAtomicGetFrame(pRenderEntity)))

        RwV3dSubMacro(temp, atomicPos, pCameraPos)
        fDepth = RwV3dDotProduct(temp, temp)

        Push(eType, pRenderEntity, fDepth)


def DepthSort(self) -> None:
    def NTL_SPROFILE(DepthSort):

        if m_pWaterInAlphaSorter:
            m_pWaterInAlphaSorter.DepthSort()

    if m_pWaterSorter:
        m_pWaterSorter.DepthSort()

    if m_pWaterWaveSorter:
        m_pWaterWaveSorter.DepthSort()

    if m_pWaterOutAlphaSorter:
        m_pWaterOutAlphaSorter.DepthSort()

    def NTL_EPROFILE():
        pass  # TODO(snake): port the rest of this

    def Render(self) -> None:
        def NTL_SPROFILE(Render):

            i: "RwUInt32" = None
        uiSortNum: "RwUInt32" = None
        pSortList: "CNtlPLAtomicSorter.SSortData" = None
        eSortType: "EPlSortType" = None

        # water before
        uiSortNum = m_pWaterInAlphaSorter.GetSortNum()
        pSortList = m_pWaterInAlphaSorter.GetSortList()
        for i in range(0, uiSortNum):
            eSortType = pSortList[i].eSortType
            if eSortType == PLSORT_ATOMIC:
                SortedAtomicRender( pSortList[i].pRenderEntity )
            else:
                pPLEntity = pSortList[i].pRenderEntity
                uiRenderLayer = pPLEntity.GetLayer()
                BeginRenderGroupLayer(uiRenderLayer)
                pPLEntity.Render()
                EndRenderGroupLayer(uiRenderLayer)

        # water
        uiSortNum = m_pWaterSorter.GetSortNum()
        pSortList = m_pWaterSorter.GetSortList()
        SetWaterRenderStateBegin(dGET_WORLD_PARAM().ClrDayAndNight)
        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
        for i in range(0, uiSortNum):
            RpNtlWorldSectorWaterRender( pSortList[i].pRenderEntity )
        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
        RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
        RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)
        SetWaterRenderStateEnd()

        pPLEntity = None
        uiRenderLayer: "RwUInt32" = None

        # water wave

        uiSortNum = m_pWaterWaveSorter.GetSortNum()
        pSortList = m_pWaterWaveSorter.GetSortList()
        for i in range(0, uiSortNum):
            eSortType = pSortList[i].eSortType
            if eSortType == PLSORT_ATOMIC:
                SortedAtomicRender( pSortList[i].pRenderEntity )
            else:
                pPLEntity = pSortList[i].pRenderEntity
                uiRenderLayer = pPLEntity.GetLayer()
                BeginRenderGroupLayer(uiRenderLayer)
                pPLEntity.Render()
                EndRenderGroupLayer(uiRenderLayer)

        # Depth atmosphere over the opaque world, before the water and the sorted transparent
        # objects, effects, names and weather (those keep only the fixed-function fog).
        NtlDepthAtmosphere.Apply()

        # water after
        uiSortNum = m_pWaterOutAlphaSorter.GetSortNum()
        pSortList = m_pWaterOutAlphaSorter.GetSortList()
        for i in range(0, uiSortNum):
            eSortType = pSortList[i].eSortType
            if eSortType == PLSORT_ATOMIC:
                SortedAtomicRender( pSortList[i].pRenderEntity )
            else:
                pPLEntity = pSortList[i].pRenderEntity
                uiRenderLayer = pPLEntity.GetLayer()
                BeginRenderGroupLayer(uiRenderLayer)
                pPLEntity.Render()
                EndRenderGroupLayer(uiRenderLayer)

        def NTL_EPROFILE():
            pass  # TODO(snake): port the rest of this
