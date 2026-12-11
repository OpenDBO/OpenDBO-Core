# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWEView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWEView.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# NtlWEView.h : iCNtlWEView 클래스의 인터페이스
#


# pragma once: Python only imports a module once, so this is now a feature


class CNtlWEView(CView):
    # protected:  (we are all consenting adults here)  # serialization에서만 만들어집니다.
    def __init__(self): ...
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # 특성
        # public:  (we are all consenting adults here)
    def GetDocument(self) -> "CNtlWEDoc": ...

    # 작업
    # public:  (we are all consenting adults here)

    # 재정의
    # public:  (we are all consenting adults here)
    def OnDraw(self, pDC) -> None: ...  # 이 뷰를 그리기 위해 재정의되었습니다.
    def PreCreateWindow(self, cs) -> "BOOL": ...
    # protected:  (we are all consenting adults here)
    def OnPreparePrinting(self, pInfo) -> "BOOL": ...
    def OnBeginPrinting(self, pDC, pInfo) -> None: ...
    def OnEndPrinting(self, pDC, pInfo) -> None: ...

    # 구현
    # public:  (we are all consenting adults here)
    def __del__(self): ...
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)

    # 메시지 맵 함수를 생성했습니다.
    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...
    def OnKeyDown(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnMouseWheel(self, nFlags, zDelta, pt) -> "afx_msg BOOL": ...
    # public:  (we are all consenting adults here)
    def OnRButtonDown(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnContextMenu(self, pWnd, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnRButtonUp(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnSetCursor(self, pWnd, nHitTest, message) -> "afx_msg BOOL": ...

    # public:  (we are all consenting adults here)
    def IsNMapPropEditingEnable(self) -> "RwBool": ...
    # public:  (we are all consenting adults here)
    def OnLButtonDblClk(self, nFlags, point) -> "afx_msg void": ...

# #ifndef _DEBUG  // NtlWEView.cpp의 디버그 버전
def GetDocument(self) -> "CNtlWEDoc":
    pass  # TODO(snake): port the rest of this
# #endif
