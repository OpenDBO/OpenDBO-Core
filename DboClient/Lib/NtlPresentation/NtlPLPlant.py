# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLPlant.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLPlant.cpp` (625 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from ntlworldcommon import *  # noqa: F403 (it is fine)
from ntlworldinterface import *  # noqa: F403 (it is fine)

from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlPLEntityFreeList import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)

from NtlAtomic import *  # noqa: F403 (it is fine)

from NtlPLRenderState import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

from NtlPLPlantProperty import *  # noqa: F403 (it is fine)
from NtlPLPlant import *  # noqa: F403 (it is fine)

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pProperty(NULL)
    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD)
    SetLayer(PLENTITY_LAYER_RWWORLD)
    SetClassType(PLENTITY_PLANT)

    m_fClipDistance = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pParam=None */) -> "RwBool":
    NTL_FUNCTION("CNtlPLPlant::Create")

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLPlant::Destroy")

    NTL_RETURNVOID()

def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CNtlPLPlant::HandleEvents")

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "RwBool":
    NTL_FUNCTION("CNtlPLPlant::Update")

    # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)
    if not CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_PLNAT):
        m_mapSector.clear()
        NTL_RETURN(True)
    # #endif

    pCamera = CNtlPLGlobal.m_RwCamera
    vNormal: "RwV3d" = None
    vPos = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(pCamera)))

    # 클립평면을 계산해 낸다.
    RwV3dNegate(vNormal, RwMatrixGetAt(RwFrameGetMatrix(RwCameraGetFrame(pCamera))))
    RwV3dIncrementScaled(vPos, RwMatrixGetAt(RwFrameGetMatrix(RwCameraGetFrame(pCamera))), m_fClipDistance)
    m_planeCilp.PlaneFromPointNormal(vPos, vNormal)

    m_fWeightElapsedTime += fElapsed

    if m_fWeightElapsedTime < 0.125:
        NTL_RETURN(True)
    m_fWeightElapsedTime = 0.0

    m_mapSector.clear()

    iCurIdx = GetSceneManager().GetWorld().GetWorldFieldMgr().GetSectorIdx(*RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(pCamera))))
    pSectors = GetSceneManager().GetWorld().GetWorldFieldMgr().m_pSectors

    if iCurIdx == -1:
        NTL_RETURN(True)

    vecNeighborSectorIndices: "list" = None
    GetSceneManager().GetWorld().GetWorldFieldMgr().GetNeighborSectors(iCurIdx, vecNeighborSectorIndices)
    vecNeighborSectorIndices.push_back(iCurIdx)

    # 주변섹터를 검색하여 가시영역에 포함된 오브젝트 리스트를 구해낸다.
    iNeighborSectorSize = vecNeighborSectorIndices.size()
    if vecNeighborSectorIndices.empty():
        NTL_RETURN(True)

    iNeighborSector = 0
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        # 잊어먹지 말자. Sector는 invalid 일수도 있다.
        if vecNeighborSectorIndices.at(iNeighborSector) == -1:
            continue

        pSector = &pSectors[vecNeighborSectorIndices.at(iNeighborSector)]
        if not PlantFrustumTestSector(pSector):
            continue

        list.iterator itPlantSet = pSector.m_vecPlantSet.begin()
        list.iterator itPlantSetEnd = pSector.m_vecPlantSet.end()

        if itPlantSet == itPlantSetEnd:
            continue

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            pPlantSet = *itPlantSet
            itProp = m_pProperty.m_mapProperty.find(pPlantSet.iSetIdx)

            DBO_ASSERT(itProp != m_pProperty.m_mapProperty.end(), "Property find failed.")

            itPlantObj = pPlantSet.vecPlantObj.begin()
            itPlantObjEnd = pPlantSet.vecPlantObj.end()

            if itPlantObj == itPlantObjEnd:
                continue

            sProperty = itProp.second
            vTemp: "RwV3d" = None

            # 첫번째 타일의 중심점을 구한다.
            vTemp.x = pSector.DatumPoint.x - (dGET_WORLD_PARAM().WorldSectorSize / 2) + (dGET_WORLD_PARAM().WorldSectorTileSize / 2)
            vTemp.y = 0.0
            vTemp.z = pSector.DatumPoint.z - (dGET_WORLD_PARAM().WorldSectorSize / 2) + (dGET_WORLD_PARAM().WorldSectorTileSize / 2)

            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                pPlantObj = *itPlantObj
                sphereTile: "RwSphere" = None

                # 해당 오브젝트의 중심점을 계산해 낸다.
                sphereTile.radius = dGET_WORLD_PARAM().WorldSectorTileSize
                sphereTile.center.x = vTemp.x + (((pPlantObj.iTileIdx % dGET_WORLD_PARAM().WorldSectorTileNum)) * dGET_WORLD_PARAM().WorldSectorTileSize)
                sphereTile.center.y = 0.0
                sphereTile.center.z = vTemp.z + (((pPlantObj.iTileIdx / dGET_WORLD_PARAM().WorldSectorTileNum)) * dGET_WORLD_PARAM().WorldSectorTileSize)

                # 현재 위치의 높이값을 알아낸다.
                GetSceneManager().GetTerrainHeight(sphereTile.center, sphereTile.center.y)

                # 현재 타일이 가시영역안에 있는지 확인한다.
                if not PlantFrustumTestSphere(sphereTile):
                    continue

                itPlantObjMat = pPlantObj.vecObjMatrix.begin()
                itPlantObjMatEnd = pPlantObj.vecObjMatrix.end()

                if itPlantObjMat == itPlantObjMatEnd:
                    continue

                iObjIdx = 0
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    strResourceName = sProperty.vecstrResourceName.at(iObjIdx)
                    pvecTransform = pPlantObj.vecObjMatrix.at(iObjIdx)

                    # 해당타일의 오브젝트 리스트의 포인터를 통째로 리스트에 포함 시킨다.
                    if not pvecTransform.empty():
                        m_mapSector[pSector][strResourceName].push_back(pvecTransform)
                if not (iObjIdx += 1, itPlantObjMat += 1 != itPlantObjMatEnd): break  # end of do-while
            if not (itPlantObj += 1 != itPlantObjEnd): break  # end of do-while
        if not (itPlantSet += 1 != itPlantSetEnd): break  # end of do-while
    if not (iNeighborSector += 1 < iNeighborSectorSize): break  # end of do-while

    NTL_RETURN(True)

def PlantFrustumTestSphere(self, pSphere) -> "RwBool":
    # bacamera.c(void CameraBuildPerspClipPlanes(RwCamera) 참조)
    pCamera = CNtlPLGlobal.m_RwCamera

    # Far :: 클립평면으로 기존 가시영역체크와는 달리 한다.
    #
    # renderware에서의 클립평면들의 법선은 밖을 향하고 있다.
    # DX renderstate를 설정하기 위해 클립면의 안을 향해야 정상적인 처리가 가능하다.
    # 클립평면 거리도 다르고 방향도 다르기 때문에 FarClipPlane에 대해서는 처리를 달리한다.
    if RwV3dDotProduct(pSphere.center, m_planeCilp.GetNormal()) + m_planeCilp.GetConstant() < -pSphere.radius:
        return False

    # Left
    if RwV3dDotProduct(pSphere.center, pCamera.frustumPlanes[2].plane.normal) - pCamera.frustumPlanes[2].plane.distance > pSphere.radius:
        return False

    # Right
    if RwV3dDotProduct(pSphere.center, pCamera.frustumPlanes[4].plane.normal) - pCamera.frustumPlanes[4].plane.distance > pSphere.radius:
        return False

    # Near
    if RwV3dDotProduct(pSphere.center, pCamera.frustumPlanes[1].plane.normal) - pCamera.frustumPlanes[1].plane.distance > pSphere.radius:
        return False

    # Top
    if RwV3dDotProduct(pSphere.center, pCamera.frustumPlanes[3].plane.normal) - pCamera.frustumPlanes[3].plane.distance > pSphere.radius:
        return False

    # Bottom
    if RwV3dDotProduct(pSphere.center, pCamera.frustumPlanes[5].plane.normal) - pCamera.frustumPlanes[5].plane.distance > pSphere.radius:
        return False

    return True

def PlantFrustumTestSector(self, pSector) -> "RwBool":
    pvCameara = RwMatrixGetPos(RwFrameGetLTM(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
    fSectorHalfSize = RwReal(dGET_WORLD_PARAM().WorldSectorSize / 2)

    if (pSector.DatumPoint.x - pvCameara.x) * (pSector.DatumPoint.x - pvCameara.x) + (pSector.DatumPoint.z - pvCameara.z) * (pSector.DatumPoint.z - pvCameara.z) - fSectorHalfSize * fSectorHalfSize > m_fClipDistance * m_fClipDistance:
        return False

    return True

def Render(self) -> "RwBool":
    NTL_FUNCTION("CNtlPLPlant::Render")
    NTL_RETURN(True)

def RenderSector(self, pSector) -> "RwBool":
    NTL_FUNCTION("CNtlPLPlant::RenderSector")

    # #ifdef dNTL_WORLD_TOOL_MODE
    if not CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_PLNAT):
        NTL_RETURN(True)
    # #endif

    itSector = m_mapSector.find(pSector)
    if itSector == m_mapSector.end():
        NTL_RETURN(True)
    mapRenderObj = itSector.second

    itRender = mapRenderObj.begin()
    itRenderEnd = mapRenderObj.end()

    if itRender == itRenderEnd:
        NTL_RETURN(True)

    #
    # 모든 PLANT OBJ는 똑같은 RenderState를 사용하기로 하였으므로
    # 기존 Atomic에 설정된 Flag를 무시하고 RenderState를 외부에서 세팅한다.
    RwRenderStateSet(rwRENDERSTATEALPHATESTFUNCTIONREF, (void *)0x90)
    RwRenderStateSet(rwRENDERSTATEALPHATESTFUNCTION, rwALPHATESTFUNCTIONGREATEREQUAL)
    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE)

    RwD3D9SetRenderState(D3DRS_CLIPPLANEENABLE, D3DCLIPPLANE0)
    RwD3D9SetClipPlane(0, m_planeCilp.v4d)

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        itRes = m_mapResource.find(itRender.first)
        if itRes == m_mapResource.end():
            continue

        itTransform = itRender.second.begin()
        itTransformEnd = itRender.second.end()

        if itTransform == itTransformEnd:
            continue

        pRes = itRes.second.pPLResource
        pClump = pRes.GetClump()
        pFrame = RpClumpGetFrame(pClump)

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            pvecTransform = *itTransform
            itMat = pvecTransform.begin()
            itMatEnd = pvecTransform.end()

            if itMat == itMatEnd:
                continue

            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                RwFrameTransform(pFrame, &*itMat, rwCOMBINEREPLACE)
                RpClumpRender(pClump)
            if not (itMat += 1 != itMatEnd): break  # end of do-while
        if not (itTransform += 1 != itTransformEnd): break  # end of do-while
    if not (itRender += 1 != itRenderEnd): break  # end of do-while

    RwD3D9SetRenderState(D3DRS_CLIPPLANEENABLE, False)

    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLBACK)
    RwRenderStateSet(rwRENDERSTATEALPHATESTFUNCTIONREF, (void *)0)
    RwRenderStateSet(rwRENDERSTATEALPHATESTFUNCTION, rwALPHATESTFUNCTIONGREATER)

    NTL_RETURN(True)

def SetProperty(self, pProperty) -> "RwBool":
    NTL_FUNCTION("CNtlPLPlant::SetProperty")

    m_pProperty = CNtlPLPlantProperty(CNtlPLProperty(pProperty))
    m_fClipDistance = m_pProperty.GetClipDistance()

    NTL_RETURN(True)

#
# 섹터가 로드 되면 동작된다.
# 이 메소드가 실행되기 전에 지형 섹터 정점 정보가 존재해야 한다.
# 섹터의 정보를 바탕으로 리소스를 로딩(직접)한다.
def OnLoad(self, pSector) -> None:
    for i in range(0, pSector.m_vecPlantSet.size()):
        LoadResourceSet(pSector.m_vecPlantSet.at(i).iSetIdx)
        for j in range(0, pSector.m_vecPlantSet.at(i).vecPlantObj.size()):
            OnGenerator(pSector, pSector.m_vecPlantSet.at(i), pSector.m_vecPlantSet.at(i).vecPlantObj.at(j))

#
# 섹터가 언로드 될때 동작한다.
# 섹터의 정보를 바탕으로 리소스를 삭제한다.
def OnUnload(self, pSector) -> None:
    for i in range(0, pSector.m_vecPlantSet.size()):
        UnloadResourceSet(pSector.m_vecPlantSet.at(i).iSetIdx)

    it = m_mapSector.find(pSector)
    if it != m_mapSector.end():
        m_mapSector.erase(it)

#
# 섹터정보에는 타일인덱스 값만 가지고 있으므로 여기서 이 메소드에서
# 매트릭스를 구성해 준다.
def OnGenerator(self, pSector, pPlantSet, pPlantObj) -> None:
    itProp = m_pProperty.m_mapProperty.find(pPlantSet.iSetIdx)
    DBO_ASSERT(itProp != m_pProperty.m_mapProperty.end(), "Property find failed.")

    sProperty = itProp.second

    iObj = sProperty.vecstrResourceName.size()
    iNum = NtlRandomNumber(sProperty.iNumMin, sProperty.iNumMax)
    vScale: "RwV3d" = None
    matScale: "RwMatrix" = None

    CNtlMath.MathRwV3dAssign(vScale, 1.0, NtlRandomNumber(sProperty.fScaleMin, sProperty.fScaleMax), 1.0)
    RwMatrixScale(matScale, vScale, rwCOMBINEREPLACE)

    for i in range(0, pPlantObj.vecObjMatrix.size()):
        pvecTransform = pPlantObj.vecObjMatrix.at(i)
        NTL_DELETE(pvecTransform)
    pPlantObj.vecObjMatrix.clear()
    for i in range(0, iObj):
        pvecTransform = NTL_NEW sSECTOR_PLANT_SET_ATTR.sSECTOR_PLANT_OBJ_ATTR.TRANSFORM_VEC
        pPlantObj.vecObjMatrix.push_back(pvecTransform)

    vSPos: "RwV3d" = None
    fSectorHalfSize = RwReal(dGET_WORLD_PARAM().WorldSectorSize / 2)

    vSPos.x = pSector.DatumPoint.x - fSectorHalfSize +
    (((pPlantObj.iTileIdx % dGET_WORLD_PARAM().WorldSectorTileNum)) * dGET_WORLD_PARAM().WorldSectorTileSize)
    vSPos.y = 0.0
    vSPos.z = pSector.DatumPoint.z - fSectorHalfSize +
    (((pPlantObj.iTileIdx / dGET_WORLD_PARAM().WorldSectorTileNum)) * dGET_WORLD_PARAM().WorldSectorTileSize)

    for i in range(0, iNum):
        matTransform: "RwMatrix" = None
        matRotate: "RwMatrix" = None
        pmatRotate = &CNtlPLGlobal.m_matIden
        vPos: "RwV3d" = None

        vPos.x = vSPos.x + NtlRandomNumber(0.0, dGET_WORLD_PARAM().WorldSectorTileSize)
        vPos.y = 0.0
        vPos.z = vSPos.z + NtlRandomNumber(0.0, dGET_WORLD_PARAM().WorldSectorTileSize)

        if not GetSceneManager().GetWorldTerrainRotate(matRotate, vPos, True):
            continue

        # 만약 지형과 수직으로 되도록 Flag가 체크된 세트라면 이 정보를 기준으로 연산해준다.
        if sProperty.bIsRotationTerrain:
            pmatRotate = matRotate

        RwMatrixMultiply(matTransform, matScale, pmatRotate)
        RwMatrixRotate(matTransform, RwMatrixGetUp(pmatRotate), NtlRandomNumber(0.0, 1.0), rwCOMBINEPOSTCONCAT)
        RwMatrixTranslate(matTransform, vPos, rwCOMBINEPOSTCONCAT)
        RwMatrixUpdate(matTransform)

        pPlantObj.vecObjMatrix.at(NtlRandomNumber(0, iObj - 1)).push_back(matTransform)

# #ifdef dNTL_WORLD_TOOL_MODE
def OnCreate(self, pSector, iTileIdx, iSetIdx) -> None:
    if iSetIdx == -1:
        return
    OnDelete(pSector, iTileIdx)

    pPlantSet = GetPlantSetAttrFromSector(pSector, iSetIdx)
    if not pPlantSet:
        pPlantSet = NTL_NEW sSECTOR_PLANT_SET_ATTR
        pPlantSet.iSetIdx = iSetIdx
        pSector.m_vecPlantSet.push_back(pPlantSet)
        LoadResourceSet(pPlantSet.iSetIdx)

    pPlantObj = NTL_NEW sSECTOR_PLANT_SET_ATTR.sSECTOR_PLANT_OBJ_ATTR
    pPlantObj.iTileIdx = iTileIdx
    pPlantSet.vecPlantObj.push_back(pPlantObj)

    OnGenerator(pSector, pPlantSet, pPlantObj)
# #endif

# #ifdef dNTL_WORLD_TOOL_MODE
def OnObjectCount(self, pSector, iCount) -> None:
    iCountObj = 0
    for d in :vector<sSECTOR_PLANT_SET_ATTR*>.iterator itSet = pSector.m_vecPlantSet.begin(); itSet != pSector.m_vecPlantSet.end(); itSet += 1:
        pPlantSet = *itSet

        iCountObj += pPlantSet.vecPlantObj.size()

    iNumDelete = iCountObj - iCount
    for i in range(0, iNumDelete):
        iSet = NtlRandomNumber(0, pSector.m_vecPlantSet.size() - 1)
        iObj = NtlRandomNumber(0, pSector.m_vecPlantSet.at(iSet).vecPlantObj.size() - 1)
        OnDelete(pSector, pSector.m_vecPlantSet.at(iSet).vecPlantObj.at(iObj).iTileIdx)
# #endif

# #ifdef dNTL_WORLD_TOOL_MODE
def OnDelete(self, pSector, iTileIdx) -> None:
    for d in :vector<sSECTOR_PLANT_SET_ATTR*>.iterator itSet = pSector.m_vecPlantSet.begin(); itSet != pSector.m_vecPlantSet.end(); itSet += 1:
        pPlantSet = *itSet
        for R in :PLANT_OBJ_VEC_IT itObj = pPlantSet.vecPlantObj.begin(); itObj != pPlantSet.vecPlantObj.end(); itObj += 1:
            pPlantObj = *itObj
            if pPlantObj.iTileIdx == iTileIdx:
                NTL_DELETE(pPlantObj)
                pPlantSet.vecPlantObj.erase(itObj)

                if pPlantSet.vecPlantObj.empty():
                    UnloadResourceSet(pPlantSet.iSetIdx)
                    NTL_DELETE(pPlantSet)
                    pSector.m_vecPlantSet.erase(itSet)
                return
# #endif

def GetPlantSetAttrFromSector(self, pSector, iSetIdx) -> "sSECTOR_PLANT_SET_ATTR":
    if pSector:
        for i in range(0, pSector.m_vecPlantSet.size()):
            pPlantSet = pSector.m_vecPlantSet.at(i)
            if pPlantSet.iSetIdx == iSetIdx:
                return pPlantSet

    return None

def GetPlantObjFromPlantSet(self, pPlantSet, iTileIdx) -> "sSECTOR_PLANT_SET_ATTR.sSECTOR_PLANT_OBJ_ATTR":
    if pPlantSet:
        for i in range(0, pPlantSet.vecPlantObj.size()):
            pPlantObj = pPlantSet.vecPlantObj.at(i)
            if pPlantObj.iTileIdx == iTileIdx:
                return pPlantObj

    return None

def LoadResourceSet(self, iSetIdx) -> None:
    itProp = m_pProperty.m_mapProperty.find(iSetIdx)
    DBO_ASSERT(itProp != m_pProperty.m_mapProperty.end(), "Property find failed.")

    sProp = itProp.second
    for i in range(0, sProp.vecstrResourceName.size()):
        sPlantResource = m_mapResource[sProp.vecstrResourceName.at(i)]

        if sPlantResource += 1.iRef == 1:
            str strResPath(m_pProperty.GetResourceFilePath()); strResPath += sProp.vecstrResourceName.at(i)
            sPlantResource.pPLResource = CNtlPLResourceManager.GetInstance().LoadClump(strResPath.c_str(), m_pProperty.GetTextureFilePath())
        DBO_ASSERT(sPlantResource.pPLResource, "Resource load failed.")


def UnloadResourceSet(self, iSetIdx) -> None:
    itProp = m_pProperty.m_mapProperty.find(iSetIdx)
    DBO_ASSERT(itProp != m_pProperty.m_mapProperty.end(), "Property find failed.")

    sProp = itProp.second
    for i in range(0, sProp.vecstrResourceName.size()):
        sPlantResource = m_mapResource[sProp.vecstrResourceName.at(i)]
        if sPlantResource -= 1.iRef == 0:
            CNtlPLResourceManager.GetInstance().UnLoad(sPlantResource.pPLResource)
        if sPlantResource.iRef <= 0:
            m_mapResource.erase(sProp.vecstrResourceName.at(i))
