# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/MeshLayer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/MeshLayer.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CMeshLayer 뷰입니다.
from RollupCtrl import *  # noqa: F403 (it is fine)

class CMeshLayer(CView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # 동적 만들기에 사용되는 protected 생성자입니다.
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    self.m_bInitialized: "BOOL" = None
    self.m_RollupControl: "CRollupCtrl" = None

    class EDIT_DIALOG(IntEnum):
        EDIT_DIALOG_MESH_LIST = 0x00
        EDIT_DIALOG_ANIMATION_LIST = auto()
        EDIT_DIALOG_UV_ANIMATION_LIST = auto()
        EDIT_DIALOG_PROPERTY = auto()

    # public:  (we are all consenting adults here)

    def InitializeList(self) -> None: ...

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
