# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/ActionListDialog.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/ActionListDialog.cpp` (97 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ActionListDialog.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from ActionListDialog import *  # noqa: F403 (it is fine)
from ..actionlistdialog import *  # noqa: F403 (it is fine)


# CActionListDialog 대화 상자입니다.

def IMPLEMENT_DYNCREATE(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CActionListDialog::IDD, pParent)
        m_Initialized = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_ACTION_LIST, m_ActionFrame)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_WM_CREATE():
            def END_MESSAGE_MAP():


                # CActionListDialog 메시지 처리기입니다.

                def OnInitDialog(self) -> "BOOL":
                    CDialog.OnInitDialog()

                    # TODO:  여기에 추가 초기화 작업을 추가합니다.
                    m_Initialized = True

                    return True  # return TRUE unless you set the focus to a control
                    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def OnSize(self, nType, cx, cy) -> None:
    CDialog.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    if m_Initialized:
        rc: "CRect" = None
        m_ActionFrame.GetWindowRect(rc)
        ScreenToClient(rc)
        m_ActionFrame.ShowWindow(SW_HIDE)
        if m_List.GetSafeHwnd():
            m_List.MoveWindow(rc)
        #		m_List.SetWindowPos(0,-1,-1,cx,cy,SWP_SHOWWINDOW);

def OnCreate(self, lpCreateStruct) -> "int":
    if CDialog.OnCreate(lpCreateStruct) == -1:
        return -1

    # TODO:  여기에 특수화된 작성 코드를 추가합니다.
    m_List.Create(WS_CHILD | WS_VISIBLE | WS_TABSTOP, CRect(0,0,0,0),self,0x1001)
    m_List.InitializeGrid()
    #	m_List.SetExtendedStyle(0);
    m_List.SetExtendedStyle(LVS_EX_GRIDLINES)
    m_List.ModifyStyleEx(0,WS_EX_CLIENTEDGE)

    return 0


def PreTranslateMessage(self, pMsg) -> "BOOL":
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
    if pMsg.message == WM_KEYDOWN:
        if pMsg.wParam == VK_RETURN:
            return False
        if pMsg.wParam == VK_ESCAPE:
            return False
    return CDialog.PreTranslateMessage(pMsg)

def ResetResourceSystem(self) -> None:
    m_List.ResetResourceSystem()
