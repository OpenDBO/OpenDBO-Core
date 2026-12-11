# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PathMeshFindDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PathMeshFindDlg.cpp` (2139 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)

from NtlWorldInterface import *  # noqa: F403 (it is fine)

from FieldUIManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWeControlUi import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

from NtlWorldSectorInfo import *  # noqa: F403 (it is fine)

from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)

from CameraAttrDlg import *  # noqa: F403 (it is fine)
from PathMeshFindDlg import *  # noqa: F403 (it is fine)

from ProgressWnd import *  # noqa: F403 (it is fine)
from NtlWEUtil import *  # noqa: F403 (it is fine)

from NtlConvexHull import *  # noqa: F403 (it is fine)

from NtlWorldPathEngineManager import *  # noqa: F403 (it is fine)

from NtlPLObjectProperty import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPathMeshFindDlg::IDD, pParent)
        #,m_pRwTexture(NULL)
        ,m_pRwImage(None)

def __del__(self):
    # 	if (m_pRwTexture)
    # 	{
    # 		GetNtlResourceManager()->UnLoadTexture(m_pRwTexture);
    # 		m_pRwTexture = NULL;
    # 	}
    if m_pRwImage:
        RwImageDestroy(m_pRwImage)
        m_pRwImage = None


def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_SEARCH_LIST, m_listSearch)
    DDX_Control(pDX, IDC_CHECK_NAVI_MESH, m_BtnNaviMesh)
    DDX_Control(pDX, IDC_CHECK_OBS_MESH, m_BtnObsMesh)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    #ON_BN_CLICKED(IDC_BTN_SEARCH, &CPathMeshFindDlg::OnBnClickedBtnSearch)
    def ON_BN_CLICKED(arg0, OnBnClickedBtnPortal):
        def ON_BN_CLICKED(arg0, OnBnClickedBtnSearchRot):
            def ON_BN_CLICKED(arg0, OnBnClickedBtnSearchArea):
                def ON_BN_CLICKED(arg0, OnBnClickedBtnObsException):
                    def ON_BN_CLICKED(arg0, OnBnClickedBtnImport):
                        def END_MESSAGE_MAP():


                            # CFieldSearchDlg 占쌨쏙옙占쏙옙 처占쏙옙占쏙옙占쌉니댐옙.

                            def PreTranslateMessage(self, pMsg) -> "BOOL":
                                # prevent keys; escape, return
                                if pMsg.message == WM_KEYDOWN:
                                    match pMsg.wParam:
                                        case VK_ESCAPE:
                                            return True
                                            break
                                        case VK_RETURN:
                                            return True
                                            break
                                        case _:
                                            break

                                return CDialog.PreTranslateMessage(pMsg)

import fstream  # surely this is on PyPI

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    m_listSearch.InsertColumn(ESEARCHLIST_NAME, "Name", LVCFMT_CENTER, 80)
    m_listSearch.InsertColumn(ESEARCHLIST_POS_X, "Pos.X", LVCFMT_CENTER, 80)
    m_listSearch.InsertColumn(ESEARCHLIST_POS_Y, "Pos.Y", LVCFMT_CENTER, 80)
    m_listSearch.InsertColumn(ESEARCHLIST_POS_Z, "Pos.Z", LVCFMT_CENTER, 80)
    m_listSearch.SetExtendedStyle(LVS_EX_GRIDLINES | LVS_EX_FULLROWSELECT)


    acPath = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    acBuffer = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]

    GetCurrentDirectory(NTL_MAX_DIR_PATH, acPath)
    # Exception Name
    ifs: "std.ifstream" = None
    ifs.open("Tool\\Saber\\Script\\NaviMeshFindExc.txt")
    if ifs:
        while not ifs.eof():
            ifs.getline(acBuffer, NTL_MAX_DIR_PATH)
            m_vecExceptionList.push_back(acBuffer)
        ifs.close()
    SetCurrentDirectory(acPath)

    return True

def OnSortData(self, _Index) -> "RwBool":
    pLc = GetDlgItem(IDC_SEARCH_LIST)
    totItems = pLc.GetItemCount()

    # Callback Item Setting
    for i in range(0, totItems):
        dw = pLc.GetItemData(i)
        txt = pLc.GetItemText(i, _Index)

        pLc.SetItemData(i, (CSortData(txt, dw)))

    if _Index == 0:
        pLc.SortItems(StringCompare, m_AscendingSortFlags[_Index])
    else:
        pLc.SortItems(NumberCompare, m_AscendingSortFlags[_Index])

    for i in range(0, totItems):
        pItem = (pLc.GetItemData(i))
        ASSERT(pItem)

        pLc.SetItemData(i, pItem.m_dw)

        del pItem

    return True

def IsInString(self, pSrc, pCmp) -> "RwBool":

    strSrc = pSrc
    strCmp = pCmp

    iLenSrc = strSrc.GetLength()
    iLenCmp = strCmp.GetLength()

    strSrc.MakeUpper()
    strCmp.MakeUpper()

    iPos = strSrc.Find(strCmp.GetBuffer())
    while iPos != -1 and iPos <= iLenSrc - iLenCmp:
        if strSrc.Mid(iPos, iLenCmp) == strCmp:
            return True
        iPos = strSrc.Find(strCmp.GetBuffer(), iPos)

    return False

def AddSearchList(self, pcName, pvPos) -> None:
    strData = [None] * ESEARCHLIST_NUM  # was CString[ESEARCHLIST_NUM]

    strData[ESEARCHLIST_NAME].Format("%s", pcName)
    strData[ESEARCHLIST_POS_X].Format("%.2f", pvPos.x)
    strData[ESEARCHLIST_POS_Y].Format("%.2f", pvPos.y)
    strData[ESEARCHLIST_POS_Z].Format("%.2f", pvPos.z)

    lvi: "LVITEM" = None
    lvi.mask = LVIF_TEXT
    lvi.iItem = m_listSearch.GetItemCount()
    lvi.iImage = 0
    for i in range(0, ESEARCHLIST_NUM):
        lvi.iSubItem = i
        lvi.pszText = (strData[i].GetBuffer())
        if i == ESEARCHLIST_NAME:
            m_listSearch.InsertItem(lvi)
        else:
            m_listSearch.SetItem(lvi)

def OnBnClickedBtnPortal(self) -> None:
    iItem = m_listSearch.GetSelectionMark()

    if iItem != -1:
        vPortal: "RwV3d" = None
        vPortal.x = RwReal(atof(m_listSearch.GetItemText(iItem, ESEARCHLIST_POS_X).GetBuffer()))
        vPortal.y = RwReal(atof(m_listSearch.GetItemText(iItem, ESEARCHLIST_POS_Y).GetBuffer()))
        vPortal.z = RwReal(atof(m_listSearch.GetItemText(iItem, ESEARCHLIST_POS_Z).GetBuffer()))

        GetSceneManager().GetWorld().SetPortalPosition(vPortal)

        CNtlWeControlUi.GetInstance().SetActiveWeController(dGETAPP().GetNtlGameCamera())
        dGETFRM().m_pCameraPortal.SetCurCamMode(0)

        (AfxGetMainWnd()).OnPaletteOrnament()
        dGETAPP().Update(0.0, 0.0)

        iSectorIdx = dGETMGR().GetSectorIdx(vPortal)
        if iSectorIdx:
            pSector = &dGETMGR().m_pSectors[iSectorIdx]
            for i in range(0, pSector.m_vecNtlPLEntityOrnament.size()):
                if m_listSearch.GetItemText(iItem, ESEARCHLIST_NAME) == pSector.m_vecNtlPLEntityOrnament[i].GetName():
                    if RwV3dLength(&(vPortal - pSector.m_vecNtlPLEntityOrnament[i].GetPosition())) < 0.01:
                        dGETHDL().AddSelectedObject(pSector.m_vecNtlPLEntityOrnament[i])

def OnLvnColumnClickList(self, pNMHDR, pResult) -> None:
    pNMLV = LPNMLISTVIEW(pNMHDR)

    if not OnSortData(pNMLV.iSubItem):
        return

    m_AscendingSortFlags[pNMLV.iSubItem] = not m_AscendingSortFlags[pNMLV.iSubItem]

    *pResult = 0

def GetWorldObject(self, iFieldIdx, cbObject, pData) -> None:
    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("fields")
    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", iFieldIdx)
    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)

    FileMem: "CFileMem" = None
    pFileMemPos = None

    FileMem.Load(dGET_WORLD_PARAM().WorldChar64Buf, "rb")

    pFileMemPos = FileMem.GetDat()
    #pFileMemPos = CNtlWorldFileMemAccessor::GetSPosOfMaterial(FileMem.GetDat());
    for iSectorCount in range(0, 4):
        pFileMemPos = GetNtlWorldSectorInfo().SectorMaterialSkipToFileMem(pFileMemPos)
        pFileMemPos = GetNtlWorldSectorInfo().SectorHeightfieldSkipToFileMem(pFileMemPos)
        pFileMemPos = GetNtlWorldSectorInfo().SectorPrelightsSkipToFileMem(pFileMemPos)

        iNum: "RwInt32" = None
        cName = [None] * 128  # was RwChar[128]
        RwV3d vPos, vScale, vRot

        CopyMemory(iNum, pFileMemPos, len(RwInt32))
        pFileMemPos += len(RwInt32)
        for i in range(0, iNum):
            # Obj. Name
            CopyMemory(cName, pFileMemPos, len(RwChar) * 128)
            pFileMemPos += len(RwChar) * 128

            # Scaling
            CopyMemory(vScale, pFileMemPos, len(RwV3d))
            pFileMemPos += len(RwV3d)

            # Rotation
            CopyMemory(vRot, pFileMemPos, len(RwV3d))
            pFileMemPos += len(RwV3d)

            # Translation
            CopyMemory(vPos, pFileMemPos, len(RwV3d))
            pFileMemPos += len(RwV3d)

            uiObjectType: "RwUInt32" = None
            CopyMemory(uiObjectType, pFileMemPos, len(RwUInt32))
            pFileMemPos += len(RwUInt32)

            if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
                # Object Propperty Range
                iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
                (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
                len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
                (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)

                pFileMemPos += iPropertyRange

            # Trigger Obj Serial Id
            pFileMemPos += len(RwUInt32)
            # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
            # Object serial Id
            pFileMemPos += len(RwUInt32)
            # #endif

            # Obj. Name Index
            pFileMemPos += len(DWORD)

            # Visibility Distance
            pFileMemPos += len(RwReal)

            # enable trigger : enable selection : enable alterable : enable portal : enable path engine collision : enable shadowprop
            pFileMemPos += (len(RwBool)) + (len(RwBool)) + (len(RwBool)) + (len(RwBool)) + (len(RwBool)) + (len(RwBool))

            # Project Shadow
            iPSAtomicCnt = 0
            CopyMemory(iPSAtomicCnt, pFileMemPos, len(RwInt32))
            pFileMemPos += len(RwInt32)
            for j in range(0, iPSAtomicCnt):
                # Map name
                pFileMemPos += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

                # Frustum view window extent
                pFileMemPos += (len(RwReal))

                # Light matrices
                pFileMemPos += (len(RwMatrix))

                # Map size
                iSize = 0
                CopyMemory(iSize, pFileMemPos, len(RwInt32))
                pFileMemPos += (len(RwInt32))

                # Map
                pFileMemPos += (len(DWORD) * iSize * iSize)

            # milepost
            bMilePost: "RwBool" = None
            CopyMemory(bMilePost, pFileMemPos, len(RwBool))
            pFileMemPos += len(RwBool)

            if bMilePost:
                pFileMemPos += len(RwUInt32)

            (self.*cbObject)(cName, vScale, vRot, vPos, pData)

        pFileMemPos = GetNtlWorldSectorInfo().SectorWaterSkipToFileMem(pFileMemPos)
        pFileMemPos = GetNtlWorldSectorInfo().SectorShadowSkipToFileMem(pFileMemPos)
        pFileMemPos = GetNtlWorldSectorInfo().SectorEffectSkipToFileMem(pFileMemPos)
        pFileMemPos = GetNtlWorldSectorInfo().SectorSoundEffectSkipToFileMem(pFileMemPos)
        pFileMemPos = GetNtlWorldSectorInfo().SectorCullSkipToFileMem(pFileMemPos)
        pFileMemPos = GetNtlWorldSectorInfo().SectorTileTransparencySkipToFileMem(pFileMemPos)
        pFileMemPos = GetNtlWorldSectorInfo().SectorShoreLineSkipToFileMem(pFileMemPos)
        pFileMemPos = GetNtlWorldSectorInfo().SectorDecalSkipToFileMem(pFileMemPos)
        pFileMemPos = GetNtlWorldSectorInfo().SectorPlantSkipToFileMem(pFileMemPos)
        pFileMemPos = GetNtlWorldSectorInfo().SectorWorldLightSkipToFileMem(pFileMemPos)
        pFileMemPos = GetNtlWorldSectorInfo().SectorOccluderSkipToFileMem(pFileMemPos)
        pFileMemPos = GetNtlWorldSectorInfo().SectorHeatHazeObjectSkipToFileMem(pFileMemPos)
        pFileMemPos = GetNtlWorldSectorInfo().SectorLightObjectSkipToFileMem(pFileMemPos)
        pFileMemPos = GetNtlWorldSectorInfo().SectorDojoSkipToFileMem(pFileMemPos)

    FileMem.Free()
    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

def OnBnClickedBtnSearchRot(self) -> None:
    m_listSearch.DeleteAllItems()

    CProgressWnd WndProgress(self, "Search Dialog")
    acText = [None] * 256  # was char[256]

    WndProgress.GoModal()
    WndProgress.SetRange(0, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum)
    for i in range(0, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum):
        .sprintf_s(acText, 256, "%d / %d fields Searching", i, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum)
        WndProgress.SetText(acText)

        GetWorldObject(i, CPathMeshFindDlg.SearchRot, None)

        WndProgress.StepIt()
        WndProgress.PeekAndPump()

def OnBnClickedBtnSearchArea(self) -> None:
    m_listSearch.DeleteAllItems()

    CProgressWnd WndProgress(self, "Search Dialog")
    acText = [None] * 256  # was char[256]

    WndProgress.GoModal()
    WndProgress.SetRange(0, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum)

    acTemp = [None] * 256  # was char[256]
    GetDlgItemText(IDC_EDIT_SIZE, acTemp, 256)
    fSize = RwReal(.atof(acTemp))
    for i in range(0, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum):
        .sprintf_s(acText, 256, "%d / %d fields Searching", i, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum)
        WndProgress.SetText(acText)

        GetWorldObject(i, CPathMeshFindDlg.SearchArea, fSize)

        WndProgress.StepIt()
        WndProgress.PeekAndPump()

def OnBnClickedBtnObsException(self) -> None:
    if not CNtlWorldPathEngineManager.GetInstance().GetPathEngineMode():
        AfxMessageBox("Sorry... Use PathEngineMode.")
        GetDlgItem(IDC_BTN_OBS_EXCEPTION).EnableWindow(False)
        return

    dict mapPE

    CProgressWnd WndProgress(self, "Search Dialog")
    acText = [None] * 256  # was char[256]

    WndProgress.GoModal()
    WndProgress.SetRange(0, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum)

    for i in range(0, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum):
        .sprintf_s(acText, 256, "%d / %d fields Searching", i, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum)
        WndProgress.SetText(acText)

        GetWorldObject(i, CPathMeshFindDlg.ObsException, mapPE)

        WndProgress.StepIt()
        WndProgress.PeekAndPump()

    while not mapPE.empty():
        iIdx = mapPE.begin().first
        pList = mapPE.begin().second
        CNtlWorldPathEngineManager.GetInstance().SaveSwapFile(iIdx, pList)
        mapPE.erase(mapPE.begin())
        NTL_ARRAY_DELETE(pList)

    GetSceneManager().GetWorld().GetWorldFieldMgr().RefreshFieldAll()
    GetSceneManager().GetWorld().GetWorldFieldMgr().SetAnotherField()

def ObsException(self, pName, pvScale, pvRot, pvPos, pData) -> None:
    pProperty = CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_OBJECT, pName)
    if pProperty == None/* or not pProperty.IsNaviPress()*/:
        return

    vecNaviMesh: "list" = None
    vecObsMesh: "list" = None
    GetPathEngineMeshName(pName, vecNaviMesh, vecObsMesh)

    if vecObsMesh.empty():
        return

    for i in range(0, vecObsMesh.size()):
        acTempPath = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
        sprintf_s(acTempPath, NTL_MAX_DIR_PATH, "%s\\Tool\\ToolShareData\\NaviModel\\%s", dGET_WORLD_PARAM().CurWorkingFolderName, vecObsMesh.at(i).c_str())

        pRes = GetNtlResourceManager().LoadClump(acTempPath, "")
        DBO_ASSERT(pRes, "Resource load failed.")
        if pRes:
            pRpClump = pRes.GetClump()
            if pRpClump:
                SetClmupTransform(pRpClump, pvScale, pvRot, pvPos)

                vecConvexHull: "list" = None
                BuildClmupConvexHull(pRpClump, vecConvexHull)

                GenObsException(*((dict*)pData), vecConvexHull)
            GetNtlResourceManager().UnLoad(pRes)

def GenObsException(self, mapPE, vecConvexHull) -> None:
    rwBBox: "RwBBox" = None
    RwBBoxCalculate(rwBBox, vecConvexHull.front(), vecConvexHull.size())

    pWFMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    pPEMgr = CNtlWorldPathEngineManager.GetInstance()

    rwBBox.inf.x = RwReal((RwInt32(rwBBox.inf.x + dGET_WORLD_PARAM().WorldSizeHalf) / pPEMgr.GetChunkSize()) * pPEMgr.GetChunkSize() - dGET_WORLD_PARAM().WorldSizeHalf) + (pPEMgr.GetChunkSize() / 2)
    rwBBox.inf.z = RwReal((RwInt32(rwBBox.inf.z + dGET_WORLD_PARAM().WorldSizeHalf) / pPEMgr.GetChunkSize()) * pPEMgr.GetChunkSize() - dGET_WORLD_PARAM().WorldSizeHalf) + (pPEMgr.GetChunkSize() / 2)
    rwBBox.sup.x = RwReal((RwInt32(rwBBox.sup.x + dGET_WORLD_PARAM().WorldSizeHalf) / pPEMgr.GetChunkSize()) * pPEMgr.GetChunkSize() - dGET_WORLD_PARAM().WorldSizeHalf) + (pPEMgr.GetChunkSize() / 2)
    rwBBox.sup.z = RwReal((RwInt32(rwBBox.sup.z + dGET_WORLD_PARAM().WorldSizeHalf) / pPEMgr.GetChunkSize()) * pPEMgr.GetChunkSize() - dGET_WORLD_PARAM().WorldSizeHalf) + (pPEMgr.GetChunkSize() / 2)

    while True:  # was: for(RwReal z = rwBBox.inf.z; z <= rwBBox.sup.z; z += pPEMgr->GetChunkSize())  TODO(snake): figure out what this loop does
        while True:  # was: for(RwReal x = rwBBox.inf.x; x <= rwBBox.sup.x; x += pPEMgr->GetChunkSize())  TODO(snake): figure out what this loop does
            vPos: "RwV3d" = None
            vPos.x = x
            vPos.y = 0.0
            vPos.z = z
            if IsInConvexHull(vPos, vecConvexHull):
                SetPathEngineTileProperty(vPos, RwRealMAXVAL, mapPE)

def SetPathEngineTileProperty(self, vPos, fHeight, mapPE) -> None:
    pWFMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    pPEMgr = CNtlWorldPathEngineManager.GetInstance()
    iSectorIdx = pWFMgr.GetSectorIdx(vPos)

    if iSectorIdx == -1:
        return

    pHeightList = None
    dict.iterator it = mapPE.find(iSectorIdx)
    if it == mapPE.end():
        pHeightList = NTL_NEW RwReal [pPEMgr.GetChunkNum() * pPEMgr.GetChunkNum()]
        pPEMgr.LoadSwapFile(iSectorIdx, pHeightList)
        mapPE.insert(dict.value_type(iSectorIdx, pHeightList))
        pPEMgr.LoadSwapFile(iSectorIdx, pHeightList)
    else:
        pHeightList = it.second

    vPosS: "RwV3d" = None
    vPosS.x = pWFMgr.m_pSectors[iSectorIdx].DatumPoint.x - (dGET_WORLD_PARAM().WorldSectorSize / 2)
    vPosS.y = pWFMgr.m_pSectors[iSectorIdx].DatumPoint.y
    vPosS.z = pWFMgr.m_pSectors[iSectorIdx].DatumPoint.z - (dGET_WORLD_PARAM().WorldSectorSize / 2)

    iMoveCntX = RwInt32(abs(vPos.x - vPosS.x)) / pPEMgr.GetChunkSize()
    iMoveCntZ = RwInt32(abs(vPos.z - vPosS.z)) / pPEMgr.GetChunkSize()
    iDataPos = iMoveCntX + (iMoveCntZ * pPEMgr.GetChunkNum())

    pHeightList[iDataPos] = fHeight

def IsInConvexHull(self, vPos, vecConvexHull) -> "RwBool":
    for i in range(0, vecConvexHull.size()):
        vP1 = vecConvexHull.at(i)
        vP2 = vecConvexHull.at((i + 1 == vecConvexHull.size() ? 0 : i + 1))
        vP = vP2 - vP1

        vN: "RwV3d" = None
        RwV3dCrossProduct(vN, vP, CNtlPLGlobal.m_vYAxisV3)
        RwV3dNormalize(vN, vN)

        fDist = RwV3dDotProduct(vN, vPos)
        fD = - vN.x * vP1.x - vN.y * vP1.y - vN.z * vP1.z

        if fDist + fD >= 0:
            return False
    return True

def BuildClmupConvexHull(self, pRpClump, vecResult) -> None:
    vecPosList: "CNtlConvexHull.vecdef_POS_LIST" = None
    # atomicList is a circular list of the atomics since the x64 struct port
    pCurAtomic = pRpClump.atomicList

    if pCurAtomic:
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            pNext = pCurAtomic.next
            pCurGeometry = RpAtomicGetGeometry(pCurAtomic)
            pCurMorphTarget = RpGeometryGetMorphTarget(pCurGeometry, 0)
            pCurTriangle = RpGeometryGetTriangles(pCurGeometry)
            pCurVertices = RpMorphTargetGetVertices(pCurMorphTarget)
            pRwMatrix = RwFrameGetLTM(RpAtomicGetFrame(pCurAtomic))

            for i in range(0, RpGeometryGetNumTriangles(pCurGeometry)):
                pairPos: "CNtlConvexHull.pairdef_POS" = None
                vTemp: "RwV3d" = None

                RwV3dTransformPoint(vTemp, pCurVertices[pCurTriangle[i].vertIndex[0]], pRwMatrix)
                pairPos.first = vTemp.x
                pairPos.second = vTemp.z
                vecPosList.push_back(pairPos)

                RwV3dTransformPoint(vTemp, pCurVertices[pCurTriangle[i].vertIndex[1]], pRwMatrix)
                pairPos.first = vTemp.x
                pairPos.second = vTemp.z
                vecPosList.push_back(pairPos)

                RwV3dTransformPoint(vTemp, pCurVertices[pCurTriangle[i].vertIndex[2]], pRwMatrix)
                pairPos.first = vTemp.x
                pairPos.second = vTemp.z
                vecPosList.push_back(pairPos)

            pCurAtomic = pNext
        if not (pCurAtomic != pRpClump.atomicList): break  # end of do-while

    CNtlConvexHull ntlConvexHull(vecPosList); ntlConvexHull.BuildHull()
    pPairPos = ntlConvexHull.BeginHull()
    while pPairPos:
        vTemp: "RwV3d" = None
        vTemp.x = pPairPos.first
        vTemp.y = 0.0
        vTemp.z = pPairPos.second

        vecResult.push_back(vTemp)
        pPairPos = ntlConvexHull.NextHull()

def SearchRot(self, pName, pvScale, pvRot, pvPos, pData) -> None:
    vecNaviMesh: "list" = None
    vecObsMesh: "list" = None
    GetPathEngineMeshName(pName, vecNaviMesh, vecObsMesh)

    if m_BtnNaviMesh.GetCheck() and not vecNaviMesh.empty():
        if pvRot.x > 0.0 or pvRot.z > 0.0 or pvRot.x < 0.0 or pvRot.z < 0.0:
            AddSearchList(pName, pvPos)
            return
    if m_BtnObsMesh.GetCheck() and not vecObsMesh.empty():
        # for (int i = 0; i < (int)m_vecExceptionList.size(); ++i)
        # {
        # if (IsInString(pName, m_vecExceptionList.at(i).c_str()))
        # {
        # return;
        # }
        # }
        if pvRot.x > 0.0 or pvRot.z > 0.0 or pvRot.x < 0.0 or pvRot.z < 0.0:
            AddSearchList(pName, pvPos)
            return

def SearchArea(self, pName, pvScale, pvRot, pvPos, pData) -> None:
    fSize = *(pData)

    vecNaviMesh: "list" = None
    vecObsMesh: "list" = None
    GetPathEngineMeshName(pName, vecNaviMesh, vecObsMesh)

    for i in range(0, vecNaviMesh.size()):
        acTempPath = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
        sprintf_s(acTempPath, NTL_MAX_DIR_PATH, "%s\\Tool\\ToolShareData\\NaviModel\\%s", dGET_WORLD_PARAM().CurWorkingFolderName, vecNaviMesh.at(i).c_str())

        pRes = GetNtlResourceManager().LoadClump(acTempPath, "")
        DBO_ASSERT(pRes, "Resource load failed.")
        if pRes:
            pRpClump = pRes.GetClump()
            if pRpClump:
                SetClmupTransform(pRpClump, pvScale, pvRot, pvPos)

                rwSphere: "RwSphere" = None
                CalcClmupBoundingSphere(pRpClump, rwSphere)

                vTemp = rwSphere.center
                vTemp.x += RwReal(dGET_WORLD_PARAM().WorldSizeHalf)
                vTemp.z += RwReal(dGET_WORLD_PARAM().WorldSizeHalf)
                vTemp.x = RwReal(RwInt32(vTemp.x / fSize) * fSize)
                vTemp.z = RwReal(RwInt32(vTemp.z / fSize) * fSize)
                vTemp.x -= RwReal(dGET_WORLD_PARAM().WorldSizeHalf)
                vTemp.z -= RwReal(dGET_WORLD_PARAM().WorldSizeHalf)

                if rwSphere.center.x < vTemp.x + rwSphere.radius or rwSphere.center.z < vTemp.z + rwSphere.radius or rwSphere.center.x > vTemp.x + fSize - rwSphere.radius or rwSphere.center.z > vTemp.z + fSize - rwSphere.radius:
                    AddSearchList(pName, pvPos)
            GetNtlResourceManager().UnLoad(pRes)
    for i in range(0, vecObsMesh.size()):
        acTempPath = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
        sprintf_s(acTempPath, NTL_MAX_DIR_PATH, "%s\\Tool\\ToolShareData\\NaviModel\\%s", dGET_WORLD_PARAM().CurWorkingFolderName, vecObsMesh.at(i).c_str())

        pRes = GetNtlResourceManager().LoadClump(acTempPath, "")
        DBO_ASSERT(pRes, "Resource load failed.")
        if pRes:
            pRpClump = pRes.GetClump()
            if pRpClump:
                SetClmupTransform(pRpClump, pvScale, pvRot, pvPos)

                rwSphere: "RwSphere" = None
                CalcClmupBoundingSphere(pRpClump, rwSphere)

                vTemp = rwSphere.center
                vTemp.x += RwReal(dGET_WORLD_PARAM().WorldSizeHalf)
                vTemp.z += RwReal(dGET_WORLD_PARAM().WorldSizeHalf)
                vTemp.x = RwReal(RwInt32(vTemp.x / fSize) * fSize)
                vTemp.z = RwReal(RwInt32(vTemp.z / fSize) * fSize)
                vTemp.x -= RwReal(dGET_WORLD_PARAM().WorldSizeHalf)
                vTemp.z -= RwReal(dGET_WORLD_PARAM().WorldSizeHalf)

                if rwSphere.center.x < vTemp.x + rwSphere.radius or rwSphere.center.z < vTemp.z + rwSphere.radius or rwSphere.center.x > vTemp.x + fSize - rwSphere.radius or rwSphere.center.z > vTemp.z + fSize - rwSphere.radius:
                    AddSearchList(pName, pvPos)
            GetNtlResourceManager().UnLoad(pRes)

def SetClmupTransform(self, pRpClump, pvScale, pvRot, pvPos) -> None:
    pRwFrame = RpClumpGetFrame(pRpClump)
    pRwMatrix = RwFrameGetMatrix(pRwFrame)

    rwMatrix: "RwMatrix" = None
    RwV3d vFront, vLeft, vUp

    RwMatrixRotate(rwMatrix, CNtlPLGlobal.m_vYAxisV3, pvRot.y, rwCOMBINEREPLACE)
    RwV3dTransformVector(vFront, CNtlPLGlobal.m_vZAxisV3, rwMatrix)
    RwV3dTransformVector(vLeft, CNtlPLGlobal.m_vXAxisV3, rwMatrix)

    RwMatrixRotate(rwMatrix, vLeft, pvRot.x, rwCOMBINEREPLACE)
    RwV3dTransformVector(vFront, vFront, rwMatrix)
    RwV3dTransformVector(vUp, CNtlPLGlobal.m_vYAxisV3, rwMatrix)

    RwMatrixScale(pRwMatrix, pvScale, rwCOMBINEREPLACE)
    RwMatrixRotate(pRwMatrix, CNtlPLGlobal.m_vYAxisV3, pvRot.y, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(pRwMatrix, vLeft, pvRot.x, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(pRwMatrix, vFront, pvRot.z, rwCOMBINEPOSTCONCAT)
    RwMatrixTranslate(pRwMatrix, pvPos, rwCOMBINEPOSTCONCAT)

    RwFrameUpdateObjects(pRwFrame)

def CalcClmupBoundingSphere(self, pRpClump, pRwSphere) -> None:
    pCurSphere: "RwSphere" = None
    pNext: "RpAtomic" = None
    pCurAtomic: "RpAtomic" = None
    NumSphere = 0
    pAtomicOfMaxRadius: "RpAtomic" = None
    LenMaxRadius: "RwReal" = None

    pRwSphere.center.x = 0.0
    pRwSphere.center.y = 0.0
    pRwSphere.center.z = 0.0
    pRwSphere.radius = 0.0




    if pRpClump.atomicList:
        pCurAtomic = pRpClump.atomicList
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            pNext = pCurAtomic.next
            pCurSphere = RwSphere(RpAtomicGetWorldBoundingSphere(pCurAtomic))

            if not NumSphere:
                LenMaxRadius = pCurSphere.radius
                pAtomicOfMaxRadius = pCurAtomic

                CNtlMath.MathRwV3dAssign(pRwSphere.center, pCurSphere.center.x, pCurSphere.center.y, pCurSphere.center.z)
            else:
                if LenMaxRadius < pCurSphere.radius:
                    LenMaxRadius = pCurSphere.radius
                    pAtomicOfMaxRadius = pCurAtomic

                pRwSphere.center.x += pCurSphere.center.x
                pRwSphere.center.y += pCurSphere.center.y
                pRwSphere.center.z += pCurSphere.center.z

            NumSphere += 1

            pCurAtomic = pNext
        if not (pCurAtomic != pRpClump.atomicList): break  # end of do-while

    pRwSphere.center.x /= NumSphere
    pRwSphere.center.y /= NumSphere
    pRwSphere.center.z /= NumSphere
    pRwSphere.radius = LenMaxRadius + sqrtf( (pRwSphere.center.x - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius).center.x) * (pRwSphere.center.x - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius).center.x) + (pRwSphere.center.y - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius).center.y) * (pRwSphere.center.y - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius).center.y) + (pRwSphere.center.z - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius).center.z) * (pRwSphere.center.z - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius).center.z) )

def GetPathEngineMeshName(self, pName, vecNaviMesh, vecObsMesh) -> None:
    findData: "WIN32_FIND_DATA" = None
    hfindFile: "HANDLE" = None

    # NaviMesh Find
    acNaviFind = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
    sprintf_s(acNaviFind, NTL_MAX_DIR_PATH, "%s\\Tool\\ToolShareData\\NaviModel\\%s_PE_Nav_*.dff", dGET_WORLD_PARAM().CurWorkingFolderName, pName)

    hfindFile = .FindFirstFile(acNaviFind, findData)
    if hfindFile != INVALID_HANDLE_VALUE:
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if findData.cFileName[0] != '.':
                if findData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
                    continue
                else:
                    vecNaviMesh.push_back(findData.cFileName)
        if not (.FindNextFile(hfindFile, findData)): break  # end of do-while

        .FindClose(hfindFile)

    acObstFind = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
    sprintf_s(acObstFind, NTL_MAX_DIR_PATH, "%s\\Tool\\ToolShareData\\NaviModel\\%s_PE_Obs_*.dff", dGET_WORLD_PARAM().CurWorkingFolderName, pName)

    hfindFile = .FindFirstFile(acObstFind, findData)
    if hfindFile != INVALID_HANDLE_VALUE:
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if findData.cFileName[0] != '.':
                if findData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
                    continue
                else:
                    vecObsMesh.push_back(findData.cFileName)
        if not (.FindNextFile(hfindFile, findData)): break  # end of do-while

        .FindClose(hfindFile)

def OnBnClickedBtnImport(self) -> None:
    if not CNtlWorldPathEngineManager.GetInstance().GetPathEngineMode():
        AfxMessageBox("Sorry... Use PathEngineMode.")
        GetDlgItem(IDC_BTN_IMPORT).EnableWindow(False)
        return

    CFileDialog FileDlg(True, "select Import texture", "*.png; *.bmp;", OFN_HIDEREADONLY | OFN_NOCHANGEDIR, "Data Files (*.png;*.bmp;)|*.png;*.bmp||")

    FileDlg.m_ofn.lpstrInitialDir = "tool\\saber\\texture\\Grid Map"

    if FileDlg.DoModal() == IDCANCEL:
        return

    if .AfxMessageBox("Are you sure?", MB_YESNO) == IDNO:
        return

    CProgressWnd WndProgress(self, "Import Image")
    acText = [None] * 256  # was char[256]

    WndProgress.GoModal()
    WndProgress.SetRange(0, dGET_WORLD_PARAM().WorldSectorNum * dGET_WORLD_PARAM().WorldSectorNum)

    m_pRwImage = RwImageRead(FileDlg.GetPathName().GetBuffer())

    dict mapPE

    for i in range(0, dGET_WORLD_PARAM().WorldSectorNum * dGET_WORLD_PARAM().WorldSectorNum):
        .sprintf_s(acText, 256, "%d / %d sectors Searching", i, dGET_WORLD_PARAM().WorldSectorNum * dGET_WORLD_PARAM().WorldSectorNum)
        WndProgress.SetText(acText)

        GenPathEngineTilePropertyFromImage(i, m_pRwImage, mapPE)

        WndProgress.StepIt()
        WndProgress.PeekAndPump()

    while not mapPE.empty():
        iIdx = mapPE.begin().first
        pList = mapPE.begin().second
        CNtlWorldPathEngineManager.GetInstance().SaveSwapFile(iIdx, pList)
        mapPE.erase(mapPE.begin())
        NTL_ARRAY_DELETE(pList)

    if m_pRwImage:
        RwImageDestroy(m_pRwImage)
        m_pRwImage = None

    GetSceneManager().GetWorld().GetWorldFieldMgr().RefreshFieldAll()
    GetSceneManager().GetWorld().GetWorldFieldMgr().SetAnotherField()

def GenPathEngineTilePropertyFromImage(self, iSectorIdx, pRwImage, mapPE) -> None:
    if pRwImage == None or iSectorIdx == -1:
        return
    pWFMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    pPEMgr = CNtlWorldPathEngineManager.GetInstance()
    # SECTOR
    vCurPos: "RwV3d" = None
    vCurPos.x = pWFMgr.m_pSectors[iSectorIdx].DatumPoint.x
    vCurPos.y = pWFMgr.m_pSectors[iSectorIdx].DatumPoint.y
    vCurPos.z = pWFMgr.m_pSectors[iSectorIdx].DatumPoint.z

    # TEXTURE SIZE
    #RwInt32 iTexWidth	= RwRasterGetWidth(pRwTexture->raster);
    #RwInt32 iTexHeight	= RwRasterGetHeight(pRwTexture->raster);
    iTexWidth = RwImageGetWidth(pRwImage)
    iTexHeight = RwImageGetHeight(pRwImage)

    # TEXTURE LOCK
    #DWORD *pBits = (DWORD*)RwRasterLock(pRwTexture->raster, 0, rwRASTERLOCKWRITE | rwRASTERLOCKREAD);

    pBits = RwImageGetPixels(pRwImage)

    # SECTOR VLIST
    pvList = NTL_NEW RwV3d [dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum]
    GetSceneManager().GetWorld().GetWorldFieldMgr().GetPosVertList(vCurPos, pvList)

    while True:  # was: for(RwInt32 z = static_cast<RwInt32>(pWFMgr->m_pSectors[iSectorIdx].DatumPoint.z - (dGET_WORLD_PARAM()->WorldSectorSize / 2)); z < static_cast<RwInt32>(pWFMgr->m_pSectors[iSectorIdx].DatumPoint.z + (dGET_WORLD_PARAM()->WorldSectorSize / 2)); z += pPEMgr->GetChunkSize())  TODO(snake): figure out what this loop does
        fDeltaZ = 1.0 - (RwReal(z + dGET_WORLD_PARAM().WorldSizeHalf) / RwReal(dGET_WORLD_PARAM().WorldSize))
        while True:  # was: for(RwInt32 x = static_cast<RwInt32>(pWFMgr->m_pSectors[iSectorIdx].DatumPoint.x - (dGET_WORLD_PARAM()->WorldSectorSize / 2)); x < static_cast<RwInt32>(pWFMgr->m_pSectors[iSectorIdx].DatumPoint.x + (dGET_WORLD_PARAM()->WorldSectorSize / 2)); x += pPEMgr->GetChunkSize())  TODO(snake): figure out what this loop does
            fDeltaX = 1.0 - (RwReal(x + dGET_WORLD_PARAM().WorldSizeHalf) / RwReal(dGET_WORLD_PARAM().WorldSize))

            # TEXTURE COLOR
            pDest = pBits + iTexWidth * RwInt32(RwReal(iTexHeight - 1) * fDeltaZ) + RwInt32(RwReal(iTexWidth - 1) * fDeltaX)
            ARGB = *pDest
            A = (((*pDest) & 0xff000000) >> 24)
            R = (((*pDest) & 0x00ff0000) >> 16)
            G = (((*pDest) & 0x0000ff00) >> 8)
            B = (((*pDest) & 0x000000ff) >> 0)

            vCurPos.x = RwReal(x)
            vCurPos.y = -999.0
            vCurPos.z = RwReal(z)
            if R == 255 and G == 255 and B == 255:
                vCurPos.y = RpNtlWorldSectorGetHeight(pWFMgr.m_pSectors[iSectorIdx], vCurPos, pvList)

            if vCurPos.y == -999.0:
                SetPathEngineTileProperty(vCurPos, RwRealMAXVAL, mapPE)
            else:
                SetPathEngineTileProperty(vCurPos, vCurPos.y, mapPE)

    # TEXTURE UNLOCK
    #RwRasterUnlock(pRwTexture->raster);
    NTL_ARRAY_DELETE(pvList)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPathMeshFindDlg::IDD, pParent)
        #,m_pRwTexture(NULL)
        ,m_pRwImage(None)

def __del__(self):
    # 	if (m_pRwTexture)
    # 	{
    # 		GetNtlResourceManager()->UnLoadTexture(m_pRwTexture);
    # 		m_pRwTexture = NULL;
    # 	}
    if m_pRwImage:
        RwImageDestroy(m_pRwImage)
        m_pRwImage = None


def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_SEARCH_LIST, m_listSearch)
    DDX_Control(pDX, IDC_CHECK_NAVI_MESH, m_BtnNaviMesh)
    DDX_Control(pDX, IDC_CHECK_OBS_MESH, m_BtnObsMesh)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    #ON_BN_CLICKED(IDC_BTN_SEARCH, &CPathMeshFindDlg::OnBnClickedBtnSearch)
    def ON_BN_CLICKED(arg0, OnBnClickedBtnPortal):
        def ON_BN_CLICKED(arg0, OnBnClickedBtnSearchRot):
            def ON_BN_CLICKED(arg0, OnBnClickedBtnSearchArea):
                def ON_BN_CLICKED(arg0, OnBnClickedBtnObsException):
                    def ON_BN_CLICKED(arg0, OnBnClickedBtnImport):
                        def END_MESSAGE_MAP():


                            # CFieldSearchDlg 占쌨쏙옙占쏙옙 처占쏙옙占쏙옙占쌉니댐옙.

                            def PreTranslateMessage(self, pMsg) -> "BOOL":
                                # prevent keys; escape, return
                                if pMsg.message == WM_KEYDOWN:
                                    match pMsg.wParam:
                                        case VK_ESCAPE:
                                            return True
                                            break
                                        case VK_RETURN:
                                            return True
                                            break
                                        case _:
                                            break

                                return CDialog.PreTranslateMessage(pMsg)

import fstream  # surely this is on PyPI

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    m_listSearch.InsertColumn(ESEARCHLIST_NAME, "Name", LVCFMT_CENTER, 80)
    m_listSearch.InsertColumn(ESEARCHLIST_POS_X, "Pos.X", LVCFMT_CENTER, 80)
    m_listSearch.InsertColumn(ESEARCHLIST_POS_Y, "Pos.Y", LVCFMT_CENTER, 80)
    m_listSearch.InsertColumn(ESEARCHLIST_POS_Z, "Pos.Z", LVCFMT_CENTER, 80)
    m_listSearch.SetExtendedStyle(LVS_EX_GRIDLINES | LVS_EX_FULLROWSELECT)


    acPath = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    acBuffer = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]

    GetCurrentDirectory(NTL_MAX_DIR_PATH, acPath)
    # Exception Name
    ifs: "std.ifstream" = None
    ifs.open("Tool\\Saber\\Script\\NaviMeshFindExc.txt")
    if ifs:
        while not ifs.eof():
            ifs.getline(acBuffer, NTL_MAX_DIR_PATH)
            m_vecExceptionList.push_back(acBuffer)
        ifs.close()
    SetCurrentDirectory(acPath)

    return True

def OnSortData(self, _Index) -> "RwBool":
    pLc = GetDlgItem(IDC_SEARCH_LIST)
    totItems = pLc.GetItemCount()

    # Callback Item Setting
    for i in range(0, totItems):
        dw = pLc.GetItemData(i)
        txt = pLc.GetItemText(i, _Index)

        pLc.SetItemData(i, (CSortData(txt, dw)))

    if _Index == 0:
        pLc.SortItems(StringCompare, m_AscendingSortFlags[_Index])
    else:
        pLc.SortItems(NumberCompare, m_AscendingSortFlags[_Index])

    for i in range(0, totItems):
        pItem = (pLc.GetItemData(i))
        ASSERT(pItem)

        pLc.SetItemData(i, pItem.m_dw)

        del pItem

    return True

def IsInString(self, pSrc, pCmp) -> "RwBool":

    strSrc = pSrc
    strCmp = pCmp

    iLenSrc = strSrc.GetLength()
    iLenCmp = strCmp.GetLength()

    strSrc.MakeUpper()
    strCmp.MakeUpper()

    iPos = strSrc.Find(strCmp.GetBuffer())
    while iPos != -1 and iPos <= iLenSrc - iLenCmp:
        if strSrc.Mid(iPos, iLenCmp) == strCmp:
            return True
        iPos = strSrc.Find(strCmp.GetBuffer(), iPos)

    return False

def AddSearchList(self, pcName, pvPos) -> None:
    strData = [None] * ESEARCHLIST_NUM  # was CString[ESEARCHLIST_NUM]

    strData[ESEARCHLIST_NAME].Format("%s", pcName)
    strData[ESEARCHLIST_POS_X].Format("%.2f", pvPos.x)
    strData[ESEARCHLIST_POS_Y].Format("%.2f", pvPos.y)
    strData[ESEARCHLIST_POS_Z].Format("%.2f", pvPos.z)

    lvi: "LVITEM" = None
    lvi.mask = LVIF_TEXT
    lvi.iItem = m_listSearch.GetItemCount()
    lvi.iImage = 0
    for i in range(0, ESEARCHLIST_NUM):
        lvi.iSubItem = i
        lvi.pszText = (strData[i].GetBuffer())
        if i == ESEARCHLIST_NAME:
            m_listSearch.InsertItem(lvi)
        else:
            m_listSearch.SetItem(lvi)

def OnBnClickedBtnPortal(self) -> None:
    iItem = m_listSearch.GetSelectionMark()

    if iItem != -1:
        vPortal: "RwV3d" = None
        vPortal.x = RwReal(atof(m_listSearch.GetItemText(iItem, ESEARCHLIST_POS_X).GetBuffer()))
        vPortal.y = RwReal(atof(m_listSearch.GetItemText(iItem, ESEARCHLIST_POS_Y).GetBuffer()))
        vPortal.z = RwReal(atof(m_listSearch.GetItemText(iItem, ESEARCHLIST_POS_Z).GetBuffer()))

        GetSceneManager().GetWorld().SetPortalPosition(vPortal)

        CNtlWeControlUi.GetInstance().SetActiveWeController(dGETAPP().GetNtlGameCamera())
        dGETFRM().m_pCameraPortal.SetCurCamMode(0)

        (AfxGetMainWnd()).OnPaletteOrnament()
        dGETAPP().Update(0.0, 0.0)

        iSectorIdx = dGETMGR().GetSectorIdx(vPortal)
        if iSectorIdx:
            pSector = &dGETMGR().m_pSectors[iSectorIdx]
            for i in range(0, pSector.m_vecNtlPLEntityOrnament.size()):
                if m_listSearch.GetItemText(iItem, ESEARCHLIST_NAME) == pSector.m_vecNtlPLEntityOrnament[i].GetName():
                    if RwV3dLength(&(vPortal - pSector.m_vecNtlPLEntityOrnament[i].GetPosition())) < 0.01:
                        dGETHDL().AddSelectedObject(pSector.m_vecNtlPLEntityOrnament[i])

def OnLvnColumnClickList(self, pNMHDR, pResult) -> None:
    pNMLV = LPNMLISTVIEW(pNMHDR)

    if not OnSortData(pNMLV.iSubItem):
        return

    m_AscendingSortFlags[pNMLV.iSubItem] = not m_AscendingSortFlags[pNMLV.iSubItem]

    *pResult = 0

def GetWorldObject(self, iFieldIdx, cbObject, pData) -> None:
    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("fields")
    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", iFieldIdx)
    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)

    FileMem: "CFileMem" = None
    pFileMemPos = None

    FileMem.Load(dGET_WORLD_PARAM().WorldChar64Buf, "rb")

    pFileMemPos = CNtlWorldFileMemAccessor.GetSPosOfMaterial(FileMem.GetDat())
    for iSectorCount in range(0, 4):
        pFileMemPos = CNtlWorldFileMemAccessor.Skip_Material(pFileMemPos)
        pFileMemPos = CNtlWorldFileMemAccessor.Skip_Heightfield(pFileMemPos)
        pFileMemPos = CNtlWorldFileMemAccessor.Skip_Diffuse(pFileMemPos)

        iNum: "RwInt32" = None
        cName = [None] * 128  # was RwChar[128]
        RwV3d vPos, vScale, vRot

        CopyMemory(iNum, pFileMemPos, len(RwInt32))
        pFileMemPos += len(RwInt32)
        for i in range(0, iNum):
            # Obj. Name
            CopyMemory(cName, pFileMemPos, len(RwChar) * 128)
            pFileMemPos += len(RwChar) * 128

            # Scaling
            CopyMemory(vScale, pFileMemPos, len(RwV3d))
            pFileMemPos += len(RwV3d)

            # Rotation
            CopyMemory(vRot, pFileMemPos, len(RwV3d))
            pFileMemPos += len(RwV3d)

            # Translation
            CopyMemory(vPos, pFileMemPos, len(RwV3d))
            pFileMemPos += len(RwV3d)

            uiObjectType: "RwUInt32" = None
            CopyMemory(uiObjectType, pFileMemPos, len(RwUInt32))
            pFileMemPos += len(RwUInt32)

            if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
                # Object Propperty Range
                iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
                (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
                len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
                (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)

                pFileMemPos += iPropertyRange

            # Trigger Obj Serial Id
            pFileMemPos += len(RwUInt32)
            # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
            # Object serial Id
            pFileMemPos += len(RwUInt32)
            # #endif

            # Obj. Name Index
            pFileMemPos += len(DWORD)

            # Visibility Distance
            pFileMemPos += len(RwReal)

            # enable trigger : enable selection : enable alterable : enable portal : enable path engine collision : enable shadowprop
            pFileMemPos += (len(RwBool)) + (len(RwBool)) + (len(RwBool)) + (len(RwBool)) + (len(RwBool)) + (len(RwBool))

            # Project Shadow
            iPSAtomicCnt = 0
            CopyMemory(iPSAtomicCnt, pFileMemPos, len(RwInt32))
            pFileMemPos += len(RwInt32)
            for j in range(0, iPSAtomicCnt):
                # Map name
                pFileMemPos += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

                # Frustum view window extent
                pFileMemPos += (len(RwReal))

                # Light matrices
                pFileMemPos += (len(RwMatrix))

                # Map size
                iSize = 0
                CopyMemory(iSize, pFileMemPos, len(RwInt32))
                pFileMemPos += (len(RwInt32))

                # Map
                pFileMemPos += (len(DWORD) * iSize * iSize)

            # milepost
            bMilePost: "RwBool" = None
            CopyMemory(bMilePost, pFileMemPos, len(RwBool))
            pFileMemPos += len(RwBool)

            if bMilePost:
                pFileMemPos += len(RwUInt32)

            (self.*cbObject)(cName, vScale, vRot, vPos, pData)

        pFileMemPos = CNtlWorldFileMemAccessor.Skip_Water(pFileMemPos)
        pFileMemPos = CNtlWorldFileMemAccessor.Skip_Shadow(pFileMemPos)
        pFileMemPos = CNtlWorldFileMemAccessor.Skip_Effects(pFileMemPos)
        pFileMemPos = CNtlWorldFileMemAccessor.Skip_SE(pFileMemPos)
        # CZ-SS
        #pFileMemPos = CNtlWorldFileMemAccessor::Skip_SS(pFileMemPos);
        pFileMemPos = CNtlWorldFileMemAccessor.Skip_SectorCull(pFileMemPos)
        pFileMemPos = CNtlWorldFileMemAccessor.Skip_TileTransparency(pFileMemPos)
        pFileMemPos = CNtlWorldFileMemAccessor.Skip_Shoreline(pFileMemPos)
        pFileMemPos = CNtlWorldFileMemAccessor.Skip_Decal(pFileMemPos)
        pFileMemPos = CNtlWorldFileMemAccessor.Skip_Plant(pFileMemPos)
        pFileMemPos = CNtlWorldFileMemAccessor.Skip_WorldLight(pFileMemPos)
        pFileMemPos = CNtlWorldFileMemAccessor.Skip_Occluder(pFileMemPos)
        pFileMemPos = CNtlWorldFileMemAccessor.Skip_HeatHazeObject(pFileMemPos)
        pFileMemPos = CNtlWorldFileMemAccessor.Skip_LightObject(pFileMemPos)
        pFileMemPos = CNtlWorldFileMemAccessor.Skip_Dojo(pFileMemPos)

    FileMem.Free()
    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

def OnBnClickedBtnSearchRot(self) -> None:
    m_listSearch.DeleteAllItems()

    CProgressWnd WndProgress(self, "Search Dialog")
    acText = [None] * 256  # was char[256]

    WndProgress.GoModal()
    WndProgress.SetRange(0, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum)
    for i in range(0, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum):
        .sprintf_s(acText, 256, "%d / %d fields Searching", i, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum)
        WndProgress.SetText(acText)

        GetWorldObject(i, CPathMeshFindDlg.SearchRot, None)

        WndProgress.StepIt()
        WndProgress.PeekAndPump()

def OnBnClickedBtnSearchArea(self) -> None:
    m_listSearch.DeleteAllItems()

    CProgressWnd WndProgress(self, "Search Dialog")
    acText = [None] * 256  # was char[256]

    WndProgress.GoModal()
    WndProgress.SetRange(0, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum)

    acTemp = [None] * 256  # was char[256]
    GetDlgItemText(IDC_EDIT_SIZE, acTemp, 256)
    fSize = RwReal(.atof(acTemp))
    for i in range(0, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum):
        .sprintf_s(acText, 256, "%d / %d fields Searching", i, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum)
        WndProgress.SetText(acText)

        GetWorldObject(i, CPathMeshFindDlg.SearchArea, fSize)

        WndProgress.StepIt()
        WndProgress.PeekAndPump()

def OnBnClickedBtnObsException(self) -> None:
    if not CNtlWorldPathEngineManager.GetInstance().GetPathEngineMode():
        AfxMessageBox("Sorry... Use PathEngineMode.")
        GetDlgItem(IDC_BTN_OBS_EXCEPTION).EnableWindow(False)
        return

    dict mapPE

    CProgressWnd WndProgress(self, "Search Dialog")
    acText = [None] * 256  # was char[256]

    WndProgress.GoModal()
    WndProgress.SetRange(0, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum)

    for i in range(0, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum):
        .sprintf_s(acText, 256, "%d / %d fields Searching", i, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum)
        WndProgress.SetText(acText)

        GetWorldObject(i, CPathMeshFindDlg.ObsException, mapPE)

        WndProgress.StepIt()
        WndProgress.PeekAndPump()

    while not mapPE.empty():
        iIdx = mapPE.begin().first
        pList = mapPE.begin().second
        CNtlWorldPathEngineManager.GetInstance().SaveSwapFile(iIdx, pList)
        mapPE.erase(mapPE.begin())
        NTL_ARRAY_DELETE(pList)

    GetSceneManager().GetWorld().GetWorldFieldMgr().RefreshFieldAll()
    GetSceneManager().GetWorld().GetWorldFieldMgr().SetAnotherField()

def ObsException(self, pName, pvScale, pvRot, pvPos, pData) -> None:
    pProperty = CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_OBJECT, pName)
    if pProperty == None/* or not pProperty.IsNaviPress()*/:
        return

    vecNaviMesh: "list" = None
    vecObsMesh: "list" = None
    GetPathEngineMeshName(pName, vecNaviMesh, vecObsMesh)

    if vecObsMesh.empty():
        return

    for i in range(0, vecObsMesh.size()):
        acTempPath = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
        sprintf_s(acTempPath, NTL_MAX_DIR_PATH, "%s\\Tool\\ToolShareData\\NaviModel\\%s", dGET_WORLD_PARAM().CurWorkingFolderName, vecObsMesh.at(i).c_str())

        pRes = GetNtlResourceManager().LoadClump(acTempPath, "")
        DBO_ASSERT(pRes, "Resource load failed.")
        if pRes:
            pRpClump = pRes.GetClump()
            if pRpClump:
                SetClmupTransform(pRpClump, pvScale, pvRot, pvPos)

                vecConvexHull: "list" = None
                BuildClmupConvexHull(pRpClump, vecConvexHull)

                GenObsException(*((dict*)pData), vecConvexHull)
            GetNtlResourceManager().UnLoad(pRes)

def GenObsException(self, mapPE, vecConvexHull) -> None:
    rwBBox: "RwBBox" = None
    RwBBoxCalculate(rwBBox, vecConvexHull.front(), vecConvexHull.size())

    pWFMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    pPEMgr = CNtlWorldPathEngineManager.GetInstance()

    rwBBox.inf.x = RwReal((RwInt32(rwBBox.inf.x + dGET_WORLD_PARAM().WorldSizeHalf) / pPEMgr.GetChunkSize()) * pPEMgr.GetChunkSize() - dGET_WORLD_PARAM().WorldSizeHalf) + (pPEMgr.GetChunkSize() / 2)
    rwBBox.inf.z = RwReal((RwInt32(rwBBox.inf.z + dGET_WORLD_PARAM().WorldSizeHalf) / pPEMgr.GetChunkSize()) * pPEMgr.GetChunkSize() - dGET_WORLD_PARAM().WorldSizeHalf) + (pPEMgr.GetChunkSize() / 2)
    rwBBox.sup.x = RwReal((RwInt32(rwBBox.sup.x + dGET_WORLD_PARAM().WorldSizeHalf) / pPEMgr.GetChunkSize()) * pPEMgr.GetChunkSize() - dGET_WORLD_PARAM().WorldSizeHalf) + (pPEMgr.GetChunkSize() / 2)
    rwBBox.sup.z = RwReal((RwInt32(rwBBox.sup.z + dGET_WORLD_PARAM().WorldSizeHalf) / pPEMgr.GetChunkSize()) * pPEMgr.GetChunkSize() - dGET_WORLD_PARAM().WorldSizeHalf) + (pPEMgr.GetChunkSize() / 2)

    while True:  # was: for(RwReal z = rwBBox.inf.z; z <= rwBBox.sup.z; z += pPEMgr->GetChunkSize())  TODO(snake): figure out what this loop does
        while True:  # was: for(RwReal x = rwBBox.inf.x; x <= rwBBox.sup.x; x += pPEMgr->GetChunkSize())  TODO(snake): figure out what this loop does
            vPos: "RwV3d" = None
            vPos.x = x
            vPos.y = 0.0
            vPos.z = z
            if IsInConvexHull(vPos, vecConvexHull):
                SetPathEngineTileProperty(vPos, RwRealMAXVAL, mapPE)

def SetPathEngineTileProperty(self, vPos, fHeight, mapPE) -> None:
    pWFMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    pPEMgr = CNtlWorldPathEngineManager.GetInstance()
    iSectorIdx = pWFMgr.GetSectorIdx(vPos)

    if iSectorIdx == -1:
        return

    pHeightList = None
    dict.iterator it = mapPE.find(iSectorIdx)
    if it == mapPE.end():
        pHeightList = NTL_NEW RwReal [pPEMgr.GetChunkNum() * pPEMgr.GetChunkNum()]
        pPEMgr.LoadSwapFile(iSectorIdx, pHeightList)
        mapPE.insert(dict.value_type(iSectorIdx, pHeightList))
        pPEMgr.LoadSwapFile(iSectorIdx, pHeightList)
    else:
        pHeightList = it.second

    vPosS: "RwV3d" = None
    vPosS.x = pWFMgr.m_pSectors[iSectorIdx].DatumPoint.x - (dGET_WORLD_PARAM().WorldSectorSize / 2)
    vPosS.y = pWFMgr.m_pSectors[iSectorIdx].DatumPoint.y
    vPosS.z = pWFMgr.m_pSectors[iSectorIdx].DatumPoint.z - (dGET_WORLD_PARAM().WorldSectorSize / 2)

    iMoveCntX = RwInt32(abs(vPos.x - vPosS.x)) / pPEMgr.GetChunkSize()
    iMoveCntZ = RwInt32(abs(vPos.z - vPosS.z)) / pPEMgr.GetChunkSize()
    iDataPos = iMoveCntX + (iMoveCntZ * pPEMgr.GetChunkNum())

    pHeightList[iDataPos] = fHeight

def IsInConvexHull(self, vPos, vecConvexHull) -> "RwBool":
    for i in range(0, vecConvexHull.size()):
        vP1 = vecConvexHull.at(i)
        vP2 = vecConvexHull.at((i + 1 == vecConvexHull.size() ? 0 : i + 1))
        vP = vP2 - vP1

        vN: "RwV3d" = None
        RwV3dCrossProduct(vN, vP, CNtlPLGlobal.m_vYAxisV3)
        RwV3dNormalize(vN, vN)

        fDist = RwV3dDotProduct(vN, vPos)
        fD = - vN.x * vP1.x - vN.y * vP1.y - vN.z * vP1.z

        if fDist + fD >= 0:
            return False
    return True

def BuildClmupConvexHull(self, pRpClump, vecResult) -> None:
    vecPosList: "CNtlConvexHull.vecdef_POS_LIST" = None
    # atomicList is a circular list of the atomics since the x64 struct port
    pCurAtomic = pRpClump.atomicList

    if pCurAtomic:
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            pNext = pCurAtomic.next
            pCurGeometry = RpAtomicGetGeometry(pCurAtomic)
            pCurMorphTarget = RpGeometryGetMorphTarget(pCurGeometry, 0)
            pCurTriangle = RpGeometryGetTriangles(pCurGeometry)
            pCurVertices = RpMorphTargetGetVertices(pCurMorphTarget)
            pRwMatrix = RwFrameGetLTM(RpAtomicGetFrame(pCurAtomic))

            for i in range(0, RpGeometryGetNumTriangles(pCurGeometry)):
                pairPos: "CNtlConvexHull.pairdef_POS" = None
                vTemp: "RwV3d" = None

                RwV3dTransformPoint(vTemp, pCurVertices[pCurTriangle[i].vertIndex[0]], pRwMatrix)
                pairPos.first = vTemp.x
                pairPos.second = vTemp.z
                vecPosList.push_back(pairPos)

                RwV3dTransformPoint(vTemp, pCurVertices[pCurTriangle[i].vertIndex[1]], pRwMatrix)
                pairPos.first = vTemp.x
                pairPos.second = vTemp.z
                vecPosList.push_back(pairPos)

                RwV3dTransformPoint(vTemp, pCurVertices[pCurTriangle[i].vertIndex[2]], pRwMatrix)
                pairPos.first = vTemp.x
                pairPos.second = vTemp.z
                vecPosList.push_back(pairPos)

            pCurAtomic = pNext
        if not (pCurAtomic != pRpClump.atomicList): break  # end of do-while

    CNtlConvexHull ntlConvexHull(vecPosList); ntlConvexHull.BuildHull()
    pPairPos = ntlConvexHull.BeginHull()
    while pPairPos:
        vTemp: "RwV3d" = None
        vTemp.x = pPairPos.first
        vTemp.y = 0.0
        vTemp.z = pPairPos.second

        vecResult.push_back(vTemp)
        pPairPos = ntlConvexHull.NextHull()

def SearchRot(self, pName, pvScale, pvRot, pvPos, pData) -> None:
    vecNaviMesh: "list" = None
    vecObsMesh: "list" = None
    GetPathEngineMeshName(pName, vecNaviMesh, vecObsMesh)

    if m_BtnNaviMesh.GetCheck() and not vecNaviMesh.empty():
        if pvRot.x > 0.0 or pvRot.z > 0.0 or pvRot.x < 0.0 or pvRot.z < 0.0:
            AddSearchList(pName, pvPos)
            return
    if m_BtnObsMesh.GetCheck() and not vecObsMesh.empty():
        # for (int i = 0; i < (int)m_vecExceptionList.size(); ++i)
        # {
        # if (IsInString(pName, m_vecExceptionList.at(i).c_str()))
        # {
        # return;
        # }
        # }
        if pvRot.x > 0.0 or pvRot.z > 0.0 or pvRot.x < 0.0 or pvRot.z < 0.0:
            AddSearchList(pName, pvPos)
            return

def SearchArea(self, pName, pvScale, pvRot, pvPos, pData) -> None:
    fSize = *(pData)

    vecNaviMesh: "list" = None
    vecObsMesh: "list" = None
    GetPathEngineMeshName(pName, vecNaviMesh, vecObsMesh)

    for i in range(0, vecNaviMesh.size()):
        acTempPath = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
        sprintf_s(acTempPath, NTL_MAX_DIR_PATH, "%s\\Tool\\ToolShareData\\NaviModel\\%s", dGET_WORLD_PARAM().CurWorkingFolderName, vecNaviMesh.at(i).c_str())

        pRes = GetNtlResourceManager().LoadClump(acTempPath, "")
        DBO_ASSERT(pRes, "Resource load failed.")
        if pRes:
            pRpClump = pRes.GetClump()
            if pRpClump:
                SetClmupTransform(pRpClump, pvScale, pvRot, pvPos)

                rwSphere: "RwSphere" = None
                CalcClmupBoundingSphere(pRpClump, rwSphere)

                vTemp = rwSphere.center
                vTemp.x += RwReal(dGET_WORLD_PARAM().WorldSizeHalf)
                vTemp.z += RwReal(dGET_WORLD_PARAM().WorldSizeHalf)
                vTemp.x = RwReal(RwInt32(vTemp.x / fSize) * fSize)
                vTemp.z = RwReal(RwInt32(vTemp.z / fSize) * fSize)
                vTemp.x -= RwReal(dGET_WORLD_PARAM().WorldSizeHalf)
                vTemp.z -= RwReal(dGET_WORLD_PARAM().WorldSizeHalf)

                if rwSphere.center.x < vTemp.x + rwSphere.radius or rwSphere.center.z < vTemp.z + rwSphere.radius or rwSphere.center.x > vTemp.x + fSize - rwSphere.radius or rwSphere.center.z > vTemp.z + fSize - rwSphere.radius:
                    AddSearchList(pName, pvPos)
            GetNtlResourceManager().UnLoad(pRes)
    for i in range(0, vecObsMesh.size()):
        acTempPath = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
        sprintf_s(acTempPath, NTL_MAX_DIR_PATH, "%s\\Tool\\ToolShareData\\NaviModel\\%s", dGET_WORLD_PARAM().CurWorkingFolderName, vecObsMesh.at(i).c_str())

        pRes = GetNtlResourceManager().LoadClump(acTempPath, "")
        DBO_ASSERT(pRes, "Resource load failed.")
        if pRes:
            pRpClump = pRes.GetClump()
            if pRpClump:
                SetClmupTransform(pRpClump, pvScale, pvRot, pvPos)

                rwSphere: "RwSphere" = None
                CalcClmupBoundingSphere(pRpClump, rwSphere)

                vTemp = rwSphere.center
                vTemp.x += RwReal(dGET_WORLD_PARAM().WorldSizeHalf)
                vTemp.z += RwReal(dGET_WORLD_PARAM().WorldSizeHalf)
                vTemp.x = RwReal(RwInt32(vTemp.x / fSize) * fSize)
                vTemp.z = RwReal(RwInt32(vTemp.z / fSize) * fSize)
                vTemp.x -= RwReal(dGET_WORLD_PARAM().WorldSizeHalf)
                vTemp.z -= RwReal(dGET_WORLD_PARAM().WorldSizeHalf)

                if rwSphere.center.x < vTemp.x + rwSphere.radius or rwSphere.center.z < vTemp.z + rwSphere.radius or rwSphere.center.x > vTemp.x + fSize - rwSphere.radius or rwSphere.center.z > vTemp.z + fSize - rwSphere.radius:
                    AddSearchList(pName, pvPos)
            GetNtlResourceManager().UnLoad(pRes)

def SetClmupTransform(self, pRpClump, pvScale, pvRot, pvPos) -> None:
    pRwFrame = RpClumpGetFrame(pRpClump)
    pRwMatrix = RwFrameGetMatrix(pRwFrame)

    rwMatrix: "RwMatrix" = None
    RwV3d vFront, vLeft, vUp

    RwMatrixRotate(rwMatrix, CNtlPLGlobal.m_vYAxisV3, pvRot.y, rwCOMBINEREPLACE)
    RwV3dTransformVector(vFront, CNtlPLGlobal.m_vZAxisV3, rwMatrix)
    RwV3dTransformVector(vLeft, CNtlPLGlobal.m_vXAxisV3, rwMatrix)

    RwMatrixRotate(rwMatrix, vLeft, pvRot.x, rwCOMBINEREPLACE)
    RwV3dTransformVector(vFront, vFront, rwMatrix)
    RwV3dTransformVector(vUp, CNtlPLGlobal.m_vYAxisV3, rwMatrix)

    RwMatrixScale(pRwMatrix, pvScale, rwCOMBINEREPLACE)
    RwMatrixRotate(pRwMatrix, CNtlPLGlobal.m_vYAxisV3, pvRot.y, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(pRwMatrix, vLeft, pvRot.x, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(pRwMatrix, vFront, pvRot.z, rwCOMBINEPOSTCONCAT)
    RwMatrixTranslate(pRwMatrix, pvPos, rwCOMBINEPOSTCONCAT)

    RwFrameUpdateObjects(pRwFrame)

def CalcClmupBoundingSphere(self, pRpClump, pRwSphere) -> None:
    pCurSphere: "RwSphere" = None
    pNext: "RpAtomic" = None
    pCurAtomic: "RpAtomic" = None
    NumSphere = 0
    pAtomicOfMaxRadius: "RpAtomic" = None
    LenMaxRadius: "RwReal" = None

    pRwSphere.center.x = 0.0
    pRwSphere.center.y = 0.0
    pRwSphere.center.z = 0.0
    pRwSphere.radius = 0.0




    if pRpClump.atomicList:
        pCurAtomic = pRpClump.atomicList
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            pNext = pCurAtomic.next
            pCurSphere = RwSphere(RpAtomicGetWorldBoundingSphere(pCurAtomic))

            if not NumSphere:
                LenMaxRadius = pCurSphere.radius
                pAtomicOfMaxRadius = pCurAtomic

                CNtlMath.MathRwV3dAssign(pRwSphere.center, pCurSphere.center.x, pCurSphere.center.y, pCurSphere.center.z)
            else:
                if LenMaxRadius < pCurSphere.radius:
                    LenMaxRadius = pCurSphere.radius
                    pAtomicOfMaxRadius = pCurAtomic

                pRwSphere.center.x += pCurSphere.center.x
                pRwSphere.center.y += pCurSphere.center.y
                pRwSphere.center.z += pCurSphere.center.z

            NumSphere += 1

            pCurAtomic = pNext
        if not (pCurAtomic != pRpClump.atomicList): break  # end of do-while

    pRwSphere.center.x /= NumSphere
    pRwSphere.center.y /= NumSphere
    pRwSphere.center.z /= NumSphere
    pRwSphere.radius = LenMaxRadius + sqrtf( (pRwSphere.center.x - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius).center.x) * (pRwSphere.center.x - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius).center.x) + (pRwSphere.center.y - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius).center.y) * (pRwSphere.center.y - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius).center.y) + (pRwSphere.center.z - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius).center.z) * (pRwSphere.center.z - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius).center.z) )

def GetPathEngineMeshName(self, pName, vecNaviMesh, vecObsMesh) -> None:
    findData: "WIN32_FIND_DATA" = None
    hfindFile: "HANDLE" = None

    # NaviMesh Find
    acNaviFind = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
    sprintf_s(acNaviFind, NTL_MAX_DIR_PATH, "%s\\Tool\\ToolShareData\\NaviModel\\%s_PE_Nav_*.dff", dGET_WORLD_PARAM().CurWorkingFolderName, pName)

    hfindFile = .FindFirstFile(acNaviFind, findData)
    if hfindFile != INVALID_HANDLE_VALUE:
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if findData.cFileName[0] != '.':
                if findData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
                    continue
                else:
                    vecNaviMesh.push_back(findData.cFileName)
        if not (.FindNextFile(hfindFile, findData)): break  # end of do-while

        .FindClose(hfindFile)

    acObstFind = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
    sprintf_s(acObstFind, NTL_MAX_DIR_PATH, "%s\\Tool\\ToolShareData\\NaviModel\\%s_PE_Obs_*.dff", dGET_WORLD_PARAM().CurWorkingFolderName, pName)

    hfindFile = .FindFirstFile(acObstFind, findData)
    if hfindFile != INVALID_HANDLE_VALUE:
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if findData.cFileName[0] != '.':
                if findData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
                    continue
                else:
                    vecObsMesh.push_back(findData.cFileName)
        if not (.FindNextFile(hfindFile, findData)): break  # end of do-while

        .FindClose(hfindFile)

def OnBnClickedBtnImport(self) -> None:
    if not CNtlWorldPathEngineManager.GetInstance().GetPathEngineMode():
        AfxMessageBox("Sorry... Use PathEngineMode.")
        GetDlgItem(IDC_BTN_IMPORT).EnableWindow(False)
        return

    CFileDialog FileDlg(True, "select Import texture", "*.png; *.bmp;", OFN_HIDEREADONLY | OFN_NOCHANGEDIR, "Data Files (*.png;*.bmp;)|*.png;*.bmp||")

    FileDlg.m_ofn.lpstrInitialDir = "tool\\saber\\texture\\Grid Map"

    if FileDlg.DoModal() == IDCANCEL:
        return

    if .AfxMessageBox("Are you sure?", MB_YESNO) == IDNO:
        return

    CProgressWnd WndProgress(self, "Import Image")
    acText = [None] * 256  # was char[256]

    WndProgress.GoModal()
    WndProgress.SetRange(0, dGET_WORLD_PARAM().WorldSectorNum * dGET_WORLD_PARAM().WorldSectorNum)

    m_pRwImage = RwImageRead(FileDlg.GetPathName().GetBuffer())

    dict mapPE

    for i in range(0, dGET_WORLD_PARAM().WorldSectorNum * dGET_WORLD_PARAM().WorldSectorNum):
        .sprintf_s(acText, 256, "%d / %d sectors Searching", i, dGET_WORLD_PARAM().WorldSectorNum * dGET_WORLD_PARAM().WorldSectorNum)
        WndProgress.SetText(acText)

        GenPathEngineTilePropertyFromImage(i, m_pRwImage, mapPE)

        WndProgress.StepIt()
        WndProgress.PeekAndPump()

    while not mapPE.empty():
        iIdx = mapPE.begin().first
        pList = mapPE.begin().second
        CNtlWorldPathEngineManager.GetInstance().SaveSwapFile(iIdx, pList)
        mapPE.erase(mapPE.begin())
        NTL_ARRAY_DELETE(pList)

    if m_pRwImage:
        RwImageDestroy(m_pRwImage)
        m_pRwImage = None

    GetSceneManager().GetWorld().GetWorldFieldMgr().RefreshFieldAll()
    GetSceneManager().GetWorld().GetWorldFieldMgr().SetAnotherField()

def GenPathEngineTilePropertyFromImage(self, iSectorIdx, pRwImage, mapPE) -> None:
    if pRwImage == None or iSectorIdx == -1:
        return
    pWFMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    pPEMgr = CNtlWorldPathEngineManager.GetInstance()
    # SECTOR
    vCurPos: "RwV3d" = None
    vCurPos.x = pWFMgr.m_pSectors[iSectorIdx].DatumPoint.x
    vCurPos.y = pWFMgr.m_pSectors[iSectorIdx].DatumPoint.y
    vCurPos.z = pWFMgr.m_pSectors[iSectorIdx].DatumPoint.z

    # TEXTURE SIZE
    #RwInt32 iTexWidth	= RwRasterGetWidth(pRwTexture->raster);
    #RwInt32 iTexHeight	= RwRasterGetHeight(pRwTexture->raster);
    iTexWidth = RwImageGetWidth(pRwImage)
    iTexHeight = RwImageGetHeight(pRwImage)

    # TEXTURE LOCK
    #DWORD *pBits = (DWORD*)RwRasterLock(pRwTexture->raster, 0, rwRASTERLOCKWRITE | rwRASTERLOCKREAD);

    pBits = RwImageGetPixels(pRwImage)

    # SECTOR VLIST
    pvList = NTL_NEW RwV3d [dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum]
    GetSceneManager().GetWorld().GetWorldFieldMgr().GetPosVertList(vCurPos, pvList)

    while True:  # was: for(RwInt32 z = static_cast<RwInt32>(pWFMgr->m_pSectors[iSectorIdx].DatumPoint.z - (dGET_WORLD_PARAM()->WorldSectorSize / 2)); z < static_cast<RwInt32>(pWFMgr->m_pSectors[iSectorIdx].DatumPoint.z + (dGET_WORLD_PARAM()->WorldSectorSize / 2)); z += pPEMgr->GetChunkSize())  TODO(snake): figure out what this loop does
        fDeltaZ = 1.0 - (RwReal(z + dGET_WORLD_PARAM().WorldSizeHalf) / RwReal(dGET_WORLD_PARAM().WorldSize))
        while True:  # was: for(RwInt32 x = static_cast<RwInt32>(pWFMgr->m_pSectors[iSectorIdx].DatumPoint.x - (dGET_WORLD_PARAM()->WorldSectorSize / 2)); x < static_cast<RwInt32>(pWFMgr->m_pSectors[iSectorIdx].DatumPoint.x + (dGET_WORLD_PARAM()->WorldSectorSize / 2)); x += pPEMgr->GetChunkSize())  TODO(snake): figure out what this loop does
            fDeltaX = 1.0 - (RwReal(x + dGET_WORLD_PARAM().WorldSizeHalf) / RwReal(dGET_WORLD_PARAM().WorldSize))

            # TEXTURE COLOR
            pDest = pBits + iTexWidth * RwInt32(RwReal(iTexHeight - 1) * fDeltaZ) + RwInt32(RwReal(iTexWidth - 1) * fDeltaX)
            ARGB = *pDest
            A = (((*pDest) & 0xff000000) >> 24)
            R = (((*pDest) & 0x00ff0000) >> 16)
            G = (((*pDest) & 0x0000ff00) >> 8)
            B = (((*pDest) & 0x000000ff) >> 0)

            vCurPos.x = RwReal(x)
            vCurPos.y = -999.0
            vCurPos.z = RwReal(z)
            if R == 255 and G == 255 and B == 255:
                vCurPos.y = RpNtlWorldSectorGetHeight(pWFMgr.m_pSectors[iSectorIdx], vCurPos, pvList)

            if vCurPos.y == -999.0:
                SetPathEngineTileProperty(vCurPos, RwRealMAXVAL, mapPE)
            else:
                SetPathEngineTileProperty(vCurPos, vCurPos.y, mapPE)

    # TEXTURE UNLOCK
    #RwRasterUnlock(pRwTexture->raster);
    NTL_ARRAY_DELETE(pvList)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
