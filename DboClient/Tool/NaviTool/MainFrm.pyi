# -*- coding: utf-8 -*-
"""
DboClient/Tool/NaviTool/MainFrm.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NaviTool/MainFrm.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MainFrm.h : CMainFrame 클래스의 인터페이스
#


# pragma once: Python only imports a module once, so this is now a feature

CNaviToolView = object  # forward declaration (python: "what is a forward declaration")
class CMainFrame(CFrameWnd):

    # protected:  (we are all consenting adults here)  # serialization에서만 만들어집니다.
    def __init__(self): ...
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # 특성입니다.
        # public:  (we are all consenting adults here)

    # 작업입니다.
    # public:  (we are all consenting adults here)

    # 구현입니다.
    # public:  (we are all consenting adults here)
    def __del__(self): ...
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)  # 컨트롤 모음이 포함된 멤버입니다.
    self.m_wndStatusBar: "CStatusBar" = None
    self.m_wndToolBar: "CToolBar" = None

    # 생성된 메시지 맵 함수
    # protected:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def DestroyWindow(self) -> "BOOL": ...
    # protected:  (we are all consenting adults here)
    def OnWndMsg(self, message, wParam, lParam, pResult) -> "BOOL": ...
