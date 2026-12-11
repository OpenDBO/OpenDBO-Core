# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldRpLightManager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldRpLightManager.cpp` (747 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlWorldCommon import *  # noqa: F403 (it is fine)
from NtlWorldInterface import *  # noqa: F403 (it is fine)

from NtlPLRenderState import *  # noqa: F403 (it is fine)

from NtlPLRenderGeometry import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
##include "NtlPLSoftSpot.h"
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPLLightObject import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager4RWWorld import *  # noqa: F403 (it is fine)
from NtlWorldRpLightManager import *  # noqa: F403 (it is fine)

from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)

CNtlWorldRpLightManager* CNtlWorldRpLightManager.g_pNtlWorldRpLightManager = None

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pAtomicCtlPt(NULL)
    m_pNtlPLLightObjectStaticDummy[0] = m_pNtlPLLightObjectStaticDummy[1] = m_pNtlPLLightObjectStaticDummy[2] = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def CreateInstance(self) -> None:
    if g_pNtlWorldRpLightManager == None:
        g_pNtlWorldRpLightManager = NTL_NEW CNtlWorldRpLightManager
        g_pNtlWorldRpLightManager.Create()

def DestroyInstance(self) -> None:
    if g_pNtlWorldRpLightManager:
        g_pNtlWorldRpLightManager.Destroy()
        NTL_DELETE(g_pNtlWorldRpLightManager)

def Create(self) -> None:
    LinkMsg(NPEI_IS_ANOTHER_SECTOR_CHANGED_WITHOUT_DELAY, 0)
    # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)

    m_pAtomicCtlPt = API_PL_LoadAtomic("object\\mesh\\ud6_c_f1_light_001.dff", "texture\\object\\")
    DBO_ASSERT(m_pAtomicCtlPt, "Resource load failed.")

    for i in range(0, 3):
        sCreateParam: "SPLLightObjectCreateParam" = None
        vPos: "RwV3d" = None
        vPos.x = vPos.y = vPos.z = 0.0

        sCreateParam.rpLightType = rpLIGHTDIRECTIONAL
        sCreateParam.bRealLight = False
        sCreateParam.pPos = vPos
        sCreateParam.vRotate.x = 0.0
        sCreateParam.vRotate.y = 0.0
        sCreateParam.vRotate.z = 0.0
        sCreateParam.fAngle = 0.0
        sCreateParam.fRadius = 0.5
        sCreateParam.rgbafColor.alpha = 1.0
        sCreateParam.rgbafColor.red = 0.0
        sCreateParam.rgbafColor.green = 0.0
        sCreateParam.rgbafColor.blue = 0.0
        # CZ-LO
        sCreateParam.bDecal = False
        sCreateParam.bWorldLight = False
        DBO_WARNING_MESSAGE("Amk")
        m_pNtlPLLightObjectStaticDummy[i] = GetSceneManager().CreateEntity(PLENTITY_LIGHT_OBJECT, None, sCreateParam)
        DBO_ASSERT(m_pNtlPLLightObjectStaticDummy[i], "Entity create failed.")
    # #endif

def Destroy(self) -> None:
    UnLinkMsg(NPEI_IS_ANOTHER_SECTOR_CHANGED_WITHOUT_DELAY)

    # #ifdef dNTL_WORLD_TOOL_MODE
    for i in range(0, 3):
        if m_pNtlPLLightObjectStaticDummy[i]:
            GetSceneManager().DeleteEntity(m_pNtlPLLightObjectStaticDummy[i])
            m_pNtlPLLightObjectStaticDummy[i] = None
    # #endif

    if m_pAtomicCtlPt:
        API_PL_DeleteAtomic(m_pAtomicCtlPt)

    DBO_ASSERT((m_listRpLight.empty() and m_listRpLightStandBy.empty() and m_listRpLightRealLoaded.empty() and m_listRpLightDummyLoaded.empty() and m_listRpLightRealLoadedStatic.empty() and m_listRpLightDummyLoadedStatic.empty()), "light not empty.")

def SaveSwap(self) -> None:
    # #ifdef dNTL_WORLD_TOOL_MODE
    #Sector가 삭제 되면서 자동으로 삭제 된다. 하지만 리스트는 삭제 되지 않는다. 정보만 저장한다.
    # 	for (int z = -dGET_WORLD_PARAM()->WorldSizeHalf; z < dGET_WORLD_PARAM()->WorldSizeHalf; z += dGET_WORLD_PARAM()->WorldSectorSize)
    # 	{
    # 		for (int x = -dGET_WORLD_PARAM()->WorldSizeHalf; x < dGET_WORLD_PARAM()->WorldSizeHalf; x += dGET_WORLD_PARAM()->WorldSectorSize)
    # 		{
    # 			CNtlPLLightObject::SaveSwapFile(static_cast<RwReal>(x + (dGET_WORLD_PARAM()->WorldSectorSize / 2)), 0.0f, static_cast<RwReal>(z + (dGET_WORLD_PARAM()->WorldSectorSize / 2)));
    # 		}
    # 	}

    # Dummy Static Save
    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    if _chdir("swap") == -1:
        _mkdir("swap")
        _chdir("swap")

    if _chdir("ld") == -1:
        _mkdir("ld")
        _chdir("ld")

    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "static_sec.ld")

    pFile: "FILE" = None
    if fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
        DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        return

    for i in range(0, 3):
        pLightObject = m_pNtlPLLightObjectStaticDummy[i]

        eType: "RpLightType" = None
        eType = pLightObject.GetLightType()
        fwrite(eType, len(RpLightType), 1, pFile)

        bTemp: "RwBool" = None
        bTemp = pLightObject.IsRealLight()
        fwrite(bTemp, len(RwBool), 1, pFile)

        vTemp: "RwV3d" = None
        vTemp = pLightObject.GetPosition()
        fwrite(vTemp, len(RwV3d), 1, pFile)

        vTemp = *pLightObject.GetRotate()
        fwrite(vTemp, len(RwV3d), 1, pFile)

        rgbafTemp: "RwRGBAReal" = None
        rgbafTemp = pLightObject.GetColor()
        fwrite(rgbafTemp, len(RwRGBAReal), 1, pFile)

        fTemp: "RwReal" = None
        fTemp = pLightObject.GetRadius()
        fwrite(fTemp, len(RwReal), 1, pFile)

        fTemp = pLightObject.GetAngle()
        fwrite(fTemp, len(RwReal), 1, pFile)

        # CZ-LO
        bTemp = pLightObject.IsEnabledDecal()
        fwrite(bTemp, len(RwBool), 1, pFile)

        bTemp = pLightObject.IsEnabledWorldLight()
        fwrite(bTemp, len(RwBool), 1, pFile)

    fclose(pFile)
    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
    # #endif

def LoadSwap(self) -> None:
    # #ifdef dNTL_WORLD_TOOL_MODE
    # Dummy Load

    while True:  # was: for(int z = -dGET_WORLD_PARAM()->WorldSizeHalf; z < dGET_WORLD_PARAM()->WorldSizeHalf; z += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(int x = -dGET_WORLD_PARAM()->WorldSizeHalf; x < dGET_WORLD_PARAM()->WorldSizeHalf; x += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
            CNtlPLLightObject.LoadSwapFile(RwReal(x + (dGET_WORLD_PARAM().WorldSectorSize / 2)), 0.0, RwReal(z + (dGET_WORLD_PARAM().WorldSectorSize / 2)))

    # Dummy Static Load
    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("swap")
    _chdir("ld")

    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "static_sec.ld")

    pFile: "FILE" = None
    if fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "rb"):
        DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        return

    for i in range(0, 3):
        pLightObject = m_pNtlPLLightObjectStaticDummy[i]

        CreateParam: "SPLLightObjectCreateParam" = None
        fread(CreateParam.rpLightType, len(RpLightType), 1, pFile)
        fread(CreateParam.bRealLight, len(RwBool), 1, pFile)

        vPos: "RwV3d" = None
        fread(vPos, len(RwV3d), 1, pFile)
        CreateParam.pPos = vPos

        fread(CreateParam.vRotate, len(RwV3d), 1, pFile)
        fread(CreateParam.rgbafColor, len(RwRGBAReal), 1, pFile)
        fread(CreateParam.fRadius, len(RwReal), 1, pFile)
        fread(CreateParam.fAngle, len(RwReal), 1, pFile)

        # CZ-LO
        #CreateParam.bDecal		= FALSE;
        #CreateParam.bWorldLight = FALSE;
        fread(CreateParam.bDecal, len(RwBool), 1, pFile)
        fread(CreateParam.bWorldLight, len(RwBool), 1, pFile)

        pLightObject.SetRotate(CreateParam.vRotate.x, CreateParam.vRotate.y, CreateParam.vRotate.z)
        pLightObject.SetColor(CreateParam.rgbafColor)

    fclose(pFile)
    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
    # #endif

def HandleEvents(self, pMsg) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    UpdateRpLightList(m_listRpLightRealLoaded, fElapsed)

    #DistRpLightList(m_listRpLight);
    SortRpLightList(m_listRpLight)
    #DistRpLightList(m_listRpLightStandBy);
    SortRpLightList(m_listRpLightStandBy)

    iCnt = 0
    it = m_listRpLightStandBy.begin()
    while it != m_listRpLightStandBy.end():
        sRpLightData = *it
        if not RpLightGetWorld(sRpLightData.pRpLight):
            if iCnt < 8:
                if RpLightGetType(sRpLightData.pRpLight) == rpLIGHTAMBIENT or RpLightGetType(sRpLightData.pRpLight) == rpLIGHTDIRECTIONAL:
                    if m_listRpLight.size() >= 8:
                        sRpLightDataRemove = m_listRpLight.back()
                        RequestRemoveRpLight(sRpLightDataRemove.pRpLight)
                    AddRpLight(sRpLightData)
                    AddRpLightList(m_listRpLight, sRpLightData.pRpLight, sRpLightData.pProxy)
                elif m_listRpLight.size() < 8:
                    AddRpLight(sRpLightData)
                    AddRpLightList(m_listRpLight, sRpLightData.pRpLight, sRpLightData.pProxy)
        elif iCnt >= 8:
            sRpLightData.pProxy.OnRequestRemoveRpLight(sRpLightData.pRpLight)
        iCnt += 1
        it += 1

def Render(self) -> None:
    # #ifdef dNTL_WORLD_TOOL_MODE

    #RenderRpLightList()를 쓰지 않은 이유는 근처 Sector 만 그려주기 위해서다.
    vCur: "RwV3d" = None
    if GetSceneManager().GetWorld().GetPlayerPosition(vCur):
        if dGET_BRUSH_ENTITY():
            if dGET_BRUSH_ENTITY().GetClassType() == PLENTITY_LIGHT_OBJECT:
                (dGET_BRUSH_ENTITY()).OnRender(None)
            # CZ-SS
            # 			else if (dGET_BRUSH_ENTITY()->GetClassType() == PLENTITY_SPOT_LIGHT)
            # 			{
            # 				((CNtlPLSpot*)dGET_BRUSH_ENTITY())->OnRender(NULL);
            # 			}

        pWFMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()

        if dGET_CUR_PALETTE() == ePM_LIGHTOBJECT:
            for i in range(0, g_vecVisibleSectors.size()):
                iIdx = g_vecVisibleSectors.at(i)
                if iIdx == -1:
                    continue

                pNtlWorldSector = &pWFMgr.m_pSectors[iIdx]
                for j in range(0, pNtlWorldSector.m_vecNtlPLEntityLightObject.size()):
                    pPLLightObject = (pNtlWorldSector.m_vecNtlPLEntityLightObject.at(j))
                    pPLLightObject.OnRender(None)

                for j in range(0, pNtlWorldSector.m_vecNtlPLEntityLightObjectDummy.size()):
                    pPLLightObject = (pNtlWorldSector.m_vecNtlPLEntityLightObjectDummy.at(j))
                    pPLLightObject.OnRender(None)

                for j in range(0, pNtlWorldSector.m_vecNtlPLEntityOrnament.size()):
                    pPLObject = (pNtlWorldSector.m_vecNtlPLEntityOrnament.at(j))

                    for r in :iterator it = pPLObject.GetAttachAttrList().begin(); it != pPLObject.GetAttachAttrList().end(); it += 1:
                        pPLAttachAttr = *it
                        if pPLAttachAttr.pPLEntity.GetClassType() == PLENTITY_LIGHT_OBJECT:
                            pPLLightObject = pPLAttachAttr.pPLEntity
                            pPLLightObject.OnRender(None)
        # CZ-SS
        # 		else if (dGET_CUR_PALETTE() == ePM_SOFTSPOT)
        # 		{
        # 			for (int i = 0; i < (int)g_vecVisibleSectors.size(); ++i)
        # 			{
        # 				RwInt32 iIdx = g_vecVisibleSectors.at(i);
        # 				if (iIdx == -1)
        # 				{
        # 					continue;
        # 				}
        #
        # 				CNtlWorldSector* pNtlWorldSector = &pWFMgr->m_pSectors[iIdx];
        # 				for (int j = 0; j < (int)pNtlWorldSector->m_vecNtlPLEntitySS.size(); ++j)
        # 				{
        # 					CNtlPLSpot* pPLSpot = ((CNtlPLSpot*)pNtlWorldSector->m_vecNtlPLEntitySS.at(j));
        # 					pPLSpot->OnRender(NULL);
        # 				}
        # 			}
        # 		}
    # #endif

def RequestAddRpLight(self, pRpLight, pProxy) -> None:
    DBO_ASSERT(pRpLight, "Parameter invalid.")

    if RpLightGetFlags(pRpLight) & (rpLIGHTLIGHTWORLD | rpLIGHTLIGHTATOMICS):
        AddRpLightList(m_listRpLightStandBy, pRpLight, pProxy)

def RequestRemoveRpLight(self, pRpLight) -> None:
    DBO_ASSERT(pRpLight, "Parameter invalid.")

    if RpLightGetFlags(pRpLight) & (rpLIGHTLIGHTWORLD | rpLIGHTLIGHTATOMICS):
        it: "RPLIGHT_LIST_IT" = None
        if FindRpLightList(m_listRpLight, pRpLight, it):
            sRpLightData = *it
            RemoveRpLight(sRpLightData)
        RemoveRpLightList(m_listRpLight, pRpLight)
        RemoveRpLightList(m_listRpLightStandBy, pRpLight)

def RequestCreateRpLight(self, pRpLight, pProxy) -> None:
    DBO_ASSERT(pRpLight, "Parameter invalid.")

    if RpLightGetFlags(pRpLight) & (rpLIGHTLIGHTWORLD | rpLIGHTLIGHTATOMICS):
        if RpLightGetType(pRpLight) == rpLIGHTAMBIENT or RpLightGetType(pRpLight) == rpLIGHTDIRECTIONAL:
            AddRpLightList(m_listRpLightRealLoadedStatic, pRpLight, pProxy)
        else:
            AddRpLightList(m_listRpLightRealLoaded, pRpLight, pProxy)
    else:
        RpWorldAddLight(CNtlPLGlobal.m_pRpWorld, pRpLight)
        if RpLightGetType(pRpLight) == rpLIGHTAMBIENT or RpLightGetType(pRpLight) == rpLIGHTDIRECTIONAL:
            AddRpLightList(m_listRpLightDummyLoadedStatic, pRpLight, pProxy)
        else:
            AddRpLightList(m_listRpLightDummyLoaded, pRpLight, pProxy)

def RequestDestroyRpLight(self, pRpLight) -> None:
    DBO_ASSERT(pRpLight, "Parameter invalid.")

    if RpLightGetWorld(pRpLight):
        RpWorldRemoveLight(RpLightGetWorld(pRpLight), pRpLight)

    RemoveRpLightList(m_listRpLight, pRpLight)
    RemoveRpLightList(m_listRpLightStandBy, pRpLight)

    RemoveRpLightList(m_listRpLightRealLoaded, pRpLight)
    RemoveRpLightList(m_listRpLightDummyLoaded, pRpLight)

    RemoveRpLightList(m_listRpLightRealLoadedStatic, pRpLight)
    RemoveRpLightList(m_listRpLightDummyLoadedStatic, pRpLight)

def AddRpLightList(self, listRpLight, pRpLight, pProxy) -> "RwBool":
    DBO_ASSERT(pRpLight, "Parameter invalid.")

    it: "RPLIGHT_LIST_IT" = None
    if FindRpLightList(listRpLight, pRpLight, it):
        return False
    if RpLightGetType(pRpLight) == rpLIGHTAMBIENT or RpLightGetType(pRpLight) == rpLIGHTDIRECTIONAL:
        listRpLight.push_front(SRpLightData(pRpLight, pProxy))
    else:
        listRpLight.push_back(SRpLightData(pRpLight, pProxy))
    return True

def RemoveRpLightList(self, listRpLight, pRpLight) -> "RwBool":
    DBO_ASSERT(pRpLight, "Parameter invalid.")

    it: "RPLIGHT_LIST_IT" = None
    if not FindRpLightList(listRpLight, pRpLight, it):
        return False
    listRpLight.erase(it)
    return True

def FindRpLightList(self, listRpLight, pRpLight, it) -> "RwBool":
    DBO_ASSERT(pRpLight, "Parameter invalid.")

    it = listRpLight.begin()
    while it != listRpLight.end():
        sRpLightData = *it
        if sRpLightData.pRpLight == pRpLight:
            return True
        it += 1
    return False

def DistRpLightList(self, listRpLight) -> None:
    it = listRpLight.begin()
    while it != listRpLight.end():
        sRpLightData = *it
        sRpLightData.CalcDistance(RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))))
        it += 1

def Compare_RpLight_Dist(dataL, dataR) -> "bool":
    # 	if (dataL.fDistance != RwRealMINVAL && dataR.fDistance != RwRealMINVAL)
    # 	{
    #  		return (dataL.fDistance < dataR.fDistance);
    # 	}
    # 	else if (dataL.fDistance == RwRealMINVAL && dataR.fDistance != RwRealMINVAL)
    # 	{
    # 		return true;
    # 	}
    # 	return false;

    if dataL.pProxy.GetLightValue() != RwRealMINVAL and dataR.pProxy.GetLightValue() != RwRealMINVAL:
        return (dataL.pProxy.GetLightValue() < dataR.pProxy.GetLightValue())
    elif dataL.pProxy.GetLightValue() == RwRealMINVAL and dataR.pProxy.GetLightValue() != RwRealMINVAL:
        return True
    return False

def SortRpLightList(self, listRpLight) -> None:
    listRpLight.sort(Compare_RpLight_Dist)

def AddRpLight(self, sRpLightData) -> "RwBool":
    if RpLightGetWorld(sRpLightData.pRpLight):
        return True
    RpWorldAddLight(CNtlPLGlobal.m_pRpWorld, sRpLightData.pRpLight)
    if sRpLightData.pProxy:
        sRpLightData.pProxy.OnAddRpLight(sRpLightData.pRpLight)

    return True

def RemoveRpLight(self, sRpLightData) -> "RwBool":
    if not RpLightGetWorld(sRpLightData.pRpLight):
        return True
    RpWorldRemoveLight(RpLightGetWorld(sRpLightData.pRpLight), sRpLightData.pRpLight)
    if sRpLightData.pProxy:
        sRpLightData.pProxy.OnRemoveRpLight(sRpLightData.pRpLight)
    return True

def UpdateRpLightList(self, listRpLight, fElapsed) -> None:
    listTemp = listRpLight

    it = listTemp.begin()
    while it != listTemp.end():
        sRpLightData = *it
        if sRpLightData.pProxy:
            sRpLightData.pProxy.OnUpdate(sRpLightData.pRpLight, fElapsed)
        it += 1

def RenderRpLightList(self, listRpLight) -> None:
    listTemp = listRpLight

    it = listTemp.begin()
    while it != listTemp.end():
        sRpLightData = *it
        if sRpLightData.pProxy:
            sRpLightData.pProxy.OnRender(sRpLightData.pRpLight)
        it += 1

def RtIntersectionAtomic(pIntersection, pCollTriangle, distance, data) -> "RpCollisionTriangle":
    fDist = data
    if *fDist - distance > 0.0001:
        *fDist = distance

    return pCollTriangle

def PickLightMode(self, sLightModeData, fDist) -> "RwBool":
    ScreenPos: "RwV2d" = None
    ScreenPos.x = dGET_MOUSE().GetPosClicked().x
    ScreenPos.y = dGET_MOUSE().GetPosClicked().y

    intersection: "RpIntersection" = None
    intersection.type = rpINTERSECTLINE

    RwCameraCalcPixelRay(CNtlPLGlobal.m_RwCamera, intersection.t.line, ScreenPos)

    RwMatrix mat, matTemp
    RwV3d vFront, vLeft, vUp

    RwMatrixRotate(matTemp, CNtlPLGlobal.m_vYAxisV3, sLightModeData.vRotation.y, rwCOMBINEREPLACE)
    RwV3dTransformVector(vFront, CNtlPLGlobal.m_vZAxisV3, matTemp)
    RwV3dTransformVector(vLeft, CNtlPLGlobal.m_vXAxisV3, matTemp)

    RwMatrixRotate(matTemp, vLeft, sLightModeData.vRotation.x, rwCOMBINEREPLACE)
    RwV3dTransformVector(vFront, vFront, matTemp)
    RwV3dTransformVector(vUp, CNtlPLGlobal.m_vYAxisV3, matTemp)

    RwMatrixRotate(matTemp, CNtlPLGlobal.m_vZAxisV3, sLightModeData.vRotation.z, rwCOMBINEREPLACE)
    RwV3dTransformVector(vLeft, vLeft, matTemp)
    RwV3dTransformVector(vFront, vFront, matTemp)

    RwMatrixSetIdentity(mat)
    RwMatrixRotate(mat, CNtlPLGlobal.m_vYAxisV3, sLightModeData.vRotation.y, rwCOMBINEREPLACE)
    RwMatrixRotate(mat, vLeft, sLightModeData.vRotation.x, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(mat, vFront, sLightModeData.vRotation.z, rwCOMBINEPOSTCONCAT)
    RwMatrixTranslate(mat, sLightModeData.vPosision, rwCOMBINEPOSTCONCAT)

    RwFrameTransform(RpAtomicGetFrame(m_pAtomicCtlPt), mat, rwCOMBINEREPLACE)

    fDistTemp = RwRealMAXVAL
    if RpAtomicForAllIntersections(m_pAtomicCtlPt, intersection, RtIntersectionAtomic, fDistTemp):
        if fDistTemp == RwRealMAXVAL:
            return False

        vTemp: "RwV3d" = None
        RwV3dSubMacro( vTemp, intersection.t.line.end, intersection.t.line.start)
        RwV3dScale(vTemp, vTemp, fDistTemp)
        fDistTemp = RwV3dLength(vTemp)
        if fDistTemp < fDist:
            fDist = fDistTemp
            return True

    return False

def RenderLightMode(self, sLightModeData, bPick) -> None:
    # RwMatrix	mat, matTemp;
    # RwV3d		vFront, vLeft, vUp;
    #
    # RwMatrixRotate(&matTemp, &CNtlPLGlobal::m_vYAxisV3, sLightModeData.vRotation.y, rwCOMBINEREPLACE);
    # RwV3dTransformVector(&vFront, &CNtlPLGlobal::m_vZAxisV3, &matTemp);
    # RwV3dTransformVector(&vLeft, &CNtlPLGlobal::m_vXAxisV3, &matTemp);
    #
    # RwMatrixRotate(&matTemp, &vLeft, sLightModeData.vRotation.x, rwCOMBINEREPLACE);
    # RwV3dTransformVector(&vFront, &vFront, &matTemp);
    # RwV3dTransformVector(&vUp, &CNtlPLGlobal::m_vYAxisV3, &matTemp);
    #
    # RwMatrixRotate(&matTemp, &CNtlPLGlobal::m_vZAxisV3, sLightModeData.vRotation.z, rwCOMBINEREPLACE);
    # RwV3dTransformVector(&vLeft, &vLeft, &matTemp);
    # RwV3dTransformVector(&vFront, &vFront, &matTemp);
    #
    # RwMatrixSetIdentity(&mat);
    # RwMatrixRotate(&mat, &CNtlPLGlobal::m_vYAxisV3, sLightModeData.vRotation.y, rwCOMBINEREPLACE);
    # RwMatrixRotate(&mat, &vLeft, sLightModeData.vRotation.x, rwCOMBINEPOSTCONCAT);
    # RwMatrixRotate(&mat, &vFront, sLightModeData.vRotation.z, rwCOMBINEPOSTCONCAT);
    # RwMatrixTranslate(&mat, &sLightModeData.vPosision, rwCOMBINEPOSTCONCAT);

    mat: "RwMatrix" = None
    RwMatrixSetIdentity(mat)
    RwMatrixRotate(mat, CNtlPLGlobal.m_vXAxisV3, sLightModeData.vRotation.x, rwCOMBINEREPLACE)
    RwMatrixRotate(mat, CNtlPLGlobal.m_vYAxisV3, sLightModeData.vRotation.y, rwCOMBINEPOSTCONCAT)
    RwMatrixTranslate(mat, sLightModeData.vPosision, rwCOMBINEPOSTCONCAT)

    BeginFogState(False)
    BeginLightState(False)

    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

    rgbaColor: "RwRGBA" = None
    RwRGBAFromRwRGBAReal(rgbaColor, sLightModeData.rgbafColor)
    rgbaColor.alpha = 128
    RenderGeometryArrow(mat, rgbaColor, 0.5, False)

    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

    rgbaColor.alpha = 255
    if not bPick:
        rgbaColor.red = 128
        rgbaColor.green = 128
        rgbaColor.blue = 128
    pGeometry = RpAtomicGetGeometry(m_pAtomicCtlPt)
    for i in range(0, RpGeometryGetNumMaterials(pGeometry)):
        pMaterial = RpGeometryGetMaterial(pGeometry, i)
        RpMaterialSetColor(pMaterial, rgbaColor)
    RwFrameTransform(RpAtomicGetFrame(m_pAtomicCtlPt), mat, rwCOMBINEREPLACE)

    uiFlags = RpGeometryGetFlags(pGeometry)
    RpGeometrySetFlags(pGeometry, ((uiFlags | rpGEOMETRYMODULATEMATERIALCOLOR) & ~(rpGEOMETRYLIGHT)))
    RpAtomicRender(m_pAtomicCtlPt)
    RpGeometrySetFlags(pGeometry, uiFlags)

    EndLightState()
    EndFogState()
