# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PathEngineExportDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PathEngineExportDlg.cpp` (220 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)

from NtlWE import *  # noqa: F403 (it is fine)

from NtlWorldPlugin import *  # noqa: F403 (it is fine)
from NtlWorldCommon import *  # noqa: F403 (it is fine)
from NtlWorldInterface import *  # noqa: F403 (it is fine)
from NtlWorldMaterialPlugin import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)

from NtlPLRenderState import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLHeatHaze import *  # noqa: F403 (it is fine)

from NtlPostEffectCamera import *  # noqa: F403 (it is fine)

from NtlWeControlUi import *  # noqa: F403 (it is fine)

from ProgressWnd import *  # noqa: F403 (it is fine)

from NtlWorldMergeManager import *  # noqa: F403 (it is fine)

from PathEngineExportDlg import *  # noqa: F403 (it is fine)

def OpenFolderBrowser(pcWindowTitle, pSelectFolder) -> "BOOL":
    pidlBrowse: "ITEMIDLIST" = None

    # set dir. info
    BrInfo: "BROWSEINFO" = None
    memset(BrInfo, 0, len(BrInfo))

    BrInfo.hwndOwner = None
    BrInfo.pidlRoot = None
    BrInfo.pszDisplayName = pSelectFolder
    BrInfo.lpszTitle = pcWindowTitle
    BrInfo.ulFlags = BIF_NEWDIALOGSTYLE
    pidlBrowse = .SHBrowseForFolder(BrInfo)

    if pidlBrowse:
        SHGetPathFromIDList(pidlBrowse, pSelectFolder)

        return True
    return False


def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPathEngineExportDlg::IDD, pParent)
        def m_strWorldPath(_T) -> ",":
            def m_strExportPath(_T) -> ",":
                def m_strWorldName(_T) -> ",":
                    def m_strCrossFieldCntOfGroup(_T) -> ",":
                        def m_strOverlapSize(_T) -> ",":
                            def m_strWorldID(_T) -> ",":
                                pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def InitializeWorldData(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_EDIT_WORLD_PATH, m_strWorldPath)
    DDX_Text(pDX, IDC_EDIT_EXPORT_PATH, m_strExportPath)
    DDX_Text(pDX, IDC_EDIT_WORLD_NAME, m_strWorldName)
    DDX_Text(pDX, IDC_EDIT_FIELD_CNT, m_strCrossFieldCntOfGroup)
    DDX_Text(pDX, IDC_EDIT_OVERLAP_SIZE, m_strOverlapSize)
    DDX_Text(pDX, IDC_EDIT_AGENCY, m_strAgency)
    DDX_Text(pDX, IDC_EDIT_WORLD_ID, m_strWorldID)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    # prevent keys; escape, return
    if pMsg.message == WM_KEYDOWN:
        match pMsg.wParam:
            case VK_ESCAPE:
                return True
            case VK_RETURN:
                return True
    return CDialog.PreTranslateMessage(pMsg)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedBtnWorldPath):
        def ON_BN_CLICKED(arg0, OnBnClickedBtnExportPath):
            def ON_BN_CLICKED(arg0, OnBnClickedBtnPathEngineDataExport):
                def END_MESSAGE_MAP():


                    # CSaberTestDlg 메시지 처리기입니다.

                    def OnBnClickedBtnWorldPath(self) -> None:
                        UpdateData(True)

                        acTemp = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
                        if OpenFolderBrowser("Select World Project Folder", acTemp):
                            acOldPath = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
                            pFile: "FILE" = None

                            .GetCurrentDirectory(NTL_MAX_DIR_PATH, acOldPath)
                            .SetCurrentDirectory(acTemp)

                            m_strWorldPath = ""
                            if fopen_s(pFile, "#######.gwp", "rb"):
                                .SetCurrentDirectory(acOldPath)
                                AfxMessageBox("wroong worldpath!")
                            else:
                                LoadFileWorldState(m_NtlWorldParam, pFile)
                                fclose(pFile)
                                .SetCurrentDirectory(acOldPath)

                                m_strWorldPath = acTemp

                                GetDlgItem(IDC_EDIT_FIELD_CNT).EnableWindow(m_NtlWorldParam.WorldType == 0)
                                GetDlgItem(IDC_EDIT_OVERLAP_SIZE).EnableWindow(m_NtlWorldParam.WorldType == 0)
                        UpdateData(False)

def OnBnClickedBtnExportPath(self) -> None:
    UpdateData(True)

    acTemp = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    if OpenFolderBrowser("Select Export Folder", acTemp):
        m_strExportPath = acTemp
    else:
        m_strExportPath = ""

    UpdateData(False)

def OnBnClickedBtnPathEngineDataExport(self) -> None:
    UpdateData(True)

    acOldPath = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    pFile: "FILE" = None

    .GetCurrentDirectory(NTL_MAX_DIR_PATH, acOldPath)
    .SetCurrentDirectory(m_strWorldPath.GetBuffer())

    sWorldParam: "sNtlWorldParam" = None
    if fopen_s(pFile, "#######.gwp", "rb"):
        .SetCurrentDirectory(acOldPath)
        AfxMessageBox("wroong worldpath!")
    else:
        LoadFileWorldState(sWorldParam, pFile)
        fclose(pFile)
        .SetCurrentDirectory(acOldPath)

    if sWorldParam.WorldType == 0:
        CNtlWorldMergeManager.GetInstance().OnExportPathEngineOutDoor( m_strWorldPath.GetBuffer(), .atoi(m_strWorldID.GetBuffer()), (m_strExportPath + CString("\\") + m_strWorldID).GetBuffer(), m_strWorldName.GetBuffer(), m_strAgency.GetBuffer(), .atoi(m_strCrossFieldCntOfGroup.GetBuffer()), .atoi(m_strOverlapSize.GetBuffer()) )
    else:
        CNtlWorldMergeManager.GetInstance().OnExportPathEngineInDoor( m_strWorldPath.GetBuffer(), .atoi(m_strWorldID.GetBuffer()), (m_strExportPath + CString("\\") + m_strWorldID).GetBuffer(), m_strWorldName.GetBuffer(), m_strAgency.GetBuffer() )
