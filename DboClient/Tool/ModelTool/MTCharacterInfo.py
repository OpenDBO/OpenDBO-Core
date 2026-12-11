# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/MTCharacterInfo.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool/MTCharacterInfo.cpp` (275 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlText import *  # noqa: F403 (it is fine)
from NtlAtomic import *  # noqa: F403 (it is fine)
from MTCharacterInfo import *  # noqa: F403 (it is fine)

int MTCharacterInfo.m_nTotalVertices = 0
int MTCharacterInfo.m_nTotalTriangels = 0
RpAtomic* MTCharacterInfo.m_pTempAtomic = None

def __init__(self):
    m_fClumpWidth = 0.0
    m_fClumpHeight = 0.0
    m_pTempAtomic = None

def __del__(self):
    Destroy()

#////////////////////////////////////////////////////////////////////////
# CallBack 함수 설정
#////////////////////////////////////////////////////////////////////////
def GetClumpAllAtomics(self, pAtomic, pData) -> "RpAtomic":
    pTable = pData

    count = RpGeometryGetUserDataArrayCount(RpAtomicGetGeometry(pAtomic))
    pUserData = RpGeometryGetUserDataArray(RpAtomicGetGeometry(pAtomic), 0)
    chBuffer = RpUserDataArrayGetString(pUserData, 0)

    if count > 1:
        (*pTable)[chBuffer] = pAtomic

    # 화면에 표시될 정보들을 설정한다.
    pGeom = RpAtomicGetGeometry(pAtomic)
    if pGeom:
        m_nTotalTriangels += RpGeometryGetNumTriangles(pGeom)
        m_nTotalVertices += RpGeometryGetNumVertices(pGeom)



    return pAtomic

def GetChildFrame(self, pFrame, pData) -> "RwFrame":
    pTable = pData

    pUserData = RwFrameGetUserDataArray(pFrame, 0)
    if pUserData != None:
        chBuffer = RpUserDataArrayGetString(pUserData, 0)
        if chBuffer != None:
            (*pTable)[chBuffer] = pFrame
        RwFrameForAllChildren(pFrame, GetChildFrame, pData)

    return pFrame

def GetAllMaterials(self, material, pData) -> "RpMaterial":
    pThisCharInfo = pData

    pUserData = RpMaterialGetUserDataArray(material, 0)

    if pUserData != None:
        chBuffer = RpUserDataArrayGetString(pUserData, 0)
        if chBuffer != None:
            pThisCharInfo.m_mapMaterialtable[chBuffer] = material

            # Material - Atomic Map을 만든다.
            pThisCharInfo.m_mapMaterialAtomicTable[material] = m_pTempAtomic
    return material
#////////////////////////////////////////////////////////////////////////


#
# clump의 정보 테이블을 생성한다.
# \param pClump 정보를 생성할 clump
# return 성공 유무
def Create(self, pClump) -> "RwBool":
    NTL_PRE(pClump)

    m_pTargetClump = pClump

    SetClumpInfo()  # Clump 내부 정보 생성

    #CreateHierarchy();  // Hierarchy 정보 생성

    return True

def Destroy(self) -> None:
    m_mapFrameTable.clear()
    m_mapMaterialtable.clear()
    m_mapAtomicTable.clear()
    m_mapMaterialAtomicTable.clear()

def SetClumpInfo(self) -> None:
    NTL_PRE(m_pTargetClump)

    m_nTotalTriangels = 0
    m_nTotalVertices = 0

    # 모든 Atomic을 맵에 담는다.
    RpClumpForAllAtomics(m_pTargetClump, GetClumpAllAtomics, m_mapAtomicTable)
    # 모든 Frame을 맵에 답는다.
    RwFrameForAllChildren(RpClumpGetFrame(m_pTargetClump), GetChildFrame, m_mapFrameTable)

    # 모든 Material을 맵에 담는다.
    pGeom = None
    mapIter: "ATOMIC_TABLE_ITER" = None
    for mapIter in range(m_mapAtomicTable.begin(), m_mapAtomicTable.end()):
        pGeom = RpAtomicGetGeometry(mapIter.second)
        if pGeom:
            # 현재 Atomic 포인터를 저장한다.
            m_pTempAtomic = mapIter.second

            # Material - Atomic 세트를 만들기 위해서 this 포인터를 넘겨준다.
            RpGeometryForAllMaterials(pGeom, GetAllMaterials, self)

    # 높이와 넓이를 갱신한다.
    UpdateHeightWidth()


def UpdateHeightWidth(self) -> None:
    m_fClumpWidth = 0.0
    m_fClumpHeight = 0.0

    # 바운딩 박스를 만들어서 계산한다.
    boundingBox: "RwBBox" = None
    boundingBox.sup.x = boundingBox.sup.y = boundingBox.sup.z = -RwRealMAXVAL
    boundingBox.inf.x = boundingBox.inf.y = boundingBox.inf.z = RwRealMAXVAL

    it: "ATOMIC_TABLE_ITER" = None
    for it in range(m_mapAtomicTable.begin(), m_mapAtomicTable.end()):
        pAtomic = it.second
        if not pAtomic:
            continue

        pGeom = None
        vertIn = None, *vertOut = None
        numVerts = 0
        transForm: "RwMatrix" = None

        pGeom = RpAtomicGetGeometry(pAtomic)
        numVerts = RpGeometryGetNumVertices(pGeom)

        # Vertex positions in atomic local-space
        vertIn = RpMorphTargetGetVertices(RpGeometryGetMorphTarget(pGeom, 0))

        vertOut = RwV3d[numVerts]

        transForm = *RwFrameGetLTM(RpAtomicGetFrame(pAtomic))

        RwV3dTransformPoints(vertOut, vertIn, numVerts, transForm)

        for i in range(0, numVerts):
            RwBBoxAddPoint(boundingBox, vertOut[i])

        del vertOut

    m_fClumpWidth = boundingBox.sup.x - boundingBox.inf.x
    m_fClumpHeight = boundingBox.sup.y - boundingBox.inf.y

def GetAtomicByName(self, chAtomicName) -> "RpAtomic":
    atomicName = chAtomicName

    if m_mapAtomicTable.find(atomicName) == m_mapAtomicTable.end():
        return None

    return m_mapAtomicTable[atomicName]

def GetAtomicByMaterial(self, pMaterial) -> "RpAtomic":
    if not pMaterial:
        return None

    if m_mapMaterialAtomicTable.find(pMaterial) == m_mapMaterialAtomicTable.end():
        return None

    return m_mapMaterialAtomicTable[pMaterial]


def GetMaterialByName(self, chMaterialName) -> "RpMaterial":
    materialName = chMaterialName

    if m_mapMaterialtable.find(materialName) == m_mapMaterialtable.end():
        return None

    return m_mapMaterialtable[materialName]


def GetFrameByName(self, chFrameName) -> "RwFrame":
    frameName = chFrameName

    if m_mapFrameTable.find(chFrameName) == m_mapFrameTable.end():
        return None

    return m_mapFrameTable[frameName]


def DisplayInfo(self, pCharSet) -> None:
    if not pCharSet:
        return

    caption = [0,]

    # Atomic 개수
    RsSprintf(caption, RWSTRING("Atomics : %d"),m_mapAtomicTable.size())
    RsCharsetPrint(pCharSet, caption, 0, 0, rsPRINTPOSTOPLEFT)

    # Triangle 개수
    RsSprintf(caption, RWSTRING("Triangels : %d"), m_nTotalTriangels)
    RsCharsetPrint(pCharSet, caption, 0, 1, rsPRINTPOSTOPLEFT)

    # vertices 개수
    RsSprintf(caption, RWSTRING("Vertices : %d"), m_nTotalVertices)
    RsCharsetPrint(pCharSet, caption, 0, 2, rsPRINTPOSTOPLEFT)

    # 넓이와 높이
    RsSprintf(caption, RWSTRING("Hieght : %.2f (m)"), m_fClumpHeight)
    RsCharsetPrint(pCharSet, caption, 0, 3, rsPRINTPOSTOPLEFT)
    RsSprintf(caption, RWSTRING("Width : %.2f (m)"), m_fClumpWidth)
    RsCharsetPrint(pCharSet, caption, 0, 4, rsPRINTPOSTOPLEFT)
