# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/MainFrm.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool/MainFrm.cpp` (185 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MainFrm.cpp : implementation of the CMainFrame class
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool import *  # noqa: F403 (it is fine)
from RightToolView import *  # noqa: F403 (it is fine)
from LeftTreeView import *  # noqa: F403 (it is fine)
from BottomToolView import *  # noqa: F403 (it is fine)
from AnimToolView import *  # noqa: F403 (it is fine)
from ViewerView import *  # noqa: F403 (it is fine)
from MTDef import *  # noqa: F403 (it is fine)
from AnimAttrView import *  # noqa: F403 (it is fine)

from MainFrm import *  # noqa: F403 (it is fine)

WIDTH_LEFTVIEW = 200
WIDTH_RIGHTVIEW = 345
HEIGHT_ANIMTOOLVIEW = 55
HEIGHT_BOTTOMTOOLVIEW = 220
HEIGHT_ANIMSETVIEW = 470


# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CMainFrame

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def ON_WM_CREATE():
            def ON_WM_SIZE():
                def END_MESSAGE_MAP():


                    # CMainFrame construction/destruction

                    # 미니 덤프 선언(전역변수로 선언만 하면 끝)
                    def g_MiniDump(arg0) -> "MiniDumper": ...

def __init__(self):
    # TODO: add member initialization code here
    m_bCreate = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnCreate(self, lpCreateStruct) -> "int":
    if CFrameWnd.OnCreate(lpCreateStruct) == -1:
        return -1

    if not m_wndToolBar.CreateEx(self, TBSTYLE_FLAT, WS_CHILD | WS_VISIBLE | CBRS_TOP | CBRS_GRIPPER | CBRS_TOOLTIPS | CBRS_FLYBY | CBRS_SIZE_DYNAMIC) or not m_wndToolBar.LoadToolBar(IDR_MAINFRAME):
        TRACE0("Failed to create toolbar\n")
        return -1  # fail to create

    # TODO: Delete these three lines if you don't want the toolbar to be dockable
    m_wndToolBar.EnableDocking(CBRS_ALIGN_ANY)
    EnableDocking(CBRS_ALIGN_ANY)
    DockControlBar(m_wndToolBar)

    # 툴바 속성
    m_wndToolBar.SetButtonStyle(0, TBBS_CHECKBOX)
    m_wndToolBar.SetButtonStyle(1, TBBS_CHECKBOX)
    m_wndToolBar.SetButtonStyle(2, TBBS_CHECKBOX)

    # 버젼을 윈도우에 표시한다.
    SetWindowText(MT_WINDOW_NAME)

    return 0

def OnCreateClient(self, lpcs, pContext) -> "BOOL":
    rc: "RECT" = None
    GetClientRect(rc)

    nWidthViewer = rc.right - rc.left - WIDTH_LEFTVIEW - WIDTH_RIGHTVIEW
    nHeightViewer = rc.bottom - rc.top - HEIGHT_BOTTOMTOOLVIEW - HEIGHT_ANIMTOOLVIEW

    m_wndColSplitter.CreateStatic(self, 1, 3)
    m_wndColSplitter.SetColumnInfo(0, WIDTH_LEFTVIEW, 10)
    m_wndColSplitter.SetColumnInfo(1, nWidthViewer , 10)
    m_wndColSplitter.SetColumnInfo(2, WIDTH_RIGHTVIEW, 10)

    m_wndColSplitter.CreateView(0, 0, RUNTIME_CLASS(CLeftTreeView), CSize(WIDTH_LEFTVIEW, rc.bottom), pContext)

    m_wndRowSplitter.CreateStatic(m_wndColSplitter, 3, 1, WS_CHILD | WS_VISIBLE, m_wndColSplitter.IdFromRowCol(0, 1))
    m_wndRowSplitter.CreateView(0, 0, RUNTIME_CLASS(CViewerView), CSize(nWidthViewer, nHeightViewer), pContext)
    m_wndRowSplitter.CreateView(1, 0, RUNTIME_CLASS(CAnimToolView), CSize(nWidthViewer, HEIGHT_ANIMTOOLVIEW), pContext)
    m_wndRowSplitter.CreateView(2, 0, RUNTIME_CLASS(CBottomToolView), CSize(nWidthViewer, HEIGHT_BOTTOMTOOLVIEW), pContext)

    #m_wndColSplitter.CreateView(0, 2, RUNTIME_CLASS(CRightToolView), CSize(WIDTH_RIGHTVIEW, rc.bottom), pContext);
    m_wndRowSplitter2.CreateStatic(m_wndColSplitter, 2, 1, WS_CHILD + WS_VISIBLE, m_wndColSplitter.IdFromRowCol(0, 2))
    m_wndRowSplitter2.CreateView(0, 0, RUNTIME_CLASS(CRightToolView), CSize(WIDTH_RIGHTVIEW, HEIGHT_ANIMSETVIEW), pContext)
    m_wndRowSplitter2.CreateView(1, 0, RUNTIME_CLASS(CAnimAttrView), CSize(WIDTH_RIGHTVIEW, rc.bottom - rc.top - HEIGHT_ANIMSETVIEW), pContext)

    m_bCreate = True
    return True

def PreCreateWindow(self, cs) -> "BOOL":
    if not CFrameWnd.PreCreateWindow(cs):
        return False
    # TODO: Modify the Window class or styles here by modifying
    #  the CREATESTRUCT cs

    # 윈도우 크기 설정
    cs.cx = 1024
    cs.cy = 768
    cs.style = WS_OVERLAPPED | WS_CAPTION | WS_MAXIMIZEBOX | WS_MINIMIZEBOX | WS_SYSMENU | WS_MAXIMIZE

    return True

def GetViewWindow(self) -> "HWND":
    pTempWind = m_wndRowSplitter.GetPane(0,0)

    return pTempWind.GetSafeHwnd()

def GetTabWindow(self) -> "HWND":
    pTempWind = m_wndColSplitter.GetPane(0, 0)
    return pTempWind.GetSafeHwnd()

def GetRightWindow(self) -> "HWND":
    pTempWind = m_wndColSplitter.GetPane(0, 2)
    return pTempWind.GetSafeHwnd()

# CMainFrame diagnostics

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CFrameWnd.AssertValid()

def Dump(self, dc) -> None:
    CFrameWnd.Dump(dc)

# #endif //_DEBUG


# CMainFrame message handlers



def OnSize(self, nType, cx, cy) -> None:
    if m_bCreate and cx > 0 and cy > 0:
        nViewerWidth = cx - WIDTH_LEFTVIEW - WIDTH_RIGHTVIEW
        nViewerHeight = cy - HEIGHT_ANIMTOOLVIEW - HEIGHT_BOTTOMTOOLVIEW

        m_wndColSplitter.SetColumnInfo(0, WIDTH_LEFTVIEW, 10)
        m_wndColSplitter.SetColumnInfo(1, nViewerWidth, 10)
        m_wndColSplitter.SetColumnInfo(2, WIDTH_RIGHTVIEW, 10)

        m_wndRowSplitter.SetRowInfo(0, nViewerHeight, 10)

    CFrameWnd.OnSize(nType, cx, cy)
