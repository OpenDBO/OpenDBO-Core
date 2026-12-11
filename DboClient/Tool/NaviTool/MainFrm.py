# -*- coding: utf-8 -*-
"""
DboClient/Tool/NaviTool/MainFrm.py

Python module, lovingly hand-ported from `DboClient/Tool/NaviTool/MainFrm.cpp` (105 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MainFrm.cpp : CMainFrame 클래스의 구현
#

from stdafx import *  # noqa: F403 (it is fine)
from NaviTool import *  # noqa: F403 (it is fine)

from MainFrm import *  # noqa: F403 (it is fine)

from NaviTestBed import *  # noqa: F403 (it is fine)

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


def OnCreate(self, lpCreateStruct) -> "int":
    if CFrameWnd.OnCreate(lpCreateStruct) == -1:
        return -1

    if not m_wndToolBar.CreateEx(self, TBSTYLE_FLAT, WS_CHILD | WS_VISIBLE | CBRS_TOP | CBRS_GRIPPER | CBRS_TOOLTIPS | CBRS_FLYBY | CBRS_SIZE_DYNAMIC) or not m_wndToolBar.LoadToolBar(IDR_MAINFRAME):
        TRACE0("Failed to create toolbar\n")
        return -1  # 만들지 못했습니다.

    if not m_wndStatusBar.Create(self) or not m_wndStatusBar.SetIndicators(indicators, len(indicators)/len(UINT)):
        TRACE0("Failed to create status bar\n")
        return -1  # 만들지 못했습니다.

    # TODO: 도구 모음을 도킹할 수 없게 하려면 이 세 줄을 삭제하십시오.
    m_wndToolBar.EnableDocking(CBRS_ALIGN_ANY)
    EnableDocking(CBRS_ALIGN_ANY)
    DockControlBar(m_wndToolBar)

    GetNaviTestBed().Create( GetSafeHwnd(), 320, 240 )

    return 0

# CMainFrame 진단

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CFrameWnd.AssertValid()

def Dump(self, dc) -> None:
    CFrameWnd.Dump(dc)

# #endif //_DEBUG


# CMainFrame 메시지 처리기
def DestroyWindow(self) -> "BOOL":
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
    return CFrameWnd.DestroyWindow()

def OnWndMsg(self, message, wParam, lParam, pResult) -> "BOOL":
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.

    return CFrameWnd.OnWndMsg(message, wParam, lParam, pResult)
