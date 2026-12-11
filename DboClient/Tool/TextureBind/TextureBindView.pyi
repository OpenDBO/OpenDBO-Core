# -*- coding: utf-8 -*-
"""
DboClient/Tool/TextureBind/TextureBindView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TextureBind/TextureBindView.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# TextureBindView.h : CTextureBindView 클래스의 인터페이스
#


# pragma once: Python only imports a module once, so this is now a feature


class CTextureBindView(CView):
    # protected:  (we are all consenting adults here)  # serialization에서만 만들어집니다.
    def __init__(self): ...
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # 특성입니다.
        # public:  (we are all consenting adults here)
    def GetDocument(self) -> "CTextureBindDoc": ...

    # 작업입니다.
    # public:  (we are all consenting adults here)

    # 재정의입니다.
    # public:  (we are all consenting adults here)
    def OnDraw(self, pDC) -> None: ...  # 이 뷰를 그리기 위해 재정의되었습니다.
    def PreCreateWindow(self, cs) -> "BOOL": ...
    # protected:  (we are all consenting adults here)
    def OnPreparePrinting(self, pInfo) -> "BOOL": ...
    def OnBeginPrinting(self, pDC, pInfo) -> None: ...
    def OnEndPrinting(self, pDC, pInfo) -> None: ...

    # 구현입니다.
    # public:  (we are all consenting adults here)
    def __del__(self): ...
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)

    # 생성된 메시지 맵 함수
    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    # #ifndef _DEBUG  // TextureBindView.cpp의 디버그 버전
    def GetDocument(self) -> "CTextureBindDoc":
        pass  # TODO(snake): port the rest of this
# #endif
