# -*- coding: utf-8 -*-
"""
DboClient/Tool/SimplePatcher/SimplePatcherDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/SimplePatcher/SimplePatcherDlg.cpp` (252 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SimplePatcherDlg.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from SimplePatcher import *  # noqa: F403 (it is fine)
from SimplePatcherDlg import *  # noqa: F403 (it is fine)
from LocalConfig import *  # noqa: F403 (it is fine)
from PatchInfo import *  # noqa: F403 (it is fine)
from Patcher import *  # noqa: F403 (it is fine)


# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


def AttachBackSlash(strString) -> None:
    if strString.IsEmpty():
        strString += _T( "\\" )
    else:
        if strString[strString.GetLength() - 1] != _T( '\\' ):
            strString += _T( "\\" )


def __init__(self, pParent=None*/):
    super().__init__()  # was a C++ initializer list: CDialog(CSimplePatcherDlg::IDD, pParent)
    m_hIcon = AfxGetApp().LoadIcon(IDR_MAINFRAME)

    m_pLocalConfig = None
    m_pPatchHistory = None
    m_pPatcher = None

    m_nPatchTotalCnt = 0
    m_nPatchCurCnt = 0

def PatchBegin(self, nPatchCnt) -> None:
    if 0 == nPatchCnt:
        ASSERT( nPatchCnt )

        m_nPatchTotalCnt = ePROGRESS_RANGE
        m_nPatchCurCnt = 0
    else:
        m_nPatchTotalCnt = nPatchCnt
        m_nPatchCurCnt = 0

    m_ctrProgress.SetRange( 0, ePROGRESS_RANGE )

    UpdateProgress()

def PatchUpdate(self) -> None:
    pass  # TODO(snake): port the rest of this

def PatchEnd(self) -> None:
    m_nPatchCurCnt += 1

    if m_nPatchCurCnt >= m_nPatchTotalCnt:
        m_nPatchCurCnt = m_nPatchTotalCnt

    UpdateProgress()

def UpdateProgress(self) -> None:
    nCurStep = ((m_nPatchCurCnt / m_nPatchTotalCnt) * ePROGRESS_RANGE)

    m_ctrProgress.SetPos( nCurStep )

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)

    DDX_Control(pDX, IDC_SIMPLEPATCHER_PROGRESS, m_ctrProgress)

def DestroyWindow(self) -> "BOOL":
    if m_pPatcher:
        del m_pPatcher
        m_pPatcher

    if m_pPatchHistory:
        del m_pPatchHistory
        m_pPatchHistory = None

    if m_pLocalConfig:
        del m_pLocalConfig
        m_pLocalConfig = None

    return CDialog.DestroyWindow()

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_PAINT():
        def ON_WM_QUERYDRAGICON():
            #}}AFX_MSG_MAP
            def ON_BN_CLICKED(arg0, OnBnClickedSimplepatcherPatchStart):
                def END_MESSAGE_MAP():


                    def OnInitDialog(self) -> "BOOL":
                        CDialog.OnInitDialog()

                        m_ctrProgress.SetRange( 0, ePROGRESS_RANGE )

                        SetIcon(m_hIcon, True)  # Set big icon
                        SetIcon(m_hIcon, False)  # Set small icon

                        m_pLocalConfig = CLocalConfig

                        if not m_pLocalConfig.Load( _T( "SimplePatch/PatchConfig.XML" ) ):
                            AfxMessageBox( _T("SimplePatch/PatchConfig.XML 파일 로딩 실패") )

                            .PostMessage( None, WM_QUIT, 0, 0 )

                            return False

                        m_pPatchHistory = CPatchHistory

                        if not m_pPatchHistory.LoadCurVersionList( _T( "CurrentPatchVer.XML" ) ):
                            AfxMessageBox( _T("CurrentPatchVer.XML 파일 로딩 실패.") )

                            .PostMessage( None, WM_QUIT, 0, 0 )

                            return False

                        if m_pLocalConfig.GetPatchFileVer() == m_pPatchHistory.GetCurVerClient().Get():
                            AfxMessageBox( _T( "현재 클라이언트가 최신버전이어서 패치를 수행할 수 없습니다." ) )

                            .PostMessage( None, WM_QUIT, 0, 0 )

                            return False
                        else:
                            m_pPatcher = CPatcher

                        GetDlgItem( IDC_SIMPLEPATCHER_PATCH_START ).EnableWindow( True )

                        return True

def OnPaint(self) -> None:
    if IsIconic():
        CPaintDC dc(self)

        SendMessage(WM_ICONERASEBKGND, WPARAM(dc.GetSafeHdc()), 0)

        # Center icon in client rectangle
        cxIcon = GetSystemMetrics(SM_CXICON)
        cyIcon = GetSystemMetrics(SM_CYICON)
        rect: "CRect" = None
        GetClientRect(rect)
        x = (rect.Width() - cxIcon + 1) / 2
        y = (rect.Height() - cyIcon + 1) / 2

        # Draw the icon
        dc.DrawIcon(x, y, m_hIcon)
    else:
        CDialog.OnPaint()

def OnQueryDragIcon(self) -> "HCURSOR":
    return HCURSOR(m_hIcon)

def OnBnClickedSimplepatcherPatchStart(self) -> None:
    GetDlgItem( IDC_SIMPLEPATCHER_PATCH_START ).EnableWindow( False )

    CPatcher.s_bCancelPatch = False

    szCurDir = [None] * 4096  # was TCHAR[4096]
    GetCurrentDirectory( 4096, szCurDir )

    strDestPatchPath = szCurDir
    strDestPatchPath.Replace( _T( "/" ), _T( "\\" ) )

    strCurFullPatchFileName = szCurDir
    AttachBackSlash( strCurFullPatchFileName )
    strCurFullPatchFileName += m_pLocalConfig.GetPatchFileName()
    strCurFullPatchFileName.Replace( _T( "/" ), _T( "\\" ) )

    if m_pPatcher.DoPatch( strDestPatchPath, strCurFullPatchFileName ):
        m_pPatchHistory.SetPatchFileDate( m_pLocalConfig.GetPatchFileDate() )

        clVer: "CPatchVersion" = None
        clVer.Set( m_pLocalConfig.GetPatchFileVer() )

        m_pPatchHistory.SetCurVerClient( clVer )

        AfxMessageBox( _T( "패치가 성공적으로 업데이트 되었습니다." ) )

        .PostMessage( None, WM_QUIT, 0, 0 )
    else:
        AfxMessageBox( _T( "패치가 취소 되었습니다." ) )

        .PostMessage( None, WM_QUIT, 0, 0 )

def OnCancel(self) -> None:
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.

    CPatcher.s_bCancelPatch = True

    CDialog.OnCancel()
