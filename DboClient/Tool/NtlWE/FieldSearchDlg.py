# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/FieldSearchDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/FieldSearchDlg.cpp` (1635 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# FieldSearchDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)

from NtlWorldInterface import *  # noqa: F403 (it is fine)

from FieldUIManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWeControlUi import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)

from NtlWorldSectorinfo import *  # noqa: F403 (it is fine)

from CameraAttrDlg import *  # noqa: F403 (it is fine)
from FieldSearchDlg import *  # noqa: F403 (it is fine)

from ProgressWnd import *  # noqa: F403 (it is fine)
from NtlWEUtil import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

# CFieldSearchDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CFieldSearchDlg::IDD, pParent)
        def m_strSearch(_T) -> ",":
            def m_strFieldIdx(_T) -> ",":
                def m_bSearchObject(arg0) -> ",":
                    def m_bSearchEffect(arg0) -> ",":
                        def m_bSearchSE(arg0) -> ",":
                            def m_strSelectError(_T) -> ",":
                                def m_bSearchFieldAll(arg0) -> ",":
                                    def m_strListCnt(_T) -> ",":
                                        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_SEARCH_TEXT, m_strSearch)
    DDX_Control(pDX, IDC_SEARCH_LIST, m_listSearch)
    DDX_Text(pDX, IDC_SEARCH_FIELD_IDX, m_strFieldIdx)
    DDX_Check(pDX, IDC_CHECK_OBJECT, m_bSearchObject)
    DDX_Check(pDX, IDC_CHECK_EFFECT, m_bSearchEffect)
    DDX_Check(pDX, IDC_CHECK_SE, m_bSearchSE)
    DDX_Text(pDX, IDC_SEARCH_SELECT_ERROR, m_strSelectError)
    DDX_Check(pDX, IDC_CHECK_FIELD_ALL, m_bSearchFieldAll)
    DDX_Text(pDX, IDC_LIST_CNT_TEXT, m_strListCnt)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedOk):
        def ON_BN_CLICKED(arg0, OnBnClickedCancel):
            def ON_NOTIFY(arg0, arg1, OnLvnColumnClickList):
                def ON_BN_CLICKED(arg0, OnBnClickedCheckObject):
                    def ON_BN_CLICKED(arg0, OnBnClickedCheckEffect):
                        def ON_BN_CLICKED(arg0, OnBnClickedCheckSe):
                            def ON_BN_CLICKED(arg0, OnBnClickedSearchPortal):
                                def ON_NOTIFY(arg0, arg1, OnLvnItemchangedSearchList):
                                    def END_MESSAGE_MAP():


                                        # CFieldSearchDlg 메시지 처리기입니다.

                                        def PreTranslateMessage(self, pMsg) -> "BOOL":
                                            if pMsg.hwnd == GetDlgItem(IDC_SEARCH_TEXT).m_hWnd and pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
                                                UpdateSearchList()
                                                return True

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

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    m_listSearch.InsertColumn(ESEARCHLIST_FIELD_INDEX, "Field Idx", LVCFMT_CENTER, 80)
    m_listSearch.InsertColumn(ESEARCHLIST_FIELD_TYPE, "Type", LVCFMT_CENTER, 80)
    m_listSearch.InsertColumn(ESEARCHLIST_FIELD_NAME, "Name", LVCFMT_CENTER, 80)
    m_listSearch.InsertColumn(ESEARCHLIST_FIELD_POS_X, "Pos.X", LVCFMT_CENTER, 80)
    m_listSearch.InsertColumn(ESEARCHLIST_FIELD_POS_Y, "Pos.Y", LVCFMT_CENTER, 80)
    m_listSearch.InsertColumn(ESEARCHLIST_FIELD_POS_Z, "Pos.Z", LVCFMT_CENTER, 80)
    m_listSearch.SetExtendedStyle(LVS_EX_GRIDLINES | LVS_EX_FULLROWSELECT)

    UpdateData(False)

    return True

def OnBnClickedOk(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    OnOK()

def OnBnClickedCancel(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    OnCancel()

def InitFieldSearch(self) -> None:
    UpdateData(True)

    m_listSearch.DeleteAllItems()
    m_vecFieldIdx.clear()

    m_strSearch = ""
    m_strSelectError = "0.01"

    IsAField = dGETHDL().m_pFieldUIManager.IsSingleSelected()
    pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()

    if IsAField:
        CurFieldMidPosInUI = dGETHDL().m_pFieldUIManager.GetFieldMidPos()
        CurFieldMidPosInWorld = dGETHDL().m_pFieldUIManager.GetWorldPT(CurFieldMidPosInUI)
        ((AfxGetApp())).m_NtlWEApplication.GetNtlGameCamera().ClampTranslation(CurFieldMidPosInWorld, False)
        m_vecFieldIdx.push_back(pFieldMgr.GetFieldIdx(CurFieldMidPosInWorld))
    else:
        RTInUI = dGETHDL().m_pFieldUIManager.GetFieldDragInfo()
        RwV3d STmp, ETmp
        STmp.x = RwReal(RTInUI.left)
        STmp.z = RwReal(RTInUI.top)
        ETmp.x = RwReal(RTInUI.right)
        ETmp.z = RwReal(RTInUI.bottom)
        SPos = dGETHDL().m_pFieldUIManager.GetWorldPT(STmp)
        EPos = dGETHDL().m_pFieldUIManager.GetWorldPT(ETmp)
        ((AfxGetApp())).m_NtlWEApplication.GetNtlGameCamera().ClampTranslation(SPos, False)
        ((AfxGetApp())).m_NtlWEApplication.GetNtlGameCamera().ClampTranslation(EPos, False)

        while True:  # was: for(RwReal i = EPos.z; i <= SPos.z - dGET_WORLD_PARAM()->WorldFieldSize; i += dGET_WORLD_PARAM()->WorldFieldSize)  TODO(snake): figure out what this loop does
            while True:  # was: for(RwReal j = EPos.x; j <= SPos.x - dGET_WORLD_PARAM()->WorldFieldSize; j += dGET_WORLD_PARAM()->WorldFieldSize)  TODO(snake): figure out what this loop does
                CurPos: "RwV3d" = None
                CurPos.x = j + (dGET_WORLD_PARAM().WorldFieldSize / 2.0)
                CurPos.z = i + (dGET_WORLD_PARAM().WorldFieldSize / 2.0)
                m_vecFieldIdx.push_back(pFieldMgr.GetFieldIdx(CurPos))

    m_strFieldIdx.Format("Count(%d)", m_vecFieldIdx.size())
    m_strListCnt.Format("(0/0)")

    cTemp = [None] * 32  # was char[32]
    for i in range(0, m_vecFieldIdx.size()):
        m_strFieldIdx += "\r\n"
        m_strFieldIdx += "Field("; m_strFieldIdx += itoa(m_vecFieldIdx.at(i), cTemp, 10); m_strFieldIdx += ")"

    UpdateData(False)

def UpdateSearchList(self) -> None:
    #
    # WorldFileFormat - SectorInfo
    # WorldEditor에서 Object, SE, Effect를 검색하기 위해 사용되는 부분이다.

    UpdateData(True)

    m_listSearch.DeleteAllItems()

    # 	if (!m_strSearch.GetLength())
    # 	{
    # 		return;
    # 	}
    CProgressWnd WndProgress(self, "Search Dialog")
    iRange: "RwInt32" = None
    cText = [None] * 256  # was RwChar[256]

    WndProgress.GoModal()
    if m_bSearchFieldAll:
        iRange = dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum
        WndProgress.SetRange(0, iRange)
        for i in range(0, iRange):
            .sprintf_s(cText, 256, "%d / %d fields Searching", i, iRange)
            WndProgress.SetText(cText)

            Search(i)

            WndProgress.StepIt()
            WndProgress.PeekAndPump()
    else:
        iRange = m_vecFieldIdx.size()
        for i in range(0, iRange):
            .sprintf_s(cText, 256, "%d / %d fields Searching", i, iRange)
            WndProgress.SetText(cText)

            Search(m_vecFieldIdx.at(i))

            WndProgress.StepIt()
            WndProgress.PeekAndPump()
    WndProgress.DestroyWindow()

    if m_listSearch.GetItemCount():
        for i in range(0, ESEARCHLIST_FIELD_NUM):
            m_listSearch.SetColumnWidth(i, LVSCW_AUTOSIZE)
    m_strListCnt.Format("(%d/%d)", m_listSearch.GetSelectedCount(), m_listSearch.GetItemCount())

    UpdateData(False)

def Search(self, iFieldIdx) -> None:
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

        # Doodads
        if m_bSearchObject:
            iNum: "RwInt32" = None
            cName = [None] * 128  # was RwChar[128]
            vPos: "RwV3d" = None

            CopyMemory(iNum, pFileMemPos, len(RwInt32))
            pFileMemPos += len(RwInt32)
            for i in range(0, iNum):
                # Obj. Name
                if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
                    CopyMemory(cName, pFileMemPos, len(RwChar) * 128)
                    pFileMemPos += len(RwChar) * 128
                elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
                    uiLength = 0
                    CopyMemory(uiLength, pFileMemPos, len(RwUInt32))
                    pFileMemPos += len(RwUInt32)

                    CopyMemory(cName, pFileMemPos, len(RwChar) * uiLength)
                    pFileMemPos += (len(RwChar) * uiLength)
                    cName[uiLength] = '\0'

                # Scaling
                pFileMemPos += len(RwV3d)

                # Rotation
                pFileMemPos += len(RwV3d)

                # Translation
                CopyMemory(vPos, pFileMemPos, len(RwV3d))
                pFileMemPos += len(RwV3d)

                uiObjectType: "RwUInt32" = None
                CopyMemory(uiObjectType, pFileMemPos, len(RwUInt32))
                pFileMemPos += len(RwUInt32)

                if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
                    # Object Propperty Range
                    pFileMemPos = CNtlPLObjectTypeHasProperty.SkipToFileMem(pFileMemPos)

                # Trigger Obj Serial Id
                pFileMemPos += len(RwUInt32)

                if GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
                    pFileMemPos += (len(RwUInt32))  # Object  serial id

                # Obj. Name Index
                pFileMemPos += len(DWORD)

                # Visibility Distance
                pFileMemPos += len(RwReal)

                if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
                    # enable trigger : enable selection : enable alterable : enable portal : enable path engine collision : enable shadowprop
                    pFileMemPos += (len(RwBool)) + (len(RwBool)) + (len(RwBool)) + (len(RwBool)) + (len(RwBool)) + (len(RwBool))
                elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
                    pFileMemPos += (len(RwUInt32))

                # Project Shadow
                pFileMemPos = CNtlPLObject.SkipPSMapToFileMem(pFileMemPos)


                # milepost
                bMilePost: "RwBool" = None
                CopyMemory(bMilePost, pFileMemPos, len(RwBool))
                pFileMemPos += len(RwBool)

                if bMilePost:
                    pFileMemPos += len(RwUInt32)

                # attach light object skip
                pFileMemPos = CNtlPLObject.SkipLightObjectAttachDataToFileMem(pFileMemPos)

                if GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
                    pFileMemPos = CNtlPLObject.SkipLightmapToFileMem(pFileMemPos)

                if IsInString(cName, m_strSearch.GetBuffer()):
                    AddSearchList(iFieldIdx, "Object", cName, vPos)
        else:
            pFileMemPos = GetNtlWorldSectorInfo().SectorObjectSkipToFileMem(pFileMemPos, AW_HEGITHFIELD)


        pFileMemPos = GetNtlWorldSectorInfo().SectorWaterSkipToFileMem(pFileMemPos)
        pFileMemPos = GetNtlWorldSectorInfo().SectorShadowSkipToFileMem(pFileMemPos)

        # Effect
        if m_bSearchEffect:
            iNum: "RwInt32" = None
            cName = [None] * 128  # was RwChar[128]
            vPos: "RwV3d" = None

            CopyMemory(iNum, pFileMemPos, len(RwInt32))
            pFileMemPos += len(RwInt32)

            for i in range(0, iNum):
                # Effect. Name
                if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
                    CopyMemory(cName, pFileMemPos, len(RwChar) * 128)
                    pFileMemPos += len(RwChar) * 128
                elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
                    uiLength = 0

                    CopyMemory(uiLength, pFileMemPos, len(RwUInt32))
                    pFileMemPos += len(RwUInt32)

                    CopyMemory(cName, pFileMemPos, len(RwChar) * uiLength)
                    cName[uiLength] = '\0'
                    pFileMemPos += len(RwChar) * uiLength


                # Scaling
                pFileMemPos += len(RwV3d)

                # Rotation
                pFileMemPos += len(RwV3d)

                # Translation
                CopyMemory(vPos, pFileMemPos, len(RwV3d))
                pFileMemPos += len(RwV3d)

                # Visibility Distance
                pFileMemPos += len(RwReal)

                if IsInString(cName, m_strSearch.GetBuffer()):
                    AddSearchList(iFieldIdx, "Effect", cName, vPos)
        else:
            pFileMemPos = GetNtlWorldSectorInfo().SectorEffectSkipToFileMem(pFileMemPos)

        # SE
        if m_bSearchSE:
            iNum: "RwInt32" = None
            cName = [None] * 128  # was RwChar[128]
            vPos: "RwV3d" = None

            CopyMemory(iNum, pFileMemPos, len(RwInt32))
            pFileMemPos += len(RwInt32)

            for i in range(0, iNum):
                # Name
                if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
                    CopyMemory(cName, pFileMemPos, len(RwChar) * 32)
                    pFileMemPos += len(RwChar) * 32
                elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
                    uiLength = 0

                    CopyMemory(uiLength, pFileMemPos, len(RwUInt32))
                    pFileMemPos += len(RwUInt32)

                    CopyMemory(cName, pFileMemPos, len(RwChar) * uiLength)
                    cName[uiLength] = '\0'
                    pFileMemPos += len(RwChar) * uiLength

                # Vol, Radius Min, Max
                pFileMemPos += len(RwReal) + len(RwReal) + len(RwReal)

                # Translation
                CopyMemory(vPos, pFileMemPos, len(RwV3d))
                pFileMemPos += len(RwV3d)

                if IsInString(cName, m_strSearch.GetBuffer()):
                    AddSearchList(iFieldIdx, "Sound", cName, vPos)

            # CZ-BGM
            CopyMemory(iNum, pFileMemPos, len(RwInt32))
            pFileMemPos += len(RwInt32)

            for i in range(0, iNum):
                # Name
                if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
                    CopyMemory(cName, pFileMemPos, len(RwChar) * 32)
                    pFileMemPos += len(RwChar) * 32
                elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
                    uiLength = 0

                    CopyMemory(uiLength, pFileMemPos, len(RwUInt32))
                    pFileMemPos += len(RwUInt32)

                    CopyMemory(cName, pFileMemPos, len(RwChar) * uiLength)
                    cName[uiLength] = '\0'
                    pFileMemPos += len(RwChar) * uiLength

                # Vol
                #pFileMemPos += sizeof(RwReal);
                # VRadius
                pFileMemPos += len(RwReal)

                # Translation
                CopyMemory(vPos, pFileMemPos, len(RwV3d))
                pFileMemPos += len(RwV3d)

                if IsInString(cName, m_strSearch.GetBuffer()):
                    AddSearchList(iFieldIdx, "Sound", cName, vPos)
        else:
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

def AddSearchList(self, iFieldIdx, pcType, pcName, pvPos) -> None:
    strData = [None] * ESEARCHLIST_FIELD_NUM  # was CString[ESEARCHLIST_FIELD_NUM]

    strData[ESEARCHLIST_FIELD_INDEX].Format("%d", iFieldIdx)
    strData[ESEARCHLIST_FIELD_TYPE].Format("%s", pcType)
    strData[ESEARCHLIST_FIELD_NAME].Format("%s", pcName)
    strData[ESEARCHLIST_FIELD_POS_X].Format("%.2f", pvPos.x)
    strData[ESEARCHLIST_FIELD_POS_Y].Format("%.2f", pvPos.y)
    strData[ESEARCHLIST_FIELD_POS_Z].Format("%.2f", pvPos.z)

    lvi: "LVITEM" = None
    lvi.mask = LVIF_TEXT
    lvi.iItem = m_listSearch.GetItemCount()
    lvi.iImage = 0
    for i in range(0, ESEARCHLIST_FIELD_NUM):
        lvi.iSubItem = i
        lvi.pszText = (strData[i].GetBuffer())
        if i == ESEARCHLIST_FIELD_INDEX:
            m_listSearch.InsertItem(lvi)
        else:
            m_listSearch.SetItem(lvi)

def IsInString(self, pSrc, pCmp) -> "RwBool":

    strSrc = pSrc
    strCmp = pCmp

    iLenSrc = strSrc.GetLength()
    iLenCmp = strCmp.GetLength()

    # 	if (iLenSrc >= iLenCmp)
    # 	{
    # 		strSrc.MakeUpper();
    # 		strCmp.MakeUpper();
    # 		for (char* pC = strSrc.GetBuffer(); pC <= strSrc.GetBuffer() + iLenSrc - iLenCmp; ++pC)
    # 		{
    # 			if (!strncmp(pC, strCmp.GetBuffer(), iLenCmp))
    # 			{
    # 				return TRUE;
    # 			}
    # 		}
    # 	}

    # 	if (iLenSrc >= iLenCmp)
    # 	{
    # 		strSrc.MakeUpper();
    # 		strCmp.MakeUpper();
    #
    # 		for (int i = 0; i < iLenSrc - iLenCmp; ++i)
    # 		{
    # 			if (strSrc.Mid(i, iLenCmp) == strCmp)
    # 			{
    # 				return TRUE;
    # 			}
    # 		}
    # 	}

    # 	if (iLenSrc >= iLenCmp)
    # 	{
    # 		strSrc.MakeUpper();
    # 		strCmp.MakeUpper();
    #
    # 		RwInt32 iPos = 0;
    # 		do
    # 		{
    # 			iPos = strSrc.Find(strCmp.GetBuffer(), iPos);
    # 			if (strSrc.Mid(iPos, iLenCmp) == strCmp)
    # 			{
    # 				return TRUE;
    # 			}
    # 		} while (iPos != -1 && iPos <= iLenSrc - iLenCmp);
    # 	}


    strSrc.MakeUpper()
    strCmp.MakeUpper()

    iPos = strSrc.Find(strCmp.GetBuffer())
    while iPos != -1 and iPos <= iLenSrc - iLenCmp:
        if strSrc.Mid(iPos, iLenCmp) == strCmp:
            return True
        iPos = strSrc.Find(strCmp.GetBuffer(), iPos)

    return False

def OnSortData(self, _Index) -> "RwBool":
    pLc = GetDlgItem(IDC_SEARCH_LIST)
    totItems = pLc.GetItemCount()

    # Callback Item Setting
    for i in range(0, totItems):
        dw = pLc.GetItemData(i)
        txt = pLc.GetItemText(i, _Index)

        pLc.SetItemData(i, (CSortData(txt, dw)))

    if _Index == 1 or _Index == 2:
        pLc.SortItems(StringCompare, m_AscendingSortFlags[_Index])
    else:
        pLc.SortItems(NumberCompare, m_AscendingSortFlags[_Index])

    for i in range(0, totItems):
        pItem = (pLc.GetItemData(i))
        ASSERT(pItem)

        pLc.SetItemData(i, pItem.m_dw)

        del pItem

    return True

def OnLvnColumnClickList(self, pNMHDR, pResult) -> None:
    pNMLV = LPNMLISTVIEW(pNMHDR)

    if not OnSortData(pNMLV.iSubItem):
        return

    m_AscendingSortFlags[pNMLV.iSubItem] = not m_AscendingSortFlags[pNMLV.iSubItem]

    *pResult = 0

def OnBnClickedCheckObject(self) -> None:
    pass  # TODO(snake): port the rest of this
    #UpdateSearchList();

def OnBnClickedCheckEffect(self) -> None:
    pass  # TODO(snake): port the rest of this
    #UpdateSearchList();

def OnBnClickedCheckSe(self) -> None:
    pass  # TODO(snake): port the rest of this
    #UpdateSearchList();

def OnBnClickedSearchPortal(self) -> None:
    iItem = m_listSearch.GetSelectionMark()

    if iItem != -1:
        vPortal: "RwV3d" = None
        vPortal.x = RwReal(atof(m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_POS_X).GetBuffer()))
        vPortal.y = RwReal(atof(m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_POS_Y).GetBuffer()))
        vPortal.z = RwReal(atof(m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_POS_Z).GetBuffer()))

        GetSceneManager().GetWorld().SetPortalPosition(vPortal)

        # force the camera to be free
        CNtlWeControlUi.GetInstance().SetActiveWeController(dGETAPP().GetNtlGameCamera())
        dGETFRM().m_pCameraPortal.SetCurCamMode(0)

        fSelectError = RwReal(atof(m_strSelectError.GetBuffer()))

        if m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_TYPE) == "Object":
            (AfxGetMainWnd()).OnPaletteOrnament()
            dGETAPP().Update(0.0, 0.0)

            iSectorIdx = dGETMGR().GetSectorIdx(vPortal)
            if iSectorIdx:
                pSector = &dGETMGR().m_pSectors[iSectorIdx]
                for i in range(0, pSector.m_vecNtlPLEntityOrnament.size()):
                    if m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_NAME) == pSector.m_vecNtlPLEntityOrnament[i].GetName():
                        if RwV3dLength(&(vPortal - pSector.m_vecNtlPLEntityOrnament[i].GetPosition())) < fSelectError:
                            dGETHDL().AddSelectedObject(pSector.m_vecNtlPLEntityOrnament[i])

                    # if (m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_NAME) == pSector->m_vecNtlPLEntityOrnament[i]->GetName() &&
                    # static_cast<RwInt32>(vPortal.x) == static_cast<RwInt32>(pSector->m_vecNtlPLEntityOrnament[i]->GetPosition().x) &&
                    # static_cast<RwInt32>(vPortal.y) == static_cast<RwInt32>(pSector->m_vecNtlPLEntityOrnament[i]->GetPosition().y) &&
                    # static_cast<RwInt32>(vPortal.z) == static_cast<RwInt32>(pSector->m_vecNtlPLEntityOrnament[i]->GetPosition().z))
                    # {
                    # dGETHDL()->AddSelectedObject(pSector->m_vecNtlPLEntityOrnament[i]);
                    # break;
                    # }
        elif m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_TYPE) == "Effect":
            (AfxGetMainWnd()).OnPaletteEffect()
            dGETAPP().Update(0.0, 0.0)

            iSectorIdx = dGETMGR().GetSectorIdx(vPortal)
            if iSectorIdx:
                pSector = &dGETMGR().m_pSectors[iSectorIdx]
                for i in range(0, pSector.m_vecNtlPLEntityEffect.size()):
                    if m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_NAME) == pSector.m_vecNtlPLEntityEffect[i].GetName():
                        if RwV3dLength(&(vPortal - pSector.m_vecNtlPLEntityEffect[i].GetPosition())) < fSelectError:
                            dGETHDL().AddSelectedEffect(pSector.m_vecNtlPLEntityEffect[i])

                    # if (m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_NAME) == pSector->m_vecNtlPLEntityEffect[i]->GetName() &&
                    # static_cast<RwInt32>(vPortal.x) == static_cast<RwInt32>(pSector->m_vecNtlPLEntityEffect[i]->GetPosition().x) &&
                    # static_cast<RwInt32>(vPortal.y) == static_cast<RwInt32>(pSector->m_vecNtlPLEntityEffect[i]->GetPosition().y) &&
                    # static_cast<RwInt32>(vPortal.z) == static_cast<RwInt32>(pSector->m_vecNtlPLEntityEffect[i]->GetPosition().z))
                    # {
                    # dGETHDL()->AddSelectedEffect(pSector->m_vecNtlPLEntityEffect[i]);
                    # break;
                    # }
        elif m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_TYPE) == "Sound":
            (AfxGetMainWnd()).OnPaletteSE()
            dGETAPP().Update(0.0, 0.0)

            iSectorIdx = dGETMGR().GetSectorIdx(vPortal)
            if iSectorIdx:
                pSector = &dGETMGR().m_pSectors[iSectorIdx]
                for i in range(0, pSector.m_vecNtlPLEntitySound.size()):
                    if m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_NAME) == pSector.m_vecNtlPLEntitySound[i].GetName():
                        if RwV3dLength(&(vPortal - pSector.m_vecNtlPLEntitySound[i].GetPosition())) < fSelectError:
                            dGETHDL().AddSelectedSE(pSector.m_vecNtlPLEntitySound[i])

                for i in range(0, pSector.m_vecNtlPLEntitySoundBGM.size()):
                    if m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_NAME) == pSector.m_vecNtlPLEntitySoundBGM[i].GetName():
                        if RwV3dLength(&(vPortal - pSector.m_vecNtlPLEntitySoundBGM[i].GetPosition())) < fSelectError:
                            dGETHDL().AddSelectedSE(pSector.m_vecNtlPLEntitySoundBGM[i])
def OnLvnItemchangedSearchList(self, pNMHDR, pResult) -> None:
    pNMLV = LPNMLISTVIEW(pNMHDR)

    UpdateData(True)
    m_strListCnt.Format("(%d/%d)", m_listSearch.GetSelectedCount(), m_listSearch.GetItemCount())
    UpdateData(False)

    *pResult = 0

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

# CFieldSearchDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CFieldSearchDlg::IDD, pParent)
        def m_strSearch(_T) -> ",":
            def m_strFieldIdx(_T) -> ",":
                def m_bSearchObject(arg0) -> ",":
                    def m_bSearchEffect(arg0) -> ",":
                        def m_bSearchSE(arg0) -> ",":
                            def m_strSelectError(_T) -> ",":
                                def m_bSearchFieldAll(arg0) -> ",":
                                    def m_strListCnt(_T) -> ",":
                                        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_SEARCH_TEXT, m_strSearch)
    DDX_Control(pDX, IDC_SEARCH_LIST, m_listSearch)
    DDX_Text(pDX, IDC_SEARCH_FIELD_IDX, m_strFieldIdx)
    DDX_Check(pDX, IDC_CHECK_OBJECT, m_bSearchObject)
    DDX_Check(pDX, IDC_CHECK_EFFECT, m_bSearchEffect)
    DDX_Check(pDX, IDC_CHECK_SE, m_bSearchSE)
    DDX_Text(pDX, IDC_SEARCH_SELECT_ERROR, m_strSelectError)
    DDX_Check(pDX, IDC_CHECK_FIELD_ALL, m_bSearchFieldAll)
    DDX_Text(pDX, IDC_LIST_CNT_TEXT, m_strListCnt)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedOk):
        def ON_BN_CLICKED(arg0, OnBnClickedCancel):
            def ON_NOTIFY(arg0, arg1, OnLvnColumnClickList):
                def ON_BN_CLICKED(arg0, OnBnClickedCheckObject):
                    def ON_BN_CLICKED(arg0, OnBnClickedCheckEffect):
                        def ON_BN_CLICKED(arg0, OnBnClickedCheckSe):
                            def ON_BN_CLICKED(arg0, OnBnClickedSearchPortal):
                                def ON_NOTIFY(arg0, arg1, OnLvnItemchangedSearchList):
                                    def END_MESSAGE_MAP():


                                        # CFieldSearchDlg 메시지 처리기입니다.

                                        def PreTranslateMessage(self, pMsg) -> "BOOL":
                                            if pMsg.hwnd == GetDlgItem(IDC_SEARCH_TEXT).m_hWnd and pMsg.message == WM_KEYDOWN and pMsg.wParam == VK_RETURN:
                                                UpdateSearchList()
                                                return True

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

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    m_listSearch.InsertColumn(ESEARCHLIST_FIELD_INDEX, "Field Idx", LVCFMT_CENTER, 80)
    m_listSearch.InsertColumn(ESEARCHLIST_FIELD_TYPE, "Type", LVCFMT_CENTER, 80)
    m_listSearch.InsertColumn(ESEARCHLIST_FIELD_NAME, "Name", LVCFMT_CENTER, 80)
    m_listSearch.InsertColumn(ESEARCHLIST_FIELD_POS_X, "Pos.X", LVCFMT_CENTER, 80)
    m_listSearch.InsertColumn(ESEARCHLIST_FIELD_POS_Y, "Pos.Y", LVCFMT_CENTER, 80)
    m_listSearch.InsertColumn(ESEARCHLIST_FIELD_POS_Z, "Pos.Z", LVCFMT_CENTER, 80)
    m_listSearch.SetExtendedStyle(LVS_EX_GRIDLINES | LVS_EX_FULLROWSELECT)

    UpdateData(False)

    return True

def OnBnClickedOk(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    OnOK()

def OnBnClickedCancel(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    OnCancel()

def InitFieldSearch(self) -> None:
    UpdateData(True)

    m_listSearch.DeleteAllItems()
    m_vecFieldIdx.clear()

    m_strSearch = ""
    m_strSelectError = "0.01"

    IsAField = dGETHDL().m_pFieldUIManager.IsSingleSelected()
    pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()

    if IsAField:
        CurFieldMidPosInUI = dGETHDL().m_pFieldUIManager.GetFieldMidPos()
        CurFieldMidPosInWorld = dGETHDL().m_pFieldUIManager.GetWorldPT(CurFieldMidPosInUI)
        ((AfxGetApp())).m_NtlWEApplication.GetNtlGameCamera().ClampTranslation(CurFieldMidPosInWorld, False)
        m_vecFieldIdx.push_back(pFieldMgr.GetFieldIdx(CurFieldMidPosInWorld))
    else:
        RTInUI = dGETHDL().m_pFieldUIManager.GetFieldDragInfo()
        RwV3d STmp, ETmp
        STmp.x = RwReal(RTInUI.left)
        STmp.z = RwReal(RTInUI.top)
        ETmp.x = RwReal(RTInUI.right)
        ETmp.z = RwReal(RTInUI.bottom)
        SPos = dGETHDL().m_pFieldUIManager.GetWorldPT(STmp)
        EPos = dGETHDL().m_pFieldUIManager.GetWorldPT(ETmp)
        ((AfxGetApp())).m_NtlWEApplication.GetNtlGameCamera().ClampTranslation(SPos, False)
        ((AfxGetApp())).m_NtlWEApplication.GetNtlGameCamera().ClampTranslation(EPos, False)

        while True:  # was: for(RwReal i = EPos.z; i <= SPos.z - dGET_WORLD_PARAM()->WorldFieldSize; i += dGET_WORLD_PARAM()->WorldFieldSize)  TODO(snake): figure out what this loop does
            while True:  # was: for(RwReal j = EPos.x; j <= SPos.x - dGET_WORLD_PARAM()->WorldFieldSize; j += dGET_WORLD_PARAM()->WorldFieldSize)  TODO(snake): figure out what this loop does
                CurPos: "RwV3d" = None
                CurPos.x = j + (dGET_WORLD_PARAM().WorldFieldSize / 2.0)
                CurPos.z = i + (dGET_WORLD_PARAM().WorldFieldSize / 2.0)
                m_vecFieldIdx.push_back(pFieldMgr.GetFieldIdx(CurPos))

    m_strFieldIdx.Format("Count(%d)", m_vecFieldIdx.size())
    m_strListCnt.Format("(0/0)")

    cTemp = [None] * 32  # was char[32]
    for i in range(0, m_vecFieldIdx.size()):
        m_strFieldIdx += "\r\n"
        m_strFieldIdx += "Field("; m_strFieldIdx += itoa(m_vecFieldIdx.at(i), cTemp, 10); m_strFieldIdx += ")"

    UpdateData(False)

def UpdateSearchList(self) -> None:
    #
    # WorldFileFormat - SectorInfo
    # WorldEditor에서 Object, SE, Effect를 검색하기 위해 사용되는 부분이다.

    UpdateData(True)

    m_listSearch.DeleteAllItems()

    # 	if (!m_strSearch.GetLength())
    # 	{
    # 		return;
    # 	}
    CProgressWnd WndProgress(self, "Search Dialog")
    iRange: "RwInt32" = None
    cText = [None] * 256  # was RwChar[256]

    WndProgress.GoModal()
    if m_bSearchFieldAll:
        iRange = dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum
        WndProgress.SetRange(0, iRange)
        for i in range(0, iRange):
            .sprintf_s(cText, 256, "%d / %d fields Searching", i, iRange)
            WndProgress.SetText(cText)

            Search(i)

            WndProgress.StepIt()
            WndProgress.PeekAndPump()
    else:
        iRange = m_vecFieldIdx.size()
        for i in range(0, iRange):
            .sprintf_s(cText, 256, "%d / %d fields Searching", i, iRange)
            WndProgress.SetText(cText)

            Search(m_vecFieldIdx.at(i))

            WndProgress.StepIt()
            WndProgress.PeekAndPump()
    WndProgress.DestroyWindow()

    if m_listSearch.GetItemCount():
        for i in range(0, ESEARCHLIST_FIELD_NUM):
            m_listSearch.SetColumnWidth(i, LVSCW_AUTOSIZE)
    m_strListCnt.Format("(%d/%d)", m_listSearch.GetSelectedCount(), m_listSearch.GetItemCount())

    UpdateData(False)

def Search(self, iFieldIdx) -> None:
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

        # Doodads
        if m_bSearchObject:
            iNum: "RwInt32" = None
            cName = [None] * 128  # was RwChar[128]
            vPos: "RwV3d" = None

            CopyMemory(iNum, pFileMemPos, len(RwInt32))
            pFileMemPos += len(RwInt32)
            for i in range(0, iNum):
                # Obj. Name
                CopyMemory(cName, pFileMemPos, len(RwChar) * 128)
                pFileMemPos += len(RwChar) * 128

                # Scaling
                pFileMemPos += len(RwV3d)

                # Rotation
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
                # Object Serial Id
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

                # attach light object skip
                iLightObjectNum: "RwInt32" = None
                CopyMemory(iLightObjectNum, pFileMemPos, len(RwInt32))
                pFileMemPos += len(RwInt32)

                for j in range(0, iLightObjectNum):
                    pFileMemPos += len(RwChar) * MAX_ATTR_BONE_NAME

                    pFileMemPos += len(RpLightType)
                    pFileMemPos += len(RwBool)

                    pFileMemPos += len(RwV3d)

                    pFileMemPos += len(RwV3d)
                    pFileMemPos += len(RwRGBAReal)
                    pFileMemPos += len(RwReal)
                    pFileMemPos += len(RwReal)

                    pFileMemPos += len(RwBool)
                    pFileMemPos += len(RwBool)

                if IsInString(cName, m_strSearch.GetBuffer()):
                    AddSearchList(iFieldIdx, "Object", cName, vPos)
        else:
            pFileMemPos = CNtlWorldFileMemAccessor.Skip_Doodads(pFileMemPos)

        pFileMemPos = CNtlWorldFileMemAccessor.Skip_Water(pFileMemPos)
        pFileMemPos = CNtlWorldFileMemAccessor.Skip_Shadow(pFileMemPos)

        # Effect
        if m_bSearchEffect:
            iNum: "RwInt32" = None
            cName = [None] * 128  # was RwChar[128]
            vPos: "RwV3d" = None

            CopyMemory(iNum, pFileMemPos, len(RwInt32))
            pFileMemPos += len(RwInt32)

            for i in range(0, iNum):
                # Effect. Name
                CopyMemory(cName, pFileMemPos, len(RwChar) * 128)
                pFileMemPos += len(RwChar) * 128

                # Scaling
                pFileMemPos += len(RwV3d)

                # Rotation
                pFileMemPos += len(RwV3d)

                # Translation
                CopyMemory(vPos, pFileMemPos, len(RwV3d))
                pFileMemPos += len(RwV3d)

                # Visibility Distance
                pFileMemPos += len(RwReal)

                if IsInString(cName, m_strSearch.GetBuffer()):
                    AddSearchList(iFieldIdx, "Effect", cName, vPos)
        else:
            pFileMemPos = CNtlWorldFileMemAccessor.Skip_Effects(pFileMemPos)

        # SE
        if m_bSearchSE:
            iNum: "RwInt32" = None
            cName = [None] * 128  # was RwChar[128]
            vPos: "RwV3d" = None

            CopyMemory(iNum, pFileMemPos, len(RwInt32))
            pFileMemPos += len(RwInt32)

            for i in range(0, iNum):
                # Effect. Name
                CopyMemory(cName, pFileMemPos, len(RwChar) * 32)
                pFileMemPos += len(RwChar) * 32

                # Vol, Radius Min, Max
                pFileMemPos += len(RwReal) + len(RwReal) + len(RwReal)

                # Translation
                CopyMemory(vPos, pFileMemPos, len(RwV3d))
                pFileMemPos += len(RwV3d)

                if IsInString(cName, m_strSearch.GetBuffer()):
                    AddSearchList(iFieldIdx, "Sound", cName, vPos)

            # CZ-BGM
            CopyMemory(iNum, pFileMemPos, len(RwInt32))
            pFileMemPos += len(RwInt32)

            for i in range(0, iNum):
                # BGM. Name
                CopyMemory(cName, pFileMemPos, len(RwChar) * 32)
                pFileMemPos += len(RwChar) * 32

                # Vol
                #pFileMemPos += sizeof(RwReal);
                # VRadius
                pFileMemPos += len(RwReal)

                # Translation
                CopyMemory(vPos, pFileMemPos, len(RwV3d))
                pFileMemPos += len(RwV3d)

                if IsInString(cName, m_strSearch.GetBuffer()):
                    AddSearchList(iFieldIdx, "Sound", cName, vPos)
        else:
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

def AddSearchList(self, iFieldIdx, pcType, pcName, pvPos) -> None:
    strData = [None] * ESEARCHLIST_FIELD_NUM  # was CString[ESEARCHLIST_FIELD_NUM]

    strData[ESEARCHLIST_FIELD_INDEX].Format("%d", iFieldIdx)
    strData[ESEARCHLIST_FIELD_TYPE].Format("%s", pcType)
    strData[ESEARCHLIST_FIELD_NAME].Format("%s", pcName)
    strData[ESEARCHLIST_FIELD_POS_X].Format("%.2f", pvPos.x)
    strData[ESEARCHLIST_FIELD_POS_Y].Format("%.2f", pvPos.y)
    strData[ESEARCHLIST_FIELD_POS_Z].Format("%.2f", pvPos.z)

    lvi: "LVITEM" = None
    lvi.mask = LVIF_TEXT
    lvi.iItem = m_listSearch.GetItemCount()
    lvi.iImage = 0
    for i in range(0, ESEARCHLIST_FIELD_NUM):
        lvi.iSubItem = i
        lvi.pszText = (strData[i].GetBuffer())
        if i == ESEARCHLIST_FIELD_INDEX:
            m_listSearch.InsertItem(lvi)
        else:
            m_listSearch.SetItem(lvi)

def IsInString(self, pSrc, pCmp) -> "RwBool":

    strSrc = pSrc
    strCmp = pCmp

    iLenSrc = strSrc.GetLength()
    iLenCmp = strCmp.GetLength()

    # 	if (iLenSrc >= iLenCmp)
    # 	{
    # 		strSrc.MakeUpper();
    # 		strCmp.MakeUpper();
    # 		for (char* pC = strSrc.GetBuffer(); pC <= strSrc.GetBuffer() + iLenSrc - iLenCmp; ++pC)
    # 		{
    # 			if (!strncmp(pC, strCmp.GetBuffer(), iLenCmp))
    # 			{
    # 				return TRUE;
    # 			}
    # 		}
    # 	}

    # 	if (iLenSrc >= iLenCmp)
    # 	{
    # 		strSrc.MakeUpper();
    # 		strCmp.MakeUpper();
    #
    # 		for (int i = 0; i < iLenSrc - iLenCmp; ++i)
    # 		{
    # 			if (strSrc.Mid(i, iLenCmp) == strCmp)
    # 			{
    # 				return TRUE;
    # 			}
    # 		}
    # 	}

    # 	if (iLenSrc >= iLenCmp)
    # 	{
    # 		strSrc.MakeUpper();
    # 		strCmp.MakeUpper();
    #
    # 		RwInt32 iPos = 0;
    # 		do
    # 		{
    # 			iPos = strSrc.Find(strCmp.GetBuffer(), iPos);
    # 			if (strSrc.Mid(iPos, iLenCmp) == strCmp)
    # 			{
    # 				return TRUE;
    # 			}
    # 		} while (iPos != -1 && iPos <= iLenSrc - iLenCmp);
    # 	}


    strSrc.MakeUpper()
    strCmp.MakeUpper()

    iPos = strSrc.Find(strCmp.GetBuffer())
    while iPos != -1 and iPos <= iLenSrc - iLenCmp:
        if strSrc.Mid(iPos, iLenCmp) == strCmp:
            return True
        iPos = strSrc.Find(strCmp.GetBuffer(), iPos)

    return False

def OnSortData(self, _Index) -> "RwBool":
    pLc = GetDlgItem(IDC_SEARCH_LIST)
    totItems = pLc.GetItemCount()

    # Callback Item Setting
    for i in range(0, totItems):
        dw = pLc.GetItemData(i)
        txt = pLc.GetItemText(i, _Index)

        pLc.SetItemData(i, (CSortData(txt, dw)))

    if _Index == 1 or _Index == 2:
        pLc.SortItems(StringCompare, m_AscendingSortFlags[_Index])
    else:
        pLc.SortItems(NumberCompare, m_AscendingSortFlags[_Index])

    for i in range(0, totItems):
        pItem = (pLc.GetItemData(i))
        ASSERT(pItem)

        pLc.SetItemData(i, pItem.m_dw)

        del pItem

    return True

def OnLvnColumnClickList(self, pNMHDR, pResult) -> None:
    pNMLV = LPNMLISTVIEW(pNMHDR)

    if not OnSortData(pNMLV.iSubItem):
        return

    m_AscendingSortFlags[pNMLV.iSubItem] = not m_AscendingSortFlags[pNMLV.iSubItem]

    *pResult = 0

def OnBnClickedCheckObject(self) -> None:
    pass  # TODO(snake): port the rest of this
    #UpdateSearchList();

def OnBnClickedCheckEffect(self) -> None:
    pass  # TODO(snake): port the rest of this
    #UpdateSearchList();

def OnBnClickedCheckSe(self) -> None:
    pass  # TODO(snake): port the rest of this
    #UpdateSearchList();

def OnBnClickedSearchPortal(self) -> None:
    iItem = m_listSearch.GetSelectionMark()

    if iItem != -1:
        vPortal: "RwV3d" = None
        vPortal.x = RwReal(atof(m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_POS_X).GetBuffer()))
        vPortal.y = RwReal(atof(m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_POS_Y).GetBuffer()))
        vPortal.z = RwReal(atof(m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_POS_Z).GetBuffer()))

        GetSceneManager().GetWorld().SetPortalPosition(vPortal)

        # force the camera to be free
        CNtlWeControlUi.GetInstance().SetActiveWeController(dGETAPP().GetNtlGameCamera())
        dGETFRM().m_pCameraPortal.SetCurCamMode(0)

        fSelectError = RwReal(atof(m_strSelectError.GetBuffer()))

        if m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_TYPE) == "Object":
            (AfxGetMainWnd()).OnPaletteOrnament()
            dGETAPP().Update(0.0, 0.0)

            iSectorIdx = dGETMGR().GetSectorIdx(vPortal)
            if iSectorIdx:
                pSector = &dGETMGR().m_pSectors[iSectorIdx]
                for i in range(0, pSector.m_vecNtlPLEntityOrnament.size()):
                    if m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_NAME) == pSector.m_vecNtlPLEntityOrnament[i].GetName():
                        if RwV3dLength(&(vPortal - pSector.m_vecNtlPLEntityOrnament[i].GetPosition())) < fSelectError:
                            dGETHDL().AddSelectedObject(pSector.m_vecNtlPLEntityOrnament[i])

                    # if (m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_NAME) == pSector->m_vecNtlPLEntityOrnament[i]->GetName() &&
                    # static_cast<RwInt32>(vPortal.x) == static_cast<RwInt32>(pSector->m_vecNtlPLEntityOrnament[i]->GetPosition().x) &&
                    # static_cast<RwInt32>(vPortal.y) == static_cast<RwInt32>(pSector->m_vecNtlPLEntityOrnament[i]->GetPosition().y) &&
                    # static_cast<RwInt32>(vPortal.z) == static_cast<RwInt32>(pSector->m_vecNtlPLEntityOrnament[i]->GetPosition().z))
                    # {
                    # dGETHDL()->AddSelectedObject(pSector->m_vecNtlPLEntityOrnament[i]);
                    # break;
                    # }
        elif m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_TYPE) == "Effect":
            (AfxGetMainWnd()).OnPaletteEffect()
            dGETAPP().Update(0.0, 0.0)

            iSectorIdx = dGETMGR().GetSectorIdx(vPortal)
            if iSectorIdx:
                pSector = &dGETMGR().m_pSectors[iSectorIdx]
                for i in range(0, pSector.m_vecNtlPLEntityEffect.size()):
                    if m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_NAME) == pSector.m_vecNtlPLEntityEffect[i].GetName():
                        if RwV3dLength(&(vPortal - pSector.m_vecNtlPLEntityEffect[i].GetPosition())) < fSelectError:
                            dGETHDL().AddSelectedEffect(pSector.m_vecNtlPLEntityEffect[i])

                    # if (m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_NAME) == pSector->m_vecNtlPLEntityEffect[i]->GetName() &&
                    # static_cast<RwInt32>(vPortal.x) == static_cast<RwInt32>(pSector->m_vecNtlPLEntityEffect[i]->GetPosition().x) &&
                    # static_cast<RwInt32>(vPortal.y) == static_cast<RwInt32>(pSector->m_vecNtlPLEntityEffect[i]->GetPosition().y) &&
                    # static_cast<RwInt32>(vPortal.z) == static_cast<RwInt32>(pSector->m_vecNtlPLEntityEffect[i]->GetPosition().z))
                    # {
                    # dGETHDL()->AddSelectedEffect(pSector->m_vecNtlPLEntityEffect[i]);
                    # break;
                    # }
        elif m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_TYPE) == "Sound":
            (AfxGetMainWnd()).OnPaletteSE()
            dGETAPP().Update(0.0, 0.0)

            iSectorIdx = dGETMGR().GetSectorIdx(vPortal)
            if iSectorIdx:
                pSector = &dGETMGR().m_pSectors[iSectorIdx]
                for i in range(0, pSector.m_vecNtlPLEntitySound.size()):
                    if m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_NAME) == pSector.m_vecNtlPLEntitySound[i].GetName():
                        if RwV3dLength(&(vPortal - pSector.m_vecNtlPLEntitySound[i].GetPosition())) < fSelectError:
                            dGETHDL().AddSelectedSE(pSector.m_vecNtlPLEntitySound[i])

                for i in range(0, pSector.m_vecNtlPLEntitySoundBGM.size()):
                    if m_listSearch.GetItemText(iItem, ESEARCHLIST_FIELD_NAME) == pSector.m_vecNtlPLEntitySoundBGM[i].GetName():
                        if RwV3dLength(&(vPortal - pSector.m_vecNtlPLEntitySoundBGM[i].GetPosition())) < fSelectError:
                            dGETHDL().AddSelectedSE(pSector.m_vecNtlPLEntitySoundBGM[i])
def OnLvnItemchangedSearchList(self, pNMHDR, pResult) -> None:
    pNMLV = LPNMLISTVIEW(pNMHDR)

    UpdateData(True)
    m_strListCnt.Format("(%d/%d)", m_listSearch.GetSelectedCount(), m_listSearch.GetItemCount())
    UpdateData(False)

    *pResult = 0

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
