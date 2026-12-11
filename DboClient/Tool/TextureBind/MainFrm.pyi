# -*- coding: utf-8 -*-
"""
DboClient/Tool/TextureBind/MainFrm.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TextureBind/MainFrm.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MainFrm.h : CMainFrame 클래스의 인터페이스
#


# pragma once: Python only imports a module once, so this is now a feature

class CMainFrame(CFrameWnd):

    # protected:  (we are all consenting adults here)  # serialization에서만 만들어집니다.
    def __init__(self): ...
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # 특성입니다.
        # public:  (we are all consenting adults here)

    # 작업입니다.
    # public:  (we are all consenting adults here)

    # 재정의입니다.
    # public:  (we are all consenting adults here)
    def PreCreateWindow(self, cs) -> "BOOL": ...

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
