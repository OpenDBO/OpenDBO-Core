# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLSkinDlg_CT.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLSkinDlg_CT.cpp` (390 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLSkinDlg_CT.cpp
* Author :
    pass  # TODO(snake): port the rest of this
* Copyright : (주) NTL
* Date :
    pass  # TODO(snake): port the rest of this
* Abstract :
    pass  # TODO(snake): port the rest of this
*****************************************************************************
* Desc : 881x622 skin with the web patch notes on the right, the
* big start orb at the bottom left and vertical integrity /
* option tabs on the right edge. The whole window is a
* caption (WM_NCHITTEST), so it can be dragged anywhere.
*
*****************************************************************************/


from stdafx import *  # noqa: F403 (it is fine)
from DLSkinDlg_CT import *  # noqa: F403 (it is fine)
from DBOLauncherDef import *  # noqa: F403 (it is fine)
from DLUtility import *  # noqa: F403 (it is fine)
from DLPatchInfo import *  # noqa: F403 (it is fine)
from DLPatchServerConfig import *  # noqa: F403 (it is fine)


# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif


#////////////////////////////////////////////////////////////////////////
#
# CDLSkinDlg_CT
#
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_nIDDownloadProgress = -1
    m_nIDPatchProgress = -1

    m_hIcon = None

    m_uiTotalFilesInUpdateFile = 0
    m_uiCurFilesInUpdateFile = 0

def __del__(self):
    DestroyWindow()

def CreateDlg(self) -> "bool":
    return Create( IDD_SKIN_CT_DLG, None ) ? True : False

def DLMessageProc(self, eMsg, pData) -> None:
    if eDL_EVENT_DOWNLOADING_NFY == eMsg:
        pEvtData = pData

        fRatio = pEvtData.uiCurUpdateSize / pEvtData.uiFileSize
        fCurPos = CT_MAX_PROGRESS_RANGE * fRatio

        SetBltRateX( m_nIDDownloadProgress, fCurPos, CT_MAX_PROGRESS_RANGE, True )

        nRenderCount = 0
        if nRenderCount >= 180:
            nRenderCount = 0

            strBuffer: "CString" = None

            strBuffer.Format( _T( "DownLoadingFile:%s    %4.2fMb%s%4.2fMb" ), pEvtData.strFileName, pEvtData.uiCurUpdateSize / (1024. * 1024.), _T( "/" ), pEvtData.uiFileSize / (1024. * 1024.) )
            m_ctrDownload.EraseBack( self )
            m_ctrDownload.SetWindowText( strBuffer )

        nRenderCount += 1

        if pEvtData.uiCurUpdateSize == pEvtData.uiFileSize and pEvtData.bShowComplete:
            m_ctrDownload.EraseBack( self )
            m_ctrDownload.SetWindowText( _T( "DownLoad Complete" ) )

        UpdateDialog()
    elif eDL_EVENT_PATCH_START_NFY == eMsg:
        pEvtData = pData

        m_uiTotalFilesInUpdateFile = pEvtData.uiPatchFileCnt
        m_uiCurFilesInUpdateFile = 0

        UpdateDialog()
    elif eDL_EVENT_PATCH_UPDATE_NFY == eMsg:
        pEvtData = pData

        strBuffer: "CString" = None
        strBuffer.Format( _T( "%s  %d%s" ), pEvtData.strPatchFileName, ( m_uiCurFilesInUpdateFile / m_uiTotalFilesInUpdateFile * 100. ), _T( "%" ) )

        m_ctrPatch.EraseBack( self )
        m_ctrPatch.SetWindowText( strBuffer )

        m_uiCurFilesInUpdateFile += 1

        fRatio = m_uiCurFilesInUpdateFile / m_uiTotalFilesInUpdateFile
        fCurPos = CT_MAX_PROGRESS_RANGE * fRatio

        SetBltRateX( m_nIDPatchProgress, fCurPos, CT_MAX_PROGRESS_RANGE, True )

        UpdateDialog()
    elif eDL_EVENT_PATCH_COMPLETE_NFY == eMsg:
        m_ctrPatch.EraseBack( self )
        m_ctrPatch.SetWindowText( _T( "DBO Patch Complete!!" ) )

        ShowVersion( g_clDLPatchHistory.GetCurVerClient().Get(), g_clDLPatchHistory.GetPatchFileDate(), g_clDLPatchHistory.GetCurVerLauncher().Get() )

        UpdateDialog()
    elif eDL_EVENT_PATCH_ETC_UPDATE_NFY == eMsg:
        UpdateDialog()
    elif eDL_EVENT_ACTIVE_START == eMsg:
        pEvtData = pData
        m_ctrGameStart.EnableWindow( pEvtData.bOn ? True : False )

        SetBltRateX( m_nIDDownloadProgress, pEvtData.bOn ? CT_MAX_PROGRESS_RANGE : 0, CT_MAX_PROGRESS_RANGE, True )

        UpdateDialog()
    elif eDL_EVENT_ACTIVE_INTEGRITY == eMsg:
        pEvtData = pData
        m_ctrGameIntegrity.EnableWindow( pEvtData.bOn ? True : False )

        SetBltRateX( m_nIDPatchProgress, pEvtData.bOn ? CT_MAX_PROGRESS_RANGE : 0, CT_MAX_PROGRESS_RANGE, True )

        UpdateDialog()
    elif eDL_EVENT_ACTIVE_OPTION == eMsg:
        pEvtData = pData
        m_ctrOption.EnableWindow( pEvtData.bOn ? True : False )

        UpdateDialog()
    elif eDL_EVENT_INTEGRITY_START_NFY == eMsg:
        pEvtData = pData

        m_uiTotalFilesInUpdateFile = pEvtData.uiIntegrithFileCnt
        m_uiCurFilesInUpdateFile = 0

        UpdateDialog()
    elif eDL_EVENT_INTEGRITY_UPDATE_NFY == eMsg:
        pEvtData = pData

        strBuffer: "CString" = None
        strBuffer.Format( _T( "%s  %d%s" ), pEvtData.strUpdateFileName, ( m_uiCurFilesInUpdateFile / m_uiTotalFilesInUpdateFile * 100. ), _T( "%" ) )

        m_ctrPatch.EraseBack( self )
        m_ctrPatch.SetWindowText( strBuffer )

        m_uiCurFilesInUpdateFile += 1

        fRatio = m_uiCurFilesInUpdateFile / m_uiTotalFilesInUpdateFile
        fCurPos = CT_MAX_PROGRESS_RANGE * fRatio

        SetBltRateX( m_nIDPatchProgress, fCurPos, CT_MAX_PROGRESS_RANGE, True )

        UpdateDialog()
    elif eDL_EVENT_INTEGRITY_COMPLETE_NFY == eMsg:
        m_ctrPatch.EraseBack( self )
        m_ctrPatch.SetWindowText( _T( "Checking the DBO integrity is complete." ) )

        UpdateDialog()
    elif eDL_EVENT_UPDATE_VERSION_NFY == eMsg:
        pEvtData = pData

        ShowVersion( pEvtData.strClinetVer, pEvtData.strDate, pEvtData.strLauncherVer )

        UpdateDialog()

def DoDataExchange(self, pDX) -> None:
    CDLSkinBaseDlg.DoDataExchange( pDX )

    DDX_Control( pDX, IDC_CT_EXPLORER_INFORMATION, m_ctrExplorerInfo )
    DDX_Control( pDX, IDC_CT_DOWNLOAD, m_ctrDownload )
    DDX_Control( pDX, IDC_CT_VERSION_INFO, m_ctrVersionInfo )
    DDX_Control( pDX, IDC_CT_PATCH, m_ctrPatch )
    DDX_Control( pDX, IDC_CT_CANCEL, m_ctrCancel )
    DDX_Control( pDX, IDC_CT_GAME_START, m_ctrGameStart )
    DDX_Control( pDX, IDC_CT_GAME_TEST, m_ctrGameIntegrity )
    DDX_Control( pDX, IDC_CT_OPTION, m_ctrOption )

def OnInitDialog(self) -> "BOOL":
    CDLSkinBaseDlg.OnInitDialog()

    MoveWindow( 0, 0, 881, 622 )

    # Background image 설정
    EnableEasyMove()
    SetBitmap( IDB_CT_BACK )
    SetStyle( LO_RESIZE )
    SetTransparentColor( RGB( 255, 0, 255 ) )

    nScreenX = GetSystemMetrics( SM_CXSCREEN ) / 2 - 350
    nScreenY = GetSystemMetrics( SM_CYSCREEN ) / 2 - 250

    # 화면 중앙으로 dialog 이동
    MoveWindow( nScreenX, nScreenY, 881, 622 )

    # Explorer 설정
    m_ctrExplorerInfo.MoveWindow( 402, 63, 402, 449 )

    # 출력 문자열 설정
    m_ctrDownload.MoveWindow( 428, 511, 369, 14 )
    m_ctrDownload.SetWindowText( _T("") )

    m_ctrVersionInfo.MoveWindow( 417, 17, 356, 14 )
    m_ctrVersionInfo.m_clrText = RGB( 0, 0, 0 )
    m_ctrVersionInfo.SetWindowText( _T("") )

    m_ctrPatch.MoveWindow( 428, 536, 369, 14 )
    m_ctrPatch.SetWindowText( _T("") )

    # Cancel 버튼 설정
    m_ctrCancel.SetButtonImg( IDB_CT_CLOSE_UP, IDB_CT_CLOSE_DOWN, IDB_CT_CLOSE_FOC )
    m_ctrCancel.MoveWindow( 827, 20, 32, 32 )

    # Start 버튼 설정
    m_ctrGameStart.SetButtonImg( IDB_CT_START_UP, IDB_CT_START_DOWN, IDB_CT_START_FOC, IDB_CT_START_DISABLE )
    m_ctrGameStart.MoveWindow( 153, 481, 124, 124 )
    m_ctrGameStart.EnableWindow( False )

    # Integrity 버튼 설정
    m_ctrGameIntegrity.SetButtonImg( IDB_CT_INTEGRITY_UP, IDB_CT_INTEGRITY_DOWN, IDB_CT_INTEGRITY_FOC, IDB_CT_INTEGRITY_DISABLE )
    m_ctrGameIntegrity.MoveWindow( 840, 314, 37, 99 )
    m_ctrGameIntegrity.EnableWindow( False )

    # Option 버튼 설정
    m_ctrOption.SetButtonImg( IDB_CT_OPTION_UP, IDB_CT_OPTION_DOWN, IDB_CT_OPTION_FOC, IDB_CT_OPTION_DISABLE )
    m_ctrOption.MoveWindow( 840, 415, 37, 99 )
    m_ctrOption.EnableWindow( False )

    # Download progress bar 설정
    m_nIDDownloadProgress = AddBitmap( IDB_CT_PROGRESS, 431, 527, 363, 7 )
    SetBltRateX( m_nIDDownloadProgress, 0, CT_MAX_PROGRESS_RANGE )

    # Patch progress bar 설정
    m_nIDPatchProgress = AddBitmap( IDB_CT_PROGRESS, 431, 552, 363, 7 )
    SetBltRateX( m_nIDPatchProgress, 0, CT_MAX_PROGRESS_RANGE )

    # Icon 설정
    m_hIcon = AfxGetApp().LoadIcon( IDR_MAINFRAME )
    SetIcon( m_hIcon, True )
    SetIcon( m_hIcon, False )

    # HTTP
    strHtmlInformation = g_clDLPatchServerConfig.GetWebPatchHistoryPath()
    m_ctrExplorerInfo.Navigate( strHtmlInformation, None, None, None, None )

    # Current version
    ShowVersion( g_clDLPatchHistory.GetCurVerClient().Get(), g_clDLPatchHistory.GetPatchFileDate(), g_clDLPatchHistory.GetCurVerLauncher().Get() )

    # Caption
    SetWindowText( g_clDLPatchServerConfig.GetCaptionName() )

    UpdateDialog()

    return True

def DestroyWindow(self) -> "BOOL":
    if m_hIcon:
        .DestroyIcon( m_hIcon )
        m_hIcon = None

    return CDLSkinBaseDlg.DestroyWindow()

def ShowVersion(self, strClientVer, strDate, strLauncherVer) -> None:
    strLastUpdate: "CString" = None
    strLastUpdate.Format( _T( "CurrentVersion: Client: %s(%s), Launcher: %s" ), strClientVer, strDate, strLauncherVer )

    m_ctrVersionInfo.EraseBack( self )
    m_ctrVersionInfo.SetWindowText( strLastUpdate )

def OnPaint(self) -> None:
    if IsIconic():
        CPaintDC dc( self )

        SendMessage( WM_ICONERASEBKGND, dc.GetSafeHdc(), 0 )

        cxIcon = GetSystemMetrics( SM_CXICON )
        cyIcon = GetSystemMetrics( SM_CYICON )

        rect: "CRect" = None
        GetClientRect( rect )

        x = ( rect.Width() - cxIcon + 1 ) / 2
        y = ( rect.Height() - cyIcon + 1 ) / 2

        dc.DrawIcon( x, y, m_hIcon )
    else:
        CDLSkinBaseDlg.OnPaint()

def OnQueryDragIcon(self) -> "HCURSOR":
    return m_hIcon

def OnClose(self) -> None:
    DoUserExit()

def OnNcHitTest(self, point) -> "LRESULT":
    return HTCAPTION

def OnBnClickedCTGameStart(self) -> None:
    DoGameStart()

def OnBnClickedCTCancel(self) -> None:
    DoUserExit()

def OnBnClickedCTIntegrityCheck(self) -> None:
    DoIntegrityCheck()

def OnBnClickedCTOption(self) -> None:
    DoOption()

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_PAINT():
        def ON_WM_QUERYDRAGICON():
            def ON_WM_CLOSE():
                def ON_BN_CLICKED(arg0, OnBnClickedCTGameStart):
                    def ON_BN_CLICKED(arg0, OnBnClickedCTCancel):
                        def ON_BN_CLICKED(arg0, OnBnClickedCTIntegrityCheck):
                            def ON_BN_CLICKED(arg0, OnBnClickedCTOption):
                                def ON_WM_NCHITTEST():
                                    def END_MESSAGE_MAP():
                                        pass  # TODO(snake): port the rest of this
