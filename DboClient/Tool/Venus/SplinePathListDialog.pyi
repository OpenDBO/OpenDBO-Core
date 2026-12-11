# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/SplinePathListDialog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/SplinePathListDialog.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CSplinePathListDialog 대화 상자입니다.
from SplinePathListCtrl import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)

class CSplinePathListDialog(CDialog):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this



        # public:  (we are all consenting adults here)
    self.m_Initialized: "BOOL" = None
    self.m_List: "CSplinePathListCtrl" = None


    def RebuildSplinePath(self) -> None: ...
    def ResetTreeItemName(self, strName) -> None: ...

    # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum7560(IntEnum):
        IDD = IDD_SPLINE_PATH_LIST

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    self.m_SplinePathFrame: "CStatic" = None
