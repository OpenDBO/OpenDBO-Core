# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/MainFrm.py

Python module, lovingly hand-ported from `DboClient/Tool/CharacterEditor/MainFrm.cpp` (153 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MainFrm.cpp : CMainFrame 클래스의 구현
#

from stdafx import *  # noqa: F403 (it is fine)
from CharacterEditor import *  # noqa: F403 (it is fine)

from MainFrm import *  # noqa: F403 (it is fine)
from ..mainfrm import *  # noqa: F403 (it is fine)

from AnimationView import *  # noqa: F403 (it is fine)


# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CMainFrame

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def ON_WM_CREATE():
            def END_MESSAGE_MAP():

                static UINT indicators[] =
    ID_SEPARATOR,  # 상태 줄 표시기
    ID_INDICATOR_CAPS,
    ID_INDICATOR_NUM,
    ID_INDICATOR_SCRL,


# CMainFrame 생성/소멸

def __init__(self):
    pass  # TODO(snake): port the rest of this
    # TODO: 여기에 멤버 초기화 코드를 추가합니다.

def __del__(self):
    pass  # TODO(snake): port the rest of this

def ControllBarInitialize(self) -> None:
    maptoolbarsize: "CSize" = None

    maptoolbarsize.cx = 300
    pDC = .GetDC(None)

    maptoolbarsize.cy = GetDeviceCaps( pDC, VERTRES) - 350
    .ReleaseDC( None, pDC )

    m_wndEditBar.Create(self, maptoolbarsize , IDW_PROP_BAR)
    m_wndEditBar.ShowWindow( SW_HIDE )

    m_wndEditBar.SetBarStyle( m_wndEditBar.GetBarStyle() | CBRS_TOOLTIPS | CBRS_FLYBY | CBRS_SIZE_DYNAMIC )
    m_wndEditBar.AddView("Animation", RUNTIME_CLASS(CAnimationView))

    # Add map toolbar palette...
    m_wndEditBar.EnableDocking( CBRS_ALIGN_RIGHT | CBRS_ALIGN_LEFT )  #| CBRS_ALIGN_TOP | CBRS_ALIGN_BOTTOM );

def OnCreate(self, lpCreateStruct) -> "int":
    if CFrameWnd.OnCreate(lpCreateStruct) == -1:
        return -1

    if not m_wndToolBar.CreateEx(self, TBSTYLE_FLAT, WS_CHILD | WS_VISIBLE | CBRS_TOP | CBRS_GRIPPER | CBRS_TOOLTIPS | CBRS_FLYBY | CBRS_SIZE_DYNAMIC) or not m_wndToolBar.LoadToolBar(IDR_MAINFRAME):
        TRACE0("도구 모음을 만들지 못했습니다.\n")
        return -1  # 만들지 못했습니다.

    if not m_wndStatusBar.Create(self) or not m_wndStatusBar.SetIndicators(indicators, len(indicators)/len(UINT)):
        TRACE0("상태 표시줄을 만들지 못했습니다.\n")
        return -1  # 만들지 못했습니다.
    # TODO: 도구 모음을 도킹할 수 없게 하려면 이 세 줄을 삭제하십시오.
    m_wndToolBar.EnableDocking(CBRS_ALIGN_ANY)
    EnableDocking(CBRS_ALIGN_ANY)
    DockControlBar(m_wndToolBar)


    CenterWindow()
    ShowWindow(SW_SHOW)
    UpdateWindow()

    ControllBarInitialize()

    return 0

def PreCreateWindow(self, cs) -> "BOOL":
    if not CFrameWnd.PreCreateWindow(cs):
        return False
    # TODO: CREATESTRUCT cs를 수정하여 여기에서
    # Window 클래스 또는 스타일을 수정합니다.

    return True


# CMainFrame 진단

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CFrameWnd.AssertValid()

def Dump(self, dc) -> None:
    CFrameWnd.Dump(dc)

# #endif //_DEBUG


# CMainFrame 메시지 처리기


def ActivateFrame(self, nCmdShow) -> None:
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
    bFirsttime = True
    if bFirsttime:
        bFirsttime = False

        viewwndRect: "RECT" = None
        GetActiveView().GetWindowRect(viewwndRect)

        maptoolbarsize: "SIZE" = None
        maptoolbarsize.cx = 350
        maptoolbarsize.cy = viewwndRect.bottom - viewwndRect.top - 114

        self.m_wndEditBar.SetFloatingSize( maptoolbarsize )
        DockControlBar(m_wndEditBar, AFX_IDW_DOCKBAR_RIGHT)
        m_wndEditBar.ShowWindow( SW_NORMAL )

    CFrameWnd.ActivateFrame(nCmdShow)
