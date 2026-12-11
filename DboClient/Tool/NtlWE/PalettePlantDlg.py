# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PalettePlantDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PalettePlantDlg.cpp` (355 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PalettePlantDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from PalettePlantDlg import *  # noqa: F403 (it is fine)

from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)
from NtlPLPlantProperty import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLPlant import *  # noqa: F403 (it is fine)

dPLANT_MAX_IN_SECTOR = 100

# CPalettePlantDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPalettePlantDlg::IDD, pParent)
        def m_strNumMin(_T) -> ",":
            def m_strNumMax(_T) -> ",":
                def m_strScaleMin(_T) -> ",":
                    def m_strScaleMax(_T) -> ",":
                        def m_strRotationTerrain(_T) -> ",":
                            def m_strBrushSize(_T) -> ",":
                                def m_strClipDistance(_T) -> ",":
                                    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_PLANT_SET_LISTBOX, m_PlantSetList)
    DDX_Text(pDX, IDC_NUM_MIN, m_strNumMin)
    DDX_Text(pDX, IDC_NUM_MAX, m_strNumMax)
    DDX_Text(pDX, IDC_SCALE_MIN, m_strScaleMin)
    DDX_Text(pDX, IDC_SCALE_MAX, m_strScaleMax)
    DDX_Text(pDX, IDC_ROTATION_TERRAIN, m_strRotationTerrain)
    DDX_Control(pDX, IDC_PLANT_SET_RES_LISTBOX, m_PlantSetResList)
    DDX_Control(pDX, IDC_BRUSH_SIZE_SLIDER, m_BrushSizeSlider)
    DDX_Text(pDX, IDC_BRUSH_SIZE, m_strBrushSize)
    DDX_Control(pDX, IDC_CLIP_DISTANCE_SLIDER, m_ClipDistanceSlider)
    DDX_Text(pDX, IDC_CLIP_DISTANCE, m_strClipDistance)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_LBN_SELCHANGE(arg0, OnLbnSelchangePlantSetListbox):
        def ON_BN_CLICKED(arg0, OnBnClickedRefresh):
            def ON_WM_HSCROLL():
                def END_MESSAGE_MAP():


                    # CPalettePlantDlg 메시지 처리기입니다.

                    def WindowProc(self, message, wParam, lParam) -> "LRESULT":
                        match message:
                            case WM_CLOSE:
                                dGET_CUR_PALETTE() = ePM_PLANT
                                dGETHDL().DeleteAllPaletteDummies()
                                break

                        return CDialog.WindowProc(message, wParam, lParam)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    # windows messages
    if pMsg.message == WM_KEYDOWN:
        match pMsg.wParam:
            case VK_ESCAPE:
                return True
                break
            case VK_RETURN:
                if pMsg.hwnd == GetDlgItem(IDC_BRUSH_SIZE).m_hWnd:
                    UpdateData(True)

                    SetBrushSize(RwReal(.atof(m_strBrushSize.GetBuffer(0))))
                elif pMsg.hwnd == GetDlgItem(IDC_CLIP_DISTANCE).m_hWnd:
                    UpdateData(True)

                    SetClipDistance(RwReal(.atof(m_strClipDistance.GetBuffer(0))))
                return True
                break
            case _:
                break

    return CDialog.PreTranslateMessage(pMsg)

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    m_BrushSizeSlider.SetRange(1, 100)
    m_ClipDistanceSlider.SetRange(0, 512)

    return True

def InitializeWorldData(self) -> None:
    UpdateData(True)
    m_PlantSetList.ResetContent()


    pMgr = dGETMGR()
    pProperty = CNtlPLPlantProperty(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_PLANT, NTL_PLEN_PLANT))

    if not pProperty:
        return

    mapProperty = pProperty.m_mapProperty
    for y in :PROPERTY_MAP_IT it = mapProperty.begin(); it != mapProperty.end(); it += 1:
        iIdx = it.first
        sProp = it.second

        m_PlantSetList.SetItemData(m_PlantSetList.AddString(sProp.strName.c_str()), iIdx)

    SetBrushSize(dGET_WORLD_PARAM().NumBrushRadiusInTile)
    SetClipDistance(GetSceneManager().GetPlant().GetClipDistance())
    SelectPlantSet(m_PlantSetList.GetItemData(0))

    UpdateData(False)

def OnLbnSelchangePlantSetListbox(self) -> None:
    SelectPlantSet(m_PlantSetList.GetItemData(m_PlantSetList.GetCurSel()))

def SelectPlantSet(self, iIdx) -> None:
    if iIdx == -1:
        return

    pProperty = CNtlPLPlantProperty(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_PLANT, NTL_PLEN_PLANT))
    if pProperty:
        mapProperty = pProperty.m_mapProperty
        it = mapProperty.find(iIdx)
        if it != mapProperty.end():
            sProp = it.second

            m_strNumMin.Format("%d", sProp.iNumMin)
            m_strNumMax.Format("%d", sProp.iNumMax)
            m_strScaleMin.Format("%.1f", sProp.fScaleMin)
            m_strScaleMax.Format("%.1f", sProp.fScaleMax)

            if sProp.bIsRotationTerrain:
                m_strRotationTerrain = "TRUE"
            else:
                m_strRotationTerrain = "FALSE"

            m_PlantSetResList.ResetContent()
            for i in range(0, sProp.vecstrResourceName.size()):
                m_PlantSetResList.AddString(sProp.vecstrResourceName.at(i).c_str())
            m_PlantSetList.SetCurSel(iIdx)
    UpdateData(False)

def OnBnClickedRefresh(self) -> None:
    doc: "CNtlXMLDoc" = None
    doc.Create()
    if doc.Load(".\\script\\PlantProperty.xml") == False:
        .AfxMessageBox("plant property load failed")
        return

    chBuffer = [0,]
    pList = doc.SelectNodeList((char*)"/plant_property/set_element")

    lNum: "long" = None
    pList.get_length(lNum)

    if pList:
        pList.Release()
        pList = None

    doc.Destroy()

    pPlantProperty = CNtlPLPlantProperty(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_PLANT, NTL_PLEN_PLANT))

    if not pPlantProperty:
        .AfxMessageBox("plant property invalid")
        return
    if lNum != pPlantProperty.m_mapProperty.size():
        .AfxMessageBox("plant property, set size is not same")
        return

    for i in range(0, 49):
        if dGETMGR().IsFieldLoaded(dGETMGR().m_Fields7x7[1][i]):
            dGETMGR().DeleteFieldInMemory(dGETMGR().m_Fields7x7[1][i], False)

    CNtlPLPropertyContainer.GetInstance().ReloadPlant()
    GetSceneManager().GetPlant().SetProperty(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_PLANT, NTL_PLEN_PLANT))

    for i in range(0, 49):
        dGETMGR().CreateFields(dGETMGR().m_Fields7x7[1][i])
    InitializeWorldData()

def OnHScroll(self, nSBCode, nPos, pScrollBar) -> None:
    UpdateData(True)

    SetBrushSize(RwReal(m_BrushSizeSlider.GetPos()))
    SetClipDistance(RwReal(m_ClipDistanceSlider.GetPos()))
    CDialog.OnHScroll(nSBCode, nPos, pScrollBar)

def SetBrushSize(self, fSize) -> None:
    CLAMP(fSize, 1.0, 100.0)
    dGET_WORLD_PARAM().NumBrushRadiusInTile = fSize
    m_BrushSizeSlider.SetPos(int(fSize))
    m_strBrushSize.Format("%.1f", fSize)

    UpdateData(False)

def SetClipDistance(self, fClipDistance) -> None:
    CLAMP(fClipDistance, 0.0, 512.0)
    m_ClipDistanceSlider.SetPos(int(fClipDistance))
    m_strClipDistance.Format("%.1f", fClipDistance)
    GetSceneManager().GetPlant().SetClipDistance(fClipDistance)
    UpdateData(False)

def OnWork(self, vCenter, fRadius, bIsCreate) -> None:
    pMgr = dGETMGR()
    pFields = CNtlWorldField(pMgr.GetFields())
    vecNeighborFields: "list" = None

    pMgr.GetNeighborFields(pMgr.GetFieldIdx(vCenter), vecNeighborFields)
    vecNeighborFields.push_back(pMgr.GetFieldIdx(vCenter))

    fWorldSectorTileSizeHalf = (dGET_WORLD_PARAM().WorldSectorTileSize / 2)
    sphere: "RwSphere" = None
    sphere.radius = fWorldSectorTileSizeHalf
    sphere.center.y = 0.0

    for i in range(0, g_vecVisibleSectors.size()):
        iTileIdx = 0
        RwV3d vSPos, vEPos
        pSector = &pMgr.m_pSectors[g_vecVisibleSectors.at(i)]

        # 		if (GetSceneManager()->GetActiveWorldType() == AW_HEGITHFIELD)
        # 		{
        # 			vSPos.x = pSector->m_pWorldSector->boundingBox.inf.x;
        # 			vSPos.z = pSector->m_pWorldSector->boundingBox.inf.z;
        # 			vEPos.x = pSector->m_pWorldSector->boundingBox.sup.x;
        # 			vEPos.z = pSector->m_pWorldSector->boundingBox.sup.z;
        # 		}
        # 		else
        # 		{
        fSectorHalfSize = RwReal(dGET_WORLD_PARAM().WorldSectorSize / 2)

        vSPos.x = pSector.DatumPoint.x - fSectorHalfSize
        vSPos.z = pSector.DatumPoint.z - fSectorHalfSize
        vEPos.x = pSector.DatumPoint.x + fSectorHalfSize
        vEPos.z = pSector.DatumPoint.z + fSectorHalfSize
        #		}

        while True:  # was: for(int z = (RwInt32)(vSPos.z + fWorldSectorTileSizeHalf); z < (RwInt32)vEPos.z; z += dGET_WORLD_PARAM()->WorldSectorTileSize)  TODO(snake): figure out what this loop does
            sphere.center.z = z
            while True:  # was: for(int x = (RwInt32)(vSPos.x + fWorldSectorTileSizeHalf); x < (RwInt32)vEPos.x; x += dGET_WORLD_PARAM()->WorldSectorTileSize)  TODO(snake): figure out what this loop does
                sphere.center.x = x

                if (sphere.center.x - vCenter.x) * (sphere.center.x - vCenter.x) + (sphere.center.z - vCenter.z) * (sphere.center.z - vCenter.z) <= (dGET_WORLD_PARAM().NumBrushRadiusInTile + sphere.radius) * (dGET_WORLD_PARAM().NumBrushRadiusInTile + sphere.radius):
                    if bIsCreate:
                        GetSceneManager().GetPlant().OnCreate(pSector, iTileIdx, m_PlantSetList.GetItemData(m_PlantSetList.GetCurSel()))
                    else:
                        GetSceneManager().GetPlant().OnDelete(pSector, iTileIdx)

                iTileIdx += 1
    # Plant는 Update Tick을 가지고 있기 때문에 지워진 객체에 대한 정보 갱신을 위하여 여기서 수동적으로 Update를 해준다.
    if bIsCreate:
        for i in range(0, g_vecVisibleSectors.size()):
            GetSceneManager().GetPlant().OnObjectCount(pMgr.m_pSectors[g_vecVisibleSectors.at(i)], dPLANT_MAX_IN_SECTOR)
    GetSceneManager().GetPlant().Update(999.0)
