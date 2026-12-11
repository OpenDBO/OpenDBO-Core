# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/FileNewDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/FileNewDlg.cpp` (505 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# FileNewDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from NtlWEDoc import *  # noqa: F403 (it is fine)
from FileNewDlg import *  # noqa: F403 (it is fine)
import ntlworldcommon  # surely this is on PyPI
from NtlPLSky import *  # noqa: F403 (it is fine)


# CFileNewDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CFileNewDlg::IDD, pParent)
        def m_RAWFileName(_T) -> ",":
            pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_WorldHeightFieldNum, m_WorldHeightfieldNum)
    DDX_Control(pDX, IDC_WorldSectorTileSize, m_WorldSectorTileSize)
    DDX_Control(pDX, IDC_WorldSectorTileNum, m_WorldSectorTileNum)
    DDX_Control(pDX, IDC_WorldFieldSectorNum, m_WorldFieldSectorNum)
    DDX_Control(pDX, IDC_WorldTexAddr, m_WorldTexAddr)
    DDX_Text(pDX, IDC_RAW_FILE_NAME, m_RAWFileName)
    DDX_Control(pDX, IDC_SKY_TYPE, m_SkyTypeIdxCombo)
    DDX_Control(pDX, IDC_WORLD_TYPE, m_WorldTypeCombo)
    DDX_Control(pDX, IDC_WorldBlockSize, m_WorldBlockSize)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_EN_CHANGE(arg0, OnEnChangeWorldHeightFieldNum):
        def ON_EN_CHANGE(arg0, OnEnChangeWorldSectorTileSize):
            def ON_EN_CHANGE(arg0, OnEnChangeWorldSectorTileNum):
                def ON_EN_CHANGE(arg0, OnEnChangeWorldFieldSectorNum):
                    def ON_EN_CHANGE(arg0, OnEnChangeWorldTexAddr):
                        def ON_EN_CHANGE(arg0, OnEnChangeWorldBlockSize):
                            def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeWorldType):
                                def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeSkyType):
                                    def ON_BN_CLICKED(arg0, OnBnClickedLoadRaw):
                                        def ON_BN_CLICKED(arg0, OnBnClickedOk):


                                            def END_MESSAGE_MAP():


                                                # CFileNewDlg 메시지 처리기입니다.

                                                def OnInitDialog(self) -> "BOOL":
                                                    m_IsDialogInitialize = False

                                                    CDialog.OnInitDialog()

                                                    dGETDOC().m_NtlWorldParam = *dGET_WORLD_PARAM()

                                                    ResultString: "CString" = None
                                                    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldHeightfieldNum)
                                                    m_WorldHeightfieldNum.SetWindowText(ResultString)
                                                    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldSectorTileSize)
                                                    m_WorldSectorTileSize.SetWindowText(ResultString)
                                                    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldSectorTileNum)
                                                    m_WorldSectorTileNum.SetWindowText(ResultString)
                                                    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldFieldSectorNum)
                                                    m_WorldFieldSectorNum.SetWindowText(ResultString)
                                                    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldTexAddr)
                                                    m_WorldTexAddr.SetWindowText(ResultString)

                                                    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldSectorVertNum)
                                                    ((GetDlgItem(IDC_WorldSectorVertNum))).SetWindowText(ResultString)
                                                    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldSectorNum)
                                                    ((GetDlgItem(IDC_WorldSectorNum))).SetWindowText(ResultString)
                                                    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldSectorSize)
                                                    ((GetDlgItem(IDC_WorldSectorSize))).SetWindowText(ResultString)
                                                    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldSectorHalfNum)
                                                    ((GetDlgItem(IDC_WorldSectorHalfNum))).SetWindowText(ResultString)
                                                    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldSectorPolyNum)
                                                    ((GetDlgItem(IDC_WorldSectorPolyNum))).SetWindowText(ResultString)
                                                    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldSize)
                                                    ((GetDlgItem(IDC_WorldSize))).SetWindowText(ResultString)
                                                    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldSizeHalf)
                                                    ((GetDlgItem(IDC_WorldSizeHalf))).SetWindowText(ResultString)
                                                    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldValueMax)
                                                    ((GetDlgItem(IDC_WorldValueMax))).SetWindowText(ResultString)
                                                    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldValueMin)
                                                    ((GetDlgItem(IDC_WorldValueMin))).SetWindowText(ResultString)
                                                    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldFieldSize)
                                                    ((GetDlgItem(IDC_WorldFieldSize))).SetWindowText(ResultString)
                                                    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldFieldNum)
                                                    ((GetDlgItem(IDC_WorldFieldNum))).SetWindowText(ResultString)
                                                    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldFieldHalfNum)
                                                    ((GetDlgItem(IDC_WorldFieldHalfNum))).SetWindowText(ResultString)

                                                    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldBlockSize)
                                                    ((GetDlgItem(IDC_WorldBlockSize))).SetWindowText(ResultString)
                                                    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldBlockNum)
                                                    ((GetDlgItem(IDC_WorldBlockNum))).SetWindowText(ResultString)

                                                    m_IsDialogInitialize = True

                                                    m_WorldTypeCombo.SetCurSel(0)
                                                    m_SkyTypeIdxCombo.SetCurSel(0)

                                                    UpdateData(False)

                                                    return True  # return TRUE unless you set the focus to a control
                                                    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def Update(self) -> None:
    ResultString: "CString" = None

    m_WorldHeightfieldNum.GetWindowText(ResultString)
    dGETDOC().m_NtlWorldParam.WorldHeightfieldNum = RwInt32(atoi(ResultString))
    m_WorldSectorTileSize.GetWindowText(ResultString)
    dGETDOC().m_NtlWorldParam.WorldSectorTileSize = RwInt32(atoi(ResultString))
    m_WorldSectorTileNum.GetWindowText(ResultString)
    dGETDOC().m_NtlWorldParam.WorldSectorTileNum = RwInt32(atoi(ResultString))
    m_WorldFieldSectorNum.GetWindowText(ResultString)
    dGETDOC().m_NtlWorldParam.WorldFieldSectorNum = RwInt32(atoi(ResultString))
    m_WorldTexAddr.GetWindowText(ResultString)
    dGETDOC().m_NtlWorldParam.WorldTexAddr = RwInt32(atoi(ResultString))
    m_WorldBlockSize.GetWindowText(ResultString)
    dGETDOC().m_NtlWorldParam.WorldBlockSize = RwInt32(atoi(ResultString))

    if dGETDOC().m_NtlWorldParam.WorldHeightfieldNum <= 0 or dGETDOC().m_NtlWorldParam.WorldSectorTileSize <= 0 or dGETDOC().m_NtlWorldParam.WorldSectorTileNum <= 0 or dGETDOC().m_NtlWorldParam.WorldFieldSectorNum <= 0 or dGETDOC().m_NtlWorldParam.WorldBlockSize <= 0:
        AfxMessageBox("wrong input param.")
        return

    dGETDOC().m_NtlWorldParam.WorldSectorVertNum = dGETDOC().m_NtlWorldParam.WorldSectorTileNum + 1
    dGETDOC().m_NtlWorldParam.WorldSectorNum = dGETDOC().m_NtlWorldParam.WorldHeightfieldNum / dGETDOC().m_NtlWorldParam.WorldSectorTileNum
    dGETDOC().m_NtlWorldParam.WorldSectorSize = dGETDOC().m_NtlWorldParam.WorldSectorTileNum * dGETDOC().m_NtlWorldParam.WorldSectorTileSize
    dGETDOC().m_NtlWorldParam.WorldSectorHalfNum = dGETDOC().m_NtlWorldParam.WorldSectorNum / 2
    dGETDOC().m_NtlWorldParam.WorldSectorPolyNum = dGETDOC().m_NtlWorldParam.WorldSectorTileNum * dGETDOC().m_NtlWorldParam.WorldSectorTileNum * 2
    dGETDOC().m_NtlWorldParam.WorldSize = dGETDOC().m_NtlWorldParam.WorldSectorNum * dGETDOC().m_NtlWorldParam.WorldSectorSize
    dGETDOC().m_NtlWorldParam.WorldSizeHalf = dGETDOC().m_NtlWorldParam.WorldSize / 2
    dGETDOC().m_NtlWorldParam.WorldValueMax = +(dGETDOC().m_NtlWorldParam.WorldSizeHalf)
    dGETDOC().m_NtlWorldParam.WorldValueMin = -(dGETDOC().m_NtlWorldParam.WorldSizeHalf)
    dGETDOC().m_NtlWorldParam.WorldFieldSize = dGETDOC().m_NtlWorldParam.WorldSectorSize * dGETDOC().m_NtlWorldParam.WorldFieldSectorNum
    dGETDOC().m_NtlWorldParam.WorldFieldNum = dGETDOC().m_NtlWorldParam.WorldSize / dGETDOC().m_NtlWorldParam.WorldFieldSize
    dGETDOC().m_NtlWorldParam.WorldFieldHalfNum = dGETDOC().m_NtlWorldParam.WorldFieldNum / 2
    dGETDOC().m_NtlWorldParam.WorldBlockNum = dGETDOC().m_NtlWorldParam.WorldSize / dGETDOC().m_NtlWorldParam.WorldBlockSize
    dGETDOC().m_NtlWorldParam.IdxSkyType = dGETDOC().m_NtlWorldParam.IdxSkyType

    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldSectorVertNum)
    ((GetDlgItem(IDC_WorldSectorVertNum))).SetWindowText(ResultString)
    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldSectorNum)
    ((GetDlgItem(IDC_WorldSectorNum))).SetWindowText(ResultString)
    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldSectorSize)
    ((GetDlgItem(IDC_WorldSectorSize))).SetWindowText(ResultString)
    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldSectorHalfNum)
    ((GetDlgItem(IDC_WorldSectorHalfNum))).SetWindowText(ResultString)
    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldSectorPolyNum)
    ((GetDlgItem(IDC_WorldSectorPolyNum))).SetWindowText(ResultString)
    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldSize)
    ((GetDlgItem(IDC_WorldSize))).SetWindowText(ResultString)
    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldSizeHalf)
    ((GetDlgItem(IDC_WorldSizeHalf))).SetWindowText(ResultString)
    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldValueMax)
    ((GetDlgItem(IDC_WorldValueMax))).SetWindowText(ResultString)
    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldValueMin)
    ((GetDlgItem(IDC_WorldValueMin))).SetWindowText(ResultString)
    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldFieldSize)
    ((GetDlgItem(IDC_WorldFieldSize))).SetWindowText(ResultString)
    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldFieldNum)
    ((GetDlgItem(IDC_WorldFieldNum))).SetWindowText(ResultString)
    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldFieldHalfNum)
    ((GetDlgItem(IDC_WorldFieldHalfNum))).SetWindowText(ResultString)
    ResultString.Format("%d", dGETDOC().m_NtlWorldParam.WorldBlockNum)
    ((GetDlgItem(IDC_WorldBlockNum))).SetWindowText(ResultString)

    UpdateData(False)
def OnEnChangeWorldHeightFieldNum(self) -> None:
    # TODO:  RICHEDIT 컨트롤인 경우 이 컨트롤은
    # CDialog::마스크에 OR 연산하여 설정된 ENM_CHANGE 플래그를 지정하여
    # CRichEditCtrl().SetEventMask()를 호출하도록 OnInitDialog() 함수를 재지정하지 않으면
    # 이 알림을 보내지 않습니다.

    # TODO:  여기에 컨트롤 알림 처리기 코드를 추가합니다.
    if not m_IsDialogInitialize:
        return

    UpdateData()

    Update()

def OnEnChangeWorldSectorTileSize(self) -> None:
    # TODO:  RICHEDIT 컨트롤인 경우 이 컨트롤은
    # CDialog::마스크에 OR 연산하여 설정된 ENM_CHANGE 플래그를 지정하여
    # CRichEditCtrl().SetEventMask()를 호출하도록 OnInitDialog() 함수를 재지정하지 않으면
    # 이 알림을 보내지 않습니다.

    # TODO:  여기에 컨트롤 알림 처리기 코드를 추가합니다.
    if not m_IsDialogInitialize:
        return

    UpdateData()

    Update()

def OnEnChangeWorldSectorTileNum(self) -> None:
    # TODO:  RICHEDIT 컨트롤인 경우 이 컨트롤은
    # CDialog::마스크에 OR 연산하여 설정된 ENM_CHANGE 플래그를 지정하여
    # CRichEditCtrl().SetEventMask()를 호출하도록 OnInitDialog() 함수를 재지정하지 않으면
    # 이 알림을 보내지 않습니다.

    # TODO:  여기에 컨트롤 알림 처리기 코드를 추가합니다.
    if not m_IsDialogInitialize:
        return

    UpdateData()

    Update()

def OnEnChangeWorldFieldSectorNum(self) -> None:
    # TODO:  RICHEDIT 컨트롤인 경우 이 컨트롤은
    # CDialog::마스크에 OR 연산하여 설정된 ENM_CHANGE 플래그를 지정하여
    # CRichEditCtrl().SetEventMask()를 호출하도록 OnInitDialog() 함수를 재지정하지 않으면
    # 이 알림을 보내지 않습니다.

    # TODO:  여기에 컨트롤 알림 처리기 코드를 추가합니다.
    if not m_IsDialogInitialize:
        return

    UpdateData()

    Update()

def OnEnChangeWorldTexAddr(self) -> None:
    # TODO:  RICHEDIT 컨트롤인 경우 이 컨트롤은
    # CDialog::마스크에 OR 연산하여 설정된 ENM_CHANGE 플래그를 지정하여
    # CRichEditCtrl().SetEventMask()를 호출하도록 OnInitDialog() 함수를 재지정하지 않으면
    # 이 알림을 보내지 않습니다.

    # TODO:  여기에 컨트롤 알림 처리기 코드를 추가합니다.
    # TODO:  여기에 컨트롤 알림 처리기 코드를 추가합니다.
    if not m_IsDialogInitialize:
        return

    UpdateData()

    Update()

def OnEnChangeWorldBlockSize(self) -> None:
    # TODO:  RICHEDIT 컨트롤인 경우, 이 컨트롤은
    # CDialog::OnInitDialog() 함수를 재지정하고  마스크에 OR 연산하여 설정된
    # ENM_CHANGE 플래그를 지정하여 CRichEditCtrl().SetEventMask()를 호출해야만
    # 해당 알림 메시지를 보냅니다.

    # TODO:  여기에 컨트롤 알림 처리기 코드를 추가합니다.
    if not m_IsDialogInitialize:
        return

    UpdateData()

    Update()


def OnBnClickedLoadRaw(self) -> None:
    if m_WorldTypeCombo.GetCurSel() == 0:  # OutDoor
        dirBackup = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
        .GetCurrentDirectory(NTL_MAX_DIR_PATH, dirBackup)

        Floating = False

        if Floating:
            .SetCurrentDirectory(dirBackup)
            return

        Floating = True


        CFileDialog FileDlg(True, "Load *.raw files", "*.raw", OFN_HIDEREADONLY, "Data Files (*.raw)|*.raw||")

        FileDlg.m_ofn.lpstrInitialDir = "Tool\\SABER\\Texture\\Heightfield"

        if FileDlg.DoModal() == IDCANCEL:
            Floating = False
            .SetCurrentDirectory(dirBackup)
            return

        Floating = False

        .SetCurrentDirectory(dirBackup)

        # verify
        IsProperFormat = False
        RawSize = 0

        # set proper options properly
        hFile = .CreateFile(FileDlg.GetPathName().GetBuffer(0), GENERIC_READ, FILE_SHARE_READ, None, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, None)

        if hFile != INVALID_HANDLE_VALUE:
            dwFileSize = .GetFileSize(hFile, None)

            match dwFileSize:
                case (513 * 513 * 3):
                    IsProperFormat = True
                    RawSize = 512
                break

                case (1025 * 1025 * 3):
                    IsProperFormat = True
                    RawSize = 1024
                break

                case (2049 * 2049 * 3):
                    IsProperFormat = True
                    RawSize = 2048
                break

                case (4097 * 4097 * 3):
                    IsProperFormat = True
                    RawSize = 4096
                break

                case (8193 * 8193 * 3):
                    IsProperFormat = True
                    RawSize = 8192
                break

                case (16385 * 16385 * 3):
                    IsProperFormat = True
                    RawSize = 16384
                break
        else:
            .AfxMessageBox("This raw file is something wrong.", MB_OK)

        .CloseHandle(hFile)

        if IsProperFormat:
            Size: "CString" = None
            Size.Format("%d", RawSize)
            m_WorldHeightfieldNum.SetWindowText(Size)

            .strcpy_s(dGETDOC().m_NtlWorldParam.WorldRAW, 64, FileDlg.GetFileTitle().GetBuffer(0))
            m_RAWFileName.Format("%s", dGETDOC().m_NtlWorldParam.WorldRAW)
            UpdateData(False)

            Update()
        else:
            .strcpy_s(dGETDOC().m_NtlWorldParam.WorldRAW, 64, "Error")
            m_RAWFileName.Format("%s", dGETDOC().m_NtlWorldParam.WorldRAW)
            UpdateData(False)
    elif m_WorldTypeCombo.GetCurSel() == 1:  # InDoor
        dirBackup = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
        .GetCurrentDirectory(NTL_MAX_DIR_PATH, dirBackup)

        Floating = False

        if Floating:
            .SetCurrentDirectory(dirBackup)
            return

        Floating = True

        CFileDialog FileDlg(True, "Load *.bsp files", "*.bsp", OFN_HIDEREADONLY, "Data Files (*.bsp)|*.bsp||")

        FileDlg.m_ofn.lpstrInitialDir = "Tool\\SABER\\Texture\\Heightfield"

        if FileDlg.DoModal() == IDCANCEL:
            Floating = False
            .SetCurrentDirectory(dirBackup)
            return

        Floating = False

        .SetCurrentDirectory(dirBackup)

        .strcpy_s(dGETDOC().m_NtlWorldParam.WorldBSP, 64, FileDlg.GetFileTitle().GetBuffer(0))
        m_RAWFileName.Format("%s", dGETDOC().m_NtlWorldParam.WorldBSP)
        UpdateData(False)

        Update()
def OnCbnSelchangeSkyType(self) -> None:
    dGETDOC().m_NtlWorldParam.IdxSkyType = RwInt32(m_SkyTypeIdxCombo.GetCurSel())

def OnBnClickedOk(self) -> None:
    if m_WorldTypeCombo.GetCurSel() == 0 and not m_RAWFileName.GetLength():
        .AfxMessageBox("You did't select RAW file.", MB_OK)
        return
    if m_WorldTypeCombo.GetCurSel() == 1 and not m_RAWFileName.GetLength():
        .AfxMessageBox("You did't select BSP file.", MB_OK)
        return
    OnOK()

def OnCbnSelchangeWorldType(self) -> None:
    match m_WorldTypeCombo.GetCurSel():
        case 0:
            GetDlgItem(IDC_WorldFieldSectorNum).EnableWindow(False)
        GetDlgItem(IDC_WorldSectorTileNum).EnableWindow(False)
        GetDlgItem(IDC_WorldSectorTileSize).EnableWindow(False)
        GetDlgItem(IDC_WorldHeightFieldNum).EnableWindow(False)
        GetDlgItem(IDC_WorldBlockSize).EnableWindow(False)

        m_RAWFileName = ""

        dGETDOC().m_NtlWorldParam.WorldType = 0
        break
        case 1:
            GetDlgItem(IDC_WorldFieldSectorNum).EnableWindow(True)
        GetDlgItem(IDC_WorldSectorTileNum).EnableWindow(True)
        GetDlgItem(IDC_WorldSectorTileSize).EnableWindow(True)
        GetDlgItem(IDC_WorldHeightFieldNum).EnableWindow(True)
        GetDlgItem(IDC_WorldBlockSize).EnableWindow(True)

        m_RAWFileName = ""

        dGETDOC().m_NtlWorldParam.WorldType = 1
        break

    UpdateData(False)
    Update()
