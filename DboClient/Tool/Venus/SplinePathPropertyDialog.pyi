# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/SplinePathPropertyDialog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/SplinePathPropertyDialog.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CSplinePathPropertyDialog 대화 상자입니다.
from PropTree import *  # noqa: F403 (it is fine)

from rwcore import *  # noqa: F403 (it is fine)

class CSplinePathPropertyDialog(CDialog):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    def ResetProperties(self, nCurrentPoint=0) -> None: ...
    def ApplyProperties(self, pItem) -> None: ...

    # public:  (we are all consenting adults here)
    self.m_Initialized: "BOOL" = None
    self.m_PropertyTree: "CPropTree" = None

    self.m_nCurrentPoint: "RwUInt32" = None

    class TIME_TYPE(IntEnum):
        TIME_TYPE_RESET_PROPERTIES = 0x00
        TIME_TYPE_SPLINE_PATH_NAME = auto()


    class _PROPERTY_CONTROL_ID(IntEnum):
        _PROPERTY_CONTROL_NONE = 0x00

        _PROPERTY_CONTROL_SPLINE_PATH_NAME = auto()

        _PROPERTY_CONTROL_CURRENT_INDEX = auto()

        _PROPERTY_CONTROL_TIME = auto()

        _PROPERTY_CONTROL_ID_MAX_COUNT = auto()

    # 대화 상자 데이터입니다.
    class AnonymousEnum2226(IntEnum):
        IDD = IDD_SPLINE_PATH_PROPERTY

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnTimer(self, nIDEvent) -> "afx_msg void": ...
    def OnItemChanged(self, pNotifyStruct, plResult) -> "afx_msg void": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
