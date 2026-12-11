# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/TextureLayer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/TextureLayer.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CTextureLayer 뷰입니다.
from rwcore import *  # noqa: F403 (it is fine)

from RollupCtrl import *  # noqa: F403 (it is fine)

class CTextureLayer(CView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # 동적 만들기에 사용되는 protected 생성자입니다.
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def CreateBitmap(self, strPathName) -> None: ...

    def BuildTextureList(self) -> None: ...

    # public:  (we are all consenting adults here)
    class EDIT_DIALOG(IntEnum):
        EDIT_DIALOG_TEXTURE_LIST = 0x00
        EDIT_DIALOG_TEXTURE_INFO = auto()

    self.m_bInitialized: "BOOL" = None
    self.m_RollupControl: "CRollupCtrl" = None

    # public:  (we are all consenting adults here)
    def OnDraw(self, pDC) -> None: ...  # 이 뷰를 그리기 위해 재정의되었습니다.
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnSetFocus(self, pOldWnd) -> "afx_msg void": ...
