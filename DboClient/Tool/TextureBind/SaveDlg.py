# -*- coding: utf-8 -*-
"""
DboClient/Tool/TextureBind/SaveDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/TextureBind/SaveDlg.cpp` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SaveDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TextureBind import *  # noqa: F403 (it is fine)
from SaveDlg import *  # noqa: F403 (it is fine)


# CSaveDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CSaveDlg::IDD, pParent)
        def m_szSavePath(_T) -> ",":
            pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_COMBO_SAVE_TYPE, m_cbbSaveType)
    DDX_Text(pDX, IDC_EDIT_SAVE_PATH, m_szSavePath)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedButtonSavePath):
        def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeComboSaveType):
            def END_MESSAGE_MAP():


                # CSaveDlg 메시지 처리기입니다.

                def OnBnClickedButtonSavePath(self) -> None:
                    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
                    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
                    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
                    #// TODO: 여기에 명령 처리기 코드를 추가합니다.
                    pidlBrowse: "ITEMIDLIST" = None
                    pszPathname = [None] * MAX_PATH  # was char[MAX_PATH]

                    BrInfo: "BROWSEINFO" = None
                    BrInfo.hwndOwner = None  #GetSafeHwnd();
                    BrInfo.pidlRoot = None

                    memset( BrInfo, 0, len(BrInfo) )
                    GetCurrentDirectory( MAX_PATH, pszPathname)
                    BrInfo.pszDisplayName = pszPathname
                    BrInfo.lpszTitle = "Choose the folder for the bound or split textures."
                    BrInfo.ulFlags = BIF_RETURNONLYFSDIRS

                    # 다이얼로그를 띄우기
                    pidlBrowse = .SHBrowseForFolder(BrInfo)

                    if pidlBrowse != None:
                        # 패스를 얻어옴
                        .SHGetPathFromIDList(pidlBrowse, pszPathname)
                        m_szSavePath = pszPathname

                        UpdateData( False )

def OnCbnSelchangeComboSaveType(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    m_nSaveType = m_cbbSaveType.GetCurSel()

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.

    m_cbbSaveType.AddString("128 X 128")
    m_cbbSaveType.AddString("256 X 256")
    m_cbbSaveType.AddString("512 X 512")
    m_cbbSaveType.AddString("1024 X 1024")
    m_cbbSaveType.AddString("2048 X 2048")
    m_cbbSaveType.AddString("4096 X 4096")
    m_nSaveType = 0
    m_cbbSaveType.SetCurSel( m_nSaveType )

    UpdateData( False )


    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.
