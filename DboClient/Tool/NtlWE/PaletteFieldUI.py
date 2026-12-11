# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteFieldUI.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteFieldUI.cpp` (555 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PaletteFieldUI.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from PaletteFieldUI import *  # noqa: F403 (it is fine)
from FieldUIManager import *  # noqa: F403 (it is fine)
from MergeUIManager import *  # noqa: F403 (it is fine)
from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)
from NtlWorldMergeManager import *  # noqa: F403 (it is fine)
from PaletteSkyFloatingEntitydlg import *  # noqa: F403 (it is fine)
from NtlWEUtil import *  # noqa: F403 (it is fine)

from NtlWEDoc import *  # noqa: F403 (it is fine)


# CPaletteFieldUI dialog

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPaletteFieldUI::IDD, pParent)
        def m_MergeWorldPathName(_T) -> ",":
            def m_MergeSpawnDstName(_T) -> ",":
                def m_MergeSpawnSrcName(_T) -> ",":
                    pass  # TODO(snake): port the rest of this
                    #m_pPaletteSkyFloatingEntitydlg = CreateModalessDialogs<CPaletteSkyFloatingEntityDlg>(GetDesktopWindow());

def __del__(self):
    pass  # TODO(snake): port the rest of this
    #CNtlWEUtil::DestroyModalessDialogs(m_pPaletteSkyFloatingEntitydlg);

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_LOAD_FIELDMAP, m_LoadMinimapBtn)
    DDX_Control(pDX, IDC_FIELD_VISIBLE, m_FieldShowBtn)
    DDX_Control(pDX, IDC_MERGE_VISIBLE, m_MergeBtn)
    DDX_Control(pDX, IDC_LOAD_MERGEMAP, m_LoadMergeMinimapBtn)
    DDX_Control(pDX, IDC_MERGE_HEIGHTFIELD, m_M0)
    DDX_Control(pDX, IDC_MERGE_HEIGHTFIELD2, m_M1)
    DDX_Control(pDX, IDC_MERGE_HEIGHTFIELD3, m_M2)
    DDX_Control(pDX, IDC_MERGE_HEIGHTFIELD4, m_M3)
    DDX_Control(pDX, IDC_MERGE_HEIGHTFIELD5, m_M4)
    DDX_Control(pDX, IDC_MERGE_HEIGHTFIELD6, m_MergeAll)
    DDX_Control(pDX, IDC_MERGE_WORLD_NAME_EDIT, m_MergeWorld)
    DDX_Text(pDX, IDC_MERGE_WORLD_NAME_EDIT, m_MergeWorldPathName)
    DDX_Control(pDX, IDC_MERGE_MAPNAME, m_M5)
    DDX_Control(pDX, IDC_MERGE_BLOOM, m_M6)
    DDX_Control(pDX, IDC_SKY_PALETTE, m_SkyPaletteShow)
    DDX_Text(pDX, IDC_MERGE_SPAWN_FILENAME_DST, m_MergeSpawnDstName)
    DDX_Text(pDX, IDC_MERGE_SPAWN_FILENAME_SRC, m_MergeSpawnSrcName)
    DDX_Control(pDX, IDC_MERGE_SPAWN, m_MergeSpawn)
    DDX_Control(pDX, IDC_MERGE_SPAWN_PATH, m_MergeSpawnPath)

def InitializeWorldData(self) -> None:
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedLoadFieldmap):
        def ON_BN_CLICKED(arg0, OnBnClickedLoadMergemap):
            def ON_BN_CLICKED(arg0, OnBnClickedFieldVisible):
                def ON_BN_CLICKED(arg0, OnBnClickedMergeVisible):
                    def ON_BN_CLICKED(arg0, OnBnClickedLinkWorld):
                        def ON_BN_CLICKED(arg0, OnBnClickedMergeHeightfield6):
                            def ON_BN_CLICKED(arg0, OnBnClickedMergeHeightfield):
                                def ON_BN_CLICKED(arg0, OnBnClickedMergeHeightfield2):
                                    def ON_BN_CLICKED(arg0, OnBnClickedMergeHeightfield3):
                                        def ON_BN_CLICKED(arg0, OnBnClickedMergeHeightfield4):
                                            def ON_BN_CLICKED(arg0, OnBnClickedMergeHeightfield5):
                                                def ON_BN_CLICKED(arg0, OnBnClickedMergeMapname):
                                                    def ON_BN_CLICKED(arg0, OnBnClickedMergeBloom):
                                                        def ON_BN_CLICKED(arg0, OnBnClickedSkyPalette):
                                                            def ON_BN_CLICKED(arg0, OnBnClickedBtnMergeSpawnDst):
                                                                def ON_BN_CLICKED(arg0, OnBnClickedBtnMergeSpawnSrc):
                                                                    def END_MESSAGE_MAP():


                                                                        # CPaletteFieldUI message handlers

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

def OnBnClickedLoadFieldmap(self) -> None:
    Floating = False

    if Floating:
        return

    Floating = True

    dirBackup = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, dirBackup)

    CFileDialog FileDlg(True, "register detail texture layer", "*.dds; *.bmp; *.tga; *.jpg", OFN_HIDEREADONLY, "Data Files (*.dds;*.bmp;*.tga;*.jpg)|*.dds;*.bmp;*.tga;*.jpg||")

    FileDlg.m_ofn.lpstrInitialDir = "tool\\saber\\texture\\Grid Map"

    if FileDlg.DoModal() == IDCANCEL:
        Floating = False
        return

    dGETHDL().m_pFieldUIManager.LoadFieldTexture(FileDlg.GetFileTitle().GetBuffer())

    .SetCurrentDirectory(dirBackup)

    m_LoadMinimapBtn.SetWindowText(FileDlg.GetFileTitle().GetBuffer())

    UpdateData(False)

    Floating = False

def OnBnClickedLoadMergemap(self) -> None:
    Floating = False

    if Floating:
        return

    Floating = True

    dirBackup = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, dirBackup)

    CFileDialog FileDlg(True, "register detail texture layer", "*.dds; *.bmp; *.tga; *.jpg", OFN_HIDEREADONLY, "Data Files (*.dds;*.bmp;*.tga;*.jpg)|*.dds;*.bmp;*.tga;*.jpg||")

    FileDlg.m_ofn.lpstrInitialDir = "tool\\saber\\texture\\Grid Map"

    if FileDlg.DoModal() == IDCANCEL:
        Floating = False
        return

    dGETHDL().m_pMergeUIManager.LoadFieldTexture(FileDlg.GetFileTitle().GetBuffer())

    .SetCurrentDirectory(dirBackup)

    m_LoadMergeMinimapBtn.SetWindowText(FileDlg.GetFileTitle().GetBuffer())

    UpdateData(False)

    Floating = False

def OnBnClickedFieldVisible(self) -> None:
    if m_FieldShowBtn.GetCheck():
        dGETHDL().m_pFieldUIManager.Switch(True)
    else:
        dGETHDL().m_pFieldUIManager.Switch(False)

def OnBnClickedMergeVisible(self) -> None:
    if m_MergeBtn.GetCheck():
        dGETHDL().m_pMergeUIManager.Switch(True)
    else:
        dGETHDL().m_pMergeUIManager.Switch(False)

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    # TODO:  Add extra initialization here
    m_FieldShowBtn.SetCheck(True)
    m_MergeBtn.SetCheck(False)

    m_MergeWorldPathName.Format("null")
    m_MergeSpawnSrcName.Format("null")
    m_MergeSpawnDstName.Format("null")

    m_SkyPaletteShow.SetCheck(False)

    UpdateData(False)

    return True  # return TRUE unless you set the focus to a control
    # EXCEPTION: OCX Property Pages should return FALSE

def WindowProc(self, message, wParam, lParam) -> "LRESULT":
    match message:
        case WM_CLOSE:
            dGET_CUR_PALETTE() = ePM_DEFAULT
            dGETHDL().m_PlanetIOHandler.DestroyAll()
            (AfxGetMainWnd()).m_pSkyFloatingDlg.Reset()
            (AfxGetMainWnd()).m_pSkyFloatingDlg.ShowWindow(SW_HIDE)

            break

        case WM_SHOWWINDOW:
            if m_SkyPaletteShow.GetCheck():
                (AfxGetMainWnd()).m_pSkyFloatingDlg.SetWindowPos(CWnd.wndTopMost, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE)
                (AfxGetMainWnd()).m_pSkyFloatingDlg.ShowWindow(SW_SHOW)

            break

    return CDialog.WindowProc(message, wParam, lParam)

def OnBnClickedLinkWorld(self) -> None:
    dirBackup = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, dirBackup)

    # set dir. info
    pszPathname = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    pidlBrowse: "ITEMIDLIST" = None

    BrInfo: "BROWSEINFO" = None
    BrInfo.hwndOwner = GetSafeHwnd()
    BrInfo.pidlRoot = None
    memset(BrInfo, 0, len(BrInfo))
    BrInfo.pszDisplayName = pszPathname
    BrInfo.lpszTitle = "find a merge project folder"
    pidlBrowse = .SHBrowseForFolder(BrInfo)

    strResult = ""
    if pidlBrowse != None:
        SHGetPathFromIDList(pidlBrowse, pszPathname)

        # check this folder'got already ntl files
        CurDir = [0,]
        GetCurrentDirectory(NTL_MAX_DIR_PATH, CurDir)
        SetCurrentDirectory(pszPathname)
        if (_access("#######.gwp", 0)) == -1:
            .AfxMessageBox("this folder hasn't got ntl world files, please try another one", MB_OK)
            return
        else:
            if CNtlWorldMergeManager.GetInstance().Load(pszPathname):
                m_MergeWorldPathName.Format("%s", pszPathname)
            else:
                m_MergeWorldPathName.Format("null")

            UpdateData(False)

        SetCurrentDirectory(CurDir)
    else:
        return

    .SetCurrentDirectory(dirBackup)

def GetWorldMergeStateNothing(self) -> "RwBool":
    if not m_M0.GetCheck() and not m_M1.GetCheck() and not m_M2.GetCheck() and not m_M3.GetCheck() and not m_M4.GetCheck() and not m_M5.GetCheck() and not m_M6.GetCheck():
        return True
    return False

def GetSpawnMergeStateNothing(self) -> "RwBool":
    if not m_MergeSpawn.GetCheck() and not m_MergeSpawnPath.GetCheck():
        return True
    return False

def OnBnClickedMergeHeightfield6(self) -> None:
    if m_MergeAll.GetCheck():
        m_M0.SetCheck(True)
        m_M1.SetCheck(True)
        m_M2.SetCheck(True)
        m_M3.SetCheck(True)
        m_M4.SetCheck(True)
        m_M5.SetCheck(True)
        m_M6.SetCheck(True)

        m_M0.EnableWindow(False)
        m_M1.EnableWindow(False)
        m_M2.EnableWindow(False)
        m_M3.EnableWindow(False)
        m_M4.EnableWindow(False)
        m_M5.EnableWindow(False)
        m_M6.EnableWindow(False)
    else:
        m_M0.EnableWindow(True)
        m_M1.EnableWindow(True)
        m_M2.EnableWindow(True)
        m_M3.EnableWindow(True)
        m_M4.EnableWindow(True)
        m_M5.EnableWindow(True)
        m_M6.EnableWindow(True)

        m_M0.SetCheck(False)
        m_M1.SetCheck(False)
        m_M2.SetCheck(False)
        m_M3.SetCheck(False)
        m_M4.SetCheck(False)
        m_M5.SetCheck(False)
        m_M6.SetCheck(False)

    UpdateData(False)

def UpdateMergeAll(self) -> "VOID":
    if m_M0.GetCheck() and m_M1.GetCheck() and m_M2.GetCheck() and m_M3.GetCheck() and m_M4.GetCheck() and m_M5.GetCheck() and m_M6.GetCheck():
        m_MergeAll.SetCheck(True)
        UpdateData(False)

        OnBnClickedMergeHeightfield6()

def OnBnClickedMergeHeightfield(self) -> None:
    UpdateMergeAll()

def OnBnClickedMergeHeightfield2(self) -> None:
    UpdateMergeAll()

def OnBnClickedMergeHeightfield3(self) -> None:
    UpdateMergeAll()

def OnBnClickedMergeHeightfield4(self) -> None:
    UpdateMergeAll()

def OnBnClickedMergeHeightfield5(self) -> None:
    UpdateMergeAll()

def OnBnClickedMergeMapname(self) -> None:
    UpdateMergeAll()

def OnBnClickedMergeBloom(self) -> None:
    UpdateMergeAll()

def SetCheckSkyPaletteShow(self, _ShowFlag) -> "VOID":
    m_SkyPaletteShow.SetCheck(_ShowFlag)
    UpdateData(False)

def OnBnClickedSkyPalette(self) -> None:
    if m_SkyPaletteShow.GetCheck():
        dGETDOC().SetFieldPropMode(EFIELDPROP_MODE_OUTDOOR)
        (AfxGetMainWnd()).m_pSkyFloatingDlg.SetWindowPos(CWnd.wndTopMost, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE)
        (AfxGetMainWnd()).m_pSkyFloatingDlg.ShowWindow(SW_SHOW)
    else:
        (AfxGetMainWnd()).m_pSkyFloatingDlg.ShowWindow(SW_HIDE)

def Hide(self) -> "VOID":
    m_SkyPaletteShow.SetCheck(False)

    UpdateData(False)

# void CPaletteFieldUI::OnBnClickedBtnMergeSpawnDst()
# {
# 	char acPathBK[NTL_MAX_DIR_PATH];
# 	::GetCurrentDirectory(NTL_MAX_DIR_PATH, acPathBK);
#
# 	CFileDialog	fileDlg(TRUE, "Dest Spawn File Load", "*.spn",
# 		OFN_HIDEREADONLY,
# 		"Data Files (*.spn)|*.spn||");
#
# 	fileDlg.m_ofn.lpstrInitialDir = "tool\\saber\\spawn";
#
# 	if (fileDlg.DoModal() == IDOK)
# 	{
# 		m_MergeSpawnDstName = fileDlg.GetPathName();
# 		CNtlWorldMergeManager::GetInstance()->LoadSpawnDst(m_MergeSpawnDstName.GetBuffer());
# 	}
# 	UpdateData(FALSE);
#
# 	::SetCurrentDirectory(acPathBK);
# }
#
# void CPaletteFieldUI::OnBnClickedBtnMergeSpawnSrc()
# {
# 	char acPathBK[NTL_MAX_DIR_PATH];
# 	::GetCurrentDirectory(NTL_MAX_DIR_PATH, acPathBK);
#
# 	CFileDialog	fileDlg(TRUE, "Src Spawn File Load", "*.spn",
# 		OFN_HIDEREADONLY,
# 		"Data Files (*.spn)|*.spn||");
#
# 	fileDlg.m_ofn.lpstrInitialDir = "tool\\saber\\spawn";
#
# 	if (fileDlg.DoModal() == IDOK)
# 	{
# 		m_MergeSpawnSrcName = fileDlg.GetPathName();
# 		CNtlWorldMergeManager::GetInstance()->LoadSpawnSrc(m_MergeSpawnSrcName.GetBuffer());
# 	}
# 	UpdateData(FALSE);
#
# 	::SetCurrentDirectory(acPathBK);
# }

def OnBnClickedBtnMergeSpawnDst(self) -> None:
    dirBackup = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, dirBackup)

    # set dir. info
    pszPathname = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    pidlBrowse: "ITEMIDLIST" = None

    BrInfo: "BROWSEINFO" = None
    BrInfo.hwndOwner = GetSafeHwnd()
    BrInfo.pidlRoot = None
    memset(BrInfo, 0, len(BrInfo))
    BrInfo.pszDisplayName = pszPathname
    BrInfo.lpszTitle = "find a spawn dst merge folder"
    pidlBrowse = .SHBrowseForFolder(BrInfo)

    if pidlBrowse != None:
        m_MergeSpawnDstName = pszPathname

        SHGetPathFromIDList(pidlBrowse, pszPathname)

        m_MergeSpawnDstFullName = pszPathname
    UpdateData(False)
    .SetCurrentDirectory(dirBackup)

def OnBnClickedBtnMergeSpawnSrc(self) -> None:
    dirBackup = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, dirBackup)

    # set dir. info
    pszPathname = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    pidlBrowse: "ITEMIDLIST" = None

    BrInfo: "BROWSEINFO" = None
    BrInfo.hwndOwner = GetSafeHwnd()
    BrInfo.pidlRoot = None
    memset(BrInfo, 0, len(BrInfo))
    BrInfo.pszDisplayName = pszPathname
    BrInfo.lpszTitle = "find a spawn src merge folder"
    pidlBrowse = .SHBrowseForFolder(BrInfo)

    if pidlBrowse != None:
        m_MergeSpawnSrcName = pszPathname

        SHGetPathFromIDList(pidlBrowse, pszPathname)

        m_MergeSpawnSrcFullName = pszPathname
    UpdateData(False)
    .SetCurrentDirectory(dirBackup)
