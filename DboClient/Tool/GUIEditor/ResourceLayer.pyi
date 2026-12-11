# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/ResourceLayer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/ResourceLayer.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from Control.RollupCtrl import *  # noqa: F403 (it is fine)

# CResourceLayer 뷰입니다.

class CResourceLayer(CView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    class RESOURCEDLG(IntEnum):
        /*RESOURCEFILEDLG = 0
        */ RESOURCELISTDLG = auto()
        RESOURCEATTRIBUTEDLG = auto()

    # protected:  (we are all consenting adults here)
    def __init__(self): ...  # 동적 만들기에 사용되는 protected 생성자입니다.
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def OnDraw(self, pDC) -> None: ...  # 이 뷰를 그리기 위해 재정의되었습니다.
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif

    # public:  (we are all consenting adults here)
    def GetRollupDlg(self, eID) -> "CDialog": ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    #variables
    self.m_RollUpCtrl: "CRollupCtrl" = None
    self.m_bInitialized: "BOOL" = None  # RollUpCtrl이 Init되면 TRUE;

    # public:  (we are all consenting adults here)

    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnSetFocus(self, pOldWnd) -> "afx_msg void": ...
    def OnInitialUpdate(self) -> None: ...
