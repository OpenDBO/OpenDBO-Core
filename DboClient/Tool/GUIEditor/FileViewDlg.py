# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/FileViewDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/FileViewDlg.cpp` (97 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# FileViewDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from GUIEditor import *  # noqa: F403 (it is fine)
from FileViewDlg import *  # noqa: F403 (it is fine)
from ..fileviewdlg import *  # noqa: F403 (it is fine)
from GUIResourceView import *  # noqa: F403 (it is fine)
from resource import *  # noqa: F403 (it is fine)

# FileViewDlg 대화 상자입니다.

def IMPLEMENT_DYNCREATE(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CFileViewDlg::IDD, pParent)
        m_bInitialized = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_NOTIFY(arg0, arg1, arg2):
        def ON_WM_SIZE():
            def END_MESSAGE_MAP():


                # FileViewDlg 메시지 처리기입니다.

                def OnInitDialog(self) -> "BOOL":
                    CDialog.OnInitDialog()

                    # TODO:  여기에 추가 초기화 작업을 추가합니다.
                    if not m_FileTree.m_hWnd:
                        if m_FileTree.SubclassDlgItem( IDC_TREE1, self ):
                            m_FileTree.DisplayTree( None /*Display all*/, True /* True = Display Files*/ )
                            #m_FileTree.DisplayTree( "Z:\\", TRUE );

                            #_getcwd( szWorkDir, 256 );
                            #// set the Path to the current Work-Directory
                            #m_FileTree.SetSelPath( szWorkDir );
                            #m_FileTree.SetSelPath( "Z:\\DBO-X\\DboTest\\texture\\gui" );

                    m_bInitialized = True

                    return True  # return TRUE unless you set the focus to a control
                    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def OnTvnSelchangedTree1(self, pNMHDR, pResult) -> None:
    pNMTreeView = LPNMTREEVIEW(pNMHDR)
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    strFullPath = m_FileTree.GetFullPath( pNMTreeView.itemNew.hItem )
    strSubPath = m_FileTree.GetSubPath( strFullPath )

    if m_ExtFilter.GetType( strFullPath ) == CExtFilter.IMAGE:
        g_pResourceView.LoadImage( strFullPath, strSubPath )
        g_pResourceView.Invalidate()

    *pResult = 0

def OnSize(self, nType, cx, cy) -> None:
    CDialog.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    if m_bInitialized:
        pWindow = GetDlgItem( IDC_TREE1 )

        if pWindow:
            rc: "CRect" = None
            pWindow.GetWindowRect( rc )
            ScreenToClient( rc )
            pWindow.MoveWindow( rc.left, rc.top, cx, rc.Height() )
