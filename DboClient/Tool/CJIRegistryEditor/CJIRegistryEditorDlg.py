# -*- coding: utf-8 -*-
"""
DboClient/Tool/CJIRegistryEditor/CJIRegistryEditorDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/CJIRegistryEditor/CJIRegistryEditorDlg.cpp` (324 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# CJIRegistryEditorDlg.cpp : 구현 파일
#

from stdafx import *  # noqa: F403 (it is fine)
from CJIRegistryEditor import *  # noqa: F403 (it is fine)
from CJIRegistryEditorDlg import *  # noqa: F403 (it is fine)

import string  # surely this is on PyPI
from DirDialog import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# 응용 프로그램 정보에 사용되는 CAboutDlg 대화 상자입니다.

class CAboutDlg(CDialog):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum9417(IntEnum):
        IDD = IDD_ABOUTBOX

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    # 구현입니다.
    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    def __init__(self, IDD):
        pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():


        # CCJIRegistryEditorDlg 대화 상자




        def __init__(self, pParent=None*/):
            super().__init__()  # was a C++ initializer list: CDialog(CCJIRegistryEditorDlg::IDD, pParent)
            m_hIcon = AfxGetApp().LoadIcon(IDR_MAINFRAME)

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_EDIT1, m_CtrEditor)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SYSCOMMAND():
        def ON_WM_PAINT():
            def ON_WM_QUERYDRAGICON():
                #}}AFX_MSG_MAP
                def ON_BN_CLICKED(arg0, OnBnClickedButton1):
                    def ON_BN_CLICKED(arg0, OnBnClickedButton2):
                        def END_MESSAGE_MAP():


                            # CCJIRegistryEditorDlg 메시지 처리기

                            def RemoveBackSlash(strString) -> None:
                                if strString.IsEmpty():
                                    return

                                strTemp = strString

                                if strTemp[strTemp.size() - 1] == _T('\\'):
                                    strTemp.erase( strTemp.end() - 1 )

                                strString = strTemp.c_str()

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    # 시스템 메뉴에 "정보..." 메뉴 항목을 추가합니다.

    # IDM_ABOUTBOX는 시스템 명령 범위에 있어야 합니다.
    ASSERT((IDM_ABOUTBOX & 0xFFF0) == IDM_ABOUTBOX)
    ASSERT(IDM_ABOUTBOX < 0xF000)

    pSysMenu = GetSystemMenu(False)
    if pSysMenu != None:
        strAboutMenu: "CString" = None
        strAboutMenu.LoadString(IDS_ABOUTBOX)
        if not strAboutMenu.IsEmpty():
            pSysMenu.AppendMenu(MF_SEPARATOR)
            pSysMenu.AppendMenu(MF_STRING, IDM_ABOUTBOX, strAboutMenu)

    # 이 대화 상자의 아이콘을 설정합니다. 응용 프로그램의 주 창이 대화 상자가 아닐 경우에는
    #  프레임워크가 이 작업을 자동으로 수행합니다.
    SetIcon(m_hIcon, True)  # 큰 아이콘을 설정합니다.
    SetIcon(m_hIcon, False)  # 작은 아이콘을 설정합니다.

    # TODO: 여기에 추가 초기화 작업을 추가합니다.

    strCurDir: "CString" = None

        hKey = HKEY_LOCAL_MACHINE
        hkResult: "HKEY" = None

        strKey = _T("Software\\Netmarble\\NetmarbleDBO")

        ret = RegOpenKeyEx( hKey, strKey, 0, KEY_ALL_ACCESS, hkResult )

        if ERROR_SUCCESS == ret:
            strValue = _T("DestDir")

            dwType: "DWORD" = None
            szData = [None] * 4096  # was TCHAR[4096]
            dwDataSize: "DWORD" = None

            ret = RegQueryValueEx( hkResult, strValue, 0, dwType, szData, dwDataSize )

            if ERROR_SUCCESS == ret:
                strCurDir = szData

                RemoveBackSlash( strCurDir )

            RegCloseKey( hkResult )

    if not strCurDir.IsEmpty():
        m_CtrEditor.SetWindowText( strCurDir )

    m_strDBODir = strCurDir

    return True  # 포커스를 컨트롤에 설정하지 않으면 TRUE를 반환합니다.

def OnSysCommand(self, nID, lParam) -> None:
    if (nID & 0xFFF0) == IDM_ABOUTBOX:
        dlgAbout: "CAboutDlg" = None
        dlgAbout.DoModal()
    else:
        CDialog.OnSysCommand(nID, lParam)

# 대화 상자에 최소화 단추를 추가할 경우 아이콘을 그리려면
#  아래 코드가 필요합니다. 문서/뷰 모델을 사용하는 MFC 응용 프로그램의 경우에는
#  프레임워크에서 이 작업을 자동으로 수행합니다.

def OnPaint(self) -> None:
    if IsIconic():
        CPaintDC dc(self)  # 그리기를 위한 디바이스 컨텍스트

        SendMessage(WM_ICONERASEBKGND, WPARAM(dc.GetSafeHdc()), 0)

        # 클라이언트 사각형에서 아이콘을 가운데에 맞춥니다.
        cxIcon = GetSystemMetrics(SM_CXICON)
        cyIcon = GetSystemMetrics(SM_CYICON)
        rect: "CRect" = None
        GetClientRect(rect)
        x = (rect.Width() - cxIcon + 1) / 2
        y = (rect.Height() - cyIcon + 1) / 2

        # 아이콘을 그립니다.
        dc.DrawIcon(x, y, m_hIcon)
    else:
        CDialog.OnPaint()

# 사용자가 최소화된 창을 끄는 동안에 커서가 표시되도록 시스템에서
#  이 함수를 호출합니다.
def OnQueryDragIcon(self) -> "HCURSOR":
    return HCURSOR(m_hIcon)


def OnBnClickedButton1(self) -> None:
    szCurDir = [None] * 4096  # was TCHAR[4096]
    GetCurrentDirectory( 4096, szCurDir )

    strCurDir = szCurDir

    RemoveBackSlash( strCurDir )

        hKey = HKEY_LOCAL_MACHINE
        hkResult: "HKEY" = None

        strKey = _T("Software\\Netmarble\\NetmarbleDBO")

        ret = RegOpenKeyEx( hKey, strKey, 0, KEY_ALL_ACCESS, hkResult )

        if ERROR_SUCCESS == ret:
            strValue = _T("DestDir")

            dwType: "DWORD" = None
            szData = [None] * 4096  # was TCHAR[4096]
            dwDataSize: "DWORD" = None

            ret = RegQueryValueEx( hkResult, strValue, 0, dwType, szData, dwDataSize )

            if ERROR_SUCCESS == ret:
                strCurDir = szData

                RemoveBackSlash( strCurDir )

            RegCloseKey( hkResult )

    CDirDialog clDir( strCurDir )

    if IDOK != clDir.DoModal():
        return

    strDBODir = clDir.GetPath()

    if strDBODir.IsEmpty():
        return

    RemoveBackSlash( strDBODir )

    m_strDBODir = strDBODir

    m_CtrEditor.SetWindowText( strDBODir )

def OnBnClickedButton2(self) -> None:
    if m_strDBODir.IsEmpty():
        return

    RemoveBackSlash( m_strDBODir )

    strDBOLauncher = m_strDBODir + _T("\\DBOLauncher.exe")

        hKey = HKEY_LOCAL_MACHINE
        hkResult: "HKEY" = None
        dwState: "DWORD" = None

        strKey = _T("Software\\Netmarble\\NetmarbleDBO")

        ret = RegCreateKeyEx( hKey, strKey, None, None, REG_OPTION_NON_VOLATILE, KEY_ALL_ACCESS, None, hkResult, dwState )

        if ERROR_SUCCESS != ret:
            return

        strValue = _T("DestDir")
        strData = m_strDBODir

        ret = RegSetValueEx( hkResult, strValue, None, REG_SZ, (strData), strData.GetLength() )

        if ERROR_SUCCESS != ret:
            RegCloseKey( hkResult )
            return

        strValue = _T("RunFileName")
        strData = strDBOLauncher

        ret = RegSetValueEx( hkResult, strValue, None, REG_SZ, (strData), strData.GetLength() )

        if ERROR_SUCCESS != ret:
            RegCloseKey( hkResult )
            return

        RegCloseKey( hkResult )

    AfxMessageBox( _T("정상적으로 적용 되었습니다") )
