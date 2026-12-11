# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PalettePerformancePVS.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PalettePerformancePVS.cpp` (390 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PalettePerformancePVS.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from PalettePerformancePVS import *  # noqa: F403 (it is fine)
from NtlWorldSectorPVS import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from ProgressWnd import *  # noqa: F403 (it is fine)
from ntlplapi import *  # noqa: F403 (it is fine)
from NtlWeControlUi import *  # noqa: F403 (it is fine)
from PerformanceChecker import *  # noqa: F403 (it is fine)


# CPalettePerformancePVS 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPalettePerformancePVS::IDD, pParent)
        def m_PVSBMPName(null) -> ",":
            pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_PVS_BMP_FILE_NAME, m_PVSBMPName)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedLosFullBuild):
        def ON_BN_CLICKED(arg0, OnBnClickedLosFullDestroy):
            def ON_BN_CLICKED(arg0, OnBnClickedLoadPvsBmp):
                def ON_BN_CLICKED(arg0, OnBnClickedReport):
                    def END_MESSAGE_MAP():


                        # CPalettePerformancePVS 메시지 처리기입니다.

                        def OnInitDialog(self) -> "BOOL":
                            CDialog.OnInitDialog()

                            return True  # return TRUE unless you set the focus to a control
                            # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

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

def InitializeWorldData(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnBnClickedLosFullBuild(self) -> None:
    pFMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()

    if .AfxMessageBox("Are you sure?", MB_YESNO) == IDYES:
        # 		std::vector<RwReal> vecHegiht;
        # 		vecHegiht.push_back(10.0f + 20.0f + 100.0f);
        # 		vecHegiht.push_back(10.0f + 20.0f + 60.0f);
        # 		vecHegiht.push_back(10.0f + 20.0f + 30.0f);
        # 		vecHegiht.push_back(10.0f + 20.0f);
        # 		vecHegiht.push_back(10.0f);
        #
        # 		for (int iLayer = 0; iLayer < (int)vecHegiht.size(); ++iLayer)
        if True:  # scoped block (python does not have those, so here is an if)
            pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()
            pFields = CNtlWorldField(pFieldMgr.GetFields())
            Counter = 0
            CProgressWnd WndProgress(AfxGetMainWnd(), "PVS Building.")
            Text = [None] * 40  # was RwChar[40]
            vecPVSAreaSectorCnt: "vector<RwInt32>" = None
            TotPVSAreaCnt: "RwInt32" = None

            # get the total number & sectors
            if not CNtlWorldSectorPVS.GetPVSAreaSectorArray(vecPVSAreaSectorCnt):
                DBO_TRACE(False, "CPalettePerformancePVS::OnBnClickedLosFullBuild, get data faield.")
                return

            TotPVSAreaCnt = RwInt32(vecPVSAreaSectorCnt.size())

            # looping for building
            Counter = TotPVSAreaCnt
            WndProgress.GoModal()
            WndProgress.SetRange(0, Counter)

            TempPos: "RwV3d" = None
            FieldSectorCnt = 0

            Performace: "CPerformanceChecker" = None
            for i in range(0, TotPVSAreaCnt):
                # progress
                .sprintf_s(Text, 40, "%d's sector is now calculating...", vecPVSAreaSectorCnt[i])
                WndProgress.SetText(Text)
                WndProgress.StepIt()
                WndProgress.PeekAndPump()

                if not (FieldSectorCnt % 4):
                    # move the area for a bit more fast loading
                    CNtlMath.MathRwV3dAssign(TempPos, pFieldMgr.m_pSectors[vecPVSAreaSectorCnt[i]].DatumPoint.x, pFieldMgr.m_pSectors[vecPVSAreaSectorCnt[i]].DatumPoint.y, pFieldMgr.m_pSectors[vecPVSAreaSectorCnt[i]].DatumPoint.z)
                    pFieldMgr.SetAnotherField(True)
                    ((AfxGetApp())).m_NtlWEApplication.GetNtlPLWorldEntity().SetPortalPosition(TempPos)
                    CNtlWeControlUi.GetInstance().Update()
                    ((AfxGetApp())).m_NtlWEApplication.OnIdle()

                # calculate PVS
                Performace.Run()
                pFieldMgr.m_pSectors[vecPVSAreaSectorCnt[i]].CreateSectorPVS(vecPVSAreaSectorCnt[i]/*, vecHegiht.at(iLayer)*/)
                Performace.Stop()
                Performace.Print("Sector PVS Test")

                FieldSectorCnt += 1

            vecPVSAreaSectorCnt.clear()

            # refresh PVS at current position; could work for the next frame
            pFieldMgr.RefreshPVS()

            WndProgress.SetText("recreating PVS file...")

            _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)

            pFile = None

            #char acFilename[256];
            #sprintf_s(acFilename, 256, "-------.%d", (RwInt32)vecHegiht.at(iLayer));
            #fopen_s(&pFile, acFilename, "wb");

            fopen_s(pFile, "-------", "wb")
            DBO_ASSERT(pFile, "file open failed. (" << "-------" << ")")

            PVSFlag: "BYTE" = None
            for i in range(0, dGET_WORLD_PARAM().WorldSectorNum * dGET_WORLD_PARAM().WorldSectorNum):
                PVSFlag = pFieldMgr.m_pSectors[i].m_pNtlWorldSectorPVS.GetEnable()
                fwrite(PVSFlag, len(BYTE), 1, pFile)

                if PVSFlag:
                    pTmp = pFieldMgr.m_pSectors[i].m_pNtlWorldSectorPVS.GetVisibilityNeighbor()
                    fwrite(pTmp, (len(BYTE) * dPVS_TOT_CELL_CNT * dPVS_LAYER_CNT), 1, pFile)

            fclose(pFile)

            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

            WndProgress.SetText("Done.")
            Sleep(1000)

def OnBnClickedLosFullDestroy(self) -> None:
    pFMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()

    if .AfxMessageBox("Are you sure?", MB_YESNO) == IDYES:
        pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()
        pFields = CNtlWorldField(pFieldMgr.GetFields())
        Counter = 0
        CProgressWnd WndProgress(AfxGetMainWnd(), "PVS Building.")
        Text = [None] * 40  # was RwChar[40]
        vecPVSAreaSectorCnt: "vector<RwInt32>" = None
        TotPVSAreaCnt: "RwInt32" = None

        # get the total number & sectors
        if not CNtlWorldSectorPVS.GetPVSAreaSectorArray(vecPVSAreaSectorCnt):
            DBO_TRACE(False, "CPalettePerformancePVS::OnBnClickedLosFullDestroy, get data faield.")
            return

        TotPVSAreaCnt = RwInt32(vecPVSAreaSectorCnt.size())

        # looping for destroying
        Counter = TotPVSAreaCnt
        WndProgress.GoModal()
        WndProgress.SetRange(0, Counter)

        FieldSectorCnt = 0

        for i in range(0, TotPVSAreaCnt):
            # progress
            .sprintf_s(Text, 40, "%d's sector is now destroying...", vecPVSAreaSectorCnt[i])
            WndProgress.SetText(Text)
            WndProgress.StepIt()
            WndProgress.PeekAndPump()

            # destroy PVS
            pFieldMgr.m_pSectors[vecPVSAreaSectorCnt[i]].DestroySectorPVS(vecPVSAreaSectorCnt[i])

            FieldSectorCnt += 1

        vecPVSAreaSectorCnt.clear()

        # refresh PVS at current position; could work for the next frame
        pFieldMgr.RefreshPVS()

        WndProgress.SetText("recreating PVS file...")

        _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)

        pFile = None
        fopen_s(pFile, "-------", "wb")

        DBO_ASSERT(pFile, "file open failed. (" << "-------" << ")")

        PVSFlag: "BYTE" = None
        for i in range(0, dGET_WORLD_PARAM().WorldSectorNum * dGET_WORLD_PARAM().WorldSectorNum):
            PVSFlag = pFieldMgr.m_pSectors[i].m_pNtlWorldSectorPVS.GetEnable()
            fwrite(PVSFlag, len(BYTE), 1, pFile)

            if PVSFlag:
                pTmp = pFieldMgr.m_pSectors[i].m_pNtlWorldSectorPVS.GetVisibilityNeighbor()
                fwrite(pTmp, (len(BYTE) * dPVS_TOT_CELL_CNT * dPVS_LAYER_CNT), 1, pFile)

        fclose(pFile)

        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

        WndProgress.SetText("Done.")
        Sleep(1000)

def OnBnClickedLoadPvsBmp(self) -> None:
    Floating = False

    if Floating:
        return

    Floating = True

    dirBackup = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, dirBackup)

    CFileDialog FileDlg(True, "register PVS BMP layer", "*.bmp", OFN_HIDEREADONLY, "PVS Layer File (*.bmp)|*.bmp||")

    FileDlg.m_ofn.lpstrInitialDir = "tool\\saber\\texture\\PVS"

    if FileDlg.DoModal() == IDCANCEL:
        Floating = False
        return

    .SetCurrentDirectory(dirBackup)

    RwImageSetPath("tool/SABER/Texture/PVS/")
    pImg = RwImageRead(FileDlg.GetFileName().GetBuffer(0))
    if not pImg or pImg.width != dGET_WORLD_PARAM().WorldFieldNum:
        Output = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
        sprintf(Output, "the filter is only used for %d fields world", pImg.width)
        AfxMessageBox(Output)
        RwImageDestroy(pImg)
        Floating = False
        return

    # set filter
    CNtlWorldSectorPVS.SetPVSAreaFilter(pImg)

    m_PVSBMPName = FileDlg.GetFileName().GetBuffer(0)
    UpdateData(False)

    Floating = False

def OnBnClickedReport(self) -> None:
    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
    ._chdir("Tool")
    ._chdir("Saber")
    ._chdir("Report")
    ._chdir("PVS")

    pImage = RwImageCreate(dGET_WORLD_PARAM().WorldFieldNum, dGET_WORLD_PARAM().WorldFieldNum, 32)
    if not pImage:
        DBO_TRACE(False, "CPalettePerformancePVS::OnBnClickedReport, image create failed.")
        return

    pFile = None
    if fopen_s(pFile, "PVS.rep", "wt"):
        DBO_TRACE(False, "file open failed. (" << "PVS.rep" << ")")
        return

    RwImageAllocatePixels(pImage)

    pFMgr = dGETMGR()
    pFields = CNtlWorldField(pFMgr.GetFields())
    pBits = RwImageGetPixels(pImage)
    pDest: "DWORD" = None
    CurFieldIdx: "RwInt32" = None
    FieldDatumMidPos: "RwV3d" = None
    FieldPVSEnable: "RwBool" = None
    CurSectorIdx: "RwInt32" = None

    for i in range(0, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum):
        CurFieldIdx = dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum - 1 - i
        FieldDatumMidPos.x = pFields[CurFieldIdx].GetSPos().x + dGET_WORLD_PARAM().WorldSectorSize
        FieldDatumMidPos.z = pFields[CurFieldIdx].GetSPos().z + dGET_WORLD_PARAM().WorldSectorSize

        CurSectorIdx = pFMgr.GetSectorIdx(FieldDatumMidPos)
        FieldPVSEnable = pFMgr.m_pSectors[CurSectorIdx].m_pNtlWorldSectorPVS.GetEnable()
        pDest = pBits + i

        if FieldPVSEnable:
            (*pDest) = (255 << 24) | (0 << 16) | (0 << 8) | (0 << 0)
        else:
            (*pDest) = (255 << 24) | (255 << 16) | (255 << 8) | (255 << 0)

        if FieldPVSEnable:
            fprintf(pFile, "===> [ %d ] field has PVS data.\n", CurFieldIdx)
        else:
            fprintf(pFile, "===> [ %d ] field has no PVS data.\n", CurFieldIdx)

    RwImageWrite(pImage, "PVS.bmp")
    RwImageDestroy(pImage)
    fclose(pFile)

    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
