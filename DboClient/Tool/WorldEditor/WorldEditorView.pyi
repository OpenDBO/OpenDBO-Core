# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/WorldEditorView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/WorldEditorView.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# WorldEditorView.h : iCWorldEditorView 클래스의 인터페이스
#


# pragma once: Python only imports a module once, so this is now a feature


class CWorldEditorView(CView):
    # protected:  (we are all consenting adults here)  # serialization에서만 만들어집니다.
    def __init__(self): ...
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # 특성
        # public:  (we are all consenting adults here)
    def GetDocument(self) -> "CWorldEditorDoc": ...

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
    def OnMouseWheel(self, nFlags, zDelta, pt) -> "afx_msg BOOL": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...

# #ifndef _DEBUG  // WorldEditorView.cpp의 디버그 버전
def GetDocument(self) -> "CWorldEditorDoc":
    pass  # TODO(snake): port the rest of this
# #endif
