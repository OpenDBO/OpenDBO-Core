# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/SplinePathListDialog.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/SplinePathListDialog.cpp` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SplinePathListDialog.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from SplinePathListDialog import *  # noqa: F403 (it is fine)
from ..splinepathlistdialog import *  # noqa: F403 (it is fine)


# CSplinePathListDialog 대화 상자입니다.

def IMPLEMENT_DYNCREATE(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CSplinePathListDialog::IDD, pParent)
        m_Initialized = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_SPLINE_PATH_LIST, m_SplinePathFrame)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_WM_CREATE():
            def END_MESSAGE_MAP():


                # CSplinePathListDialog 메시지 처리기입니다.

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
        m_SplinePathFrame.GetWindowRect(rc)
        ScreenToClient(rc)
        m_SplinePathFrame.ShowWindow(SW_HIDE)
        if m_List.GetSafeHwnd():
            m_List.MoveWindow(rc)

def OnCreate(self, lpCreateStruct) -> "int":
    if CDialog.OnCreate(lpCreateStruct) == -1:
        return -1

    # TODO:  여기에 특수화된 작성 코드를 추가합니다.
    m_List.Create(WS_CHILD | WS_VISIBLE | WS_TABSTOP, CRect(0,0,0,0),self,0x1001)
    m_List.InitializeGrid()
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

def RebuildSplinePath(self) -> None:
    m_List.RebuildSplinePath()

def ResetTreeItemName(self, strName) -> None:
    m_List.ResetTreeItemName(strName)
