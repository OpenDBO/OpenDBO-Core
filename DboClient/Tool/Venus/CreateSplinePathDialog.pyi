# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/CreateSplinePathDialog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/CreateSplinePathDialog.h` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CCreateSplinePathDialog 대화 상자입니다.
import string  # surely this is on PyPI
from PropTree import *  # noqa: F403 (it is fine)

from NtlEffectSplinePath import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)

class CCreateSplinePathDialog(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...


    # public:  (we are all consenting adults here)
    class TIME_TYPE(IntEnum):
        TIME_TYPE_RESET_PROPERTIES = 0x00

    class _PROPERTY_CONTROL_ID(IntEnum):
        _PROPERTY_CONTROL_NONE = 0x00

        # EFFECT
        _PROPERTY_CONTROL_NAME = auto()

        _PROPERTY_CONTROL_AXIS_TYPE = auto()
        _PROPERTY_CONTROL_SPLINE_TYPE = auto()
        _PROPERTY_CONTROL_CURVE_TYPE = auto()

        _PROPERTY_CONTROL_TIME = auto()

        _PROPERTY_CONTROL_CONTROL_COUNT = auto()
        _PROPERTY_CONTROL_CURVE_SUBDIVISION_COUNT = auto()

        _PROPERTY_CONTROL_FROWARD_X = auto()
        _PROPERTY_CONTROL_FROWARD_Y = auto()
        _PROPERTY_CONTROL_FROWARD_Z = auto()

        _PROPERTY_CONTROL_POINT_SPEED = auto()

        _PROPERTY_CONTROL_ROTATE_COUNT = auto()
        _PROPERTY_CONTROL_RADIUS = auto()

        _PROPERTY_CONTROL_ROTATE_DIRECTION = auto()

        _PROPERTY_CONTROL_ID_MAX_COUNT = auto()
    # public:  (we are all consenting adults here)
    self.m_Initialized: "BOOL" = None
    self.m_PropertyTree: "CPropTree" = None

    self.m_strName: "str" = None
    self.m_Info: "CNtlEffectSplinePath.INFO" = None

    self.m_nCurveType: "int" = None
    self.m_nSplineType: "int" = None

    self.m_pSplinePath: "CNtlEffectSplinePath" = None

    def SetSplinePath(self, strName) -> None: ...
    def SetSplinePath(self, pSplinePath) -> None: ...

    # public:  (we are all consenting adults here)
    def SetProperties(self) -> None: ...
    def SetProperties_Line(self, pRoot) -> None: ...
    def SetProperties_Circle(self, pRoot) -> None: ...
    def SetProperties_Herix(self, pRoot) -> None: ...
    def SetProperties_SineCurve(self, pRoot) -> None: ...

    def Properties_PointSpeed(self, pRoot) -> None: ...
    def Properties_Forward(self, pRoot) -> None: ...
    def Properties_RotateCount(self, pRoot) -> None: ...
    def Properties_UseRotateDirection(self, pRoot) -> None: ...
    def Properties_Radius(self, pRoot) -> None: ...


    def ApplyProperties(self, pItem) -> None: ...


    # 대화 상자 데이터입니다.
    class AnonymousEnum378(IntEnum):
        IDD = IDD_CREATE_SPLINE_PATH

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def OnItemChanged(self, pNotifyStruct, plResult) -> "afx_msg void": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnTimer(self, nIDEvent) -> "afx_msg void": ...
