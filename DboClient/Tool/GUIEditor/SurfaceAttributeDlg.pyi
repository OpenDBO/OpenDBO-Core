# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/SurfaceAttributeDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/SurfaceAttributeDlg.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from Control.PropTree import *  # noqa: F403 (it is fine)
from GUIEditorDoc import *  # noqa: F403 (it is fine)

# CSurfaceAttributeDlg 대화 상자입니다.

class CSurfaceAttributeDlg(CDialog):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum1064(IntEnum):
        IDD = IDD_SURFACEATTRIBUTEDLG

    class PROPERTY_ID(IntEnum):
        PROPERTY_NONE = 0

        PROPERTY_GROUP = auto()
        PROPERTY_SURFACENAME = auto()
        PROPERTY_RESOURCEFILE = auto()
        PROPERTY_RESOURCENAME = auto()

        PROPERTY_GROUP_COORD = auto()
        PROPERTY_X = auto()
        PROPERTY_Y = auto()
        PROPERTY_WIDTH = auto()
        PROPERTY_HEIGHT = auto()

        PROPERTY_GROUP_COLOR = auto()
        PROPERTY_R = auto()
        PROPERTY_G = auto()
        PROPERTY_B = auto()
        PROPERTY_A = auto()

        PROPERTY_GROUP_UV = auto()
        PROPERTY_UV_LEFT = auto()
        PROPERTY_UV_TOP = auto()
        PROPERTY_UV_RIGHT = auto()
        PROPERTY_UV_BOTTOM = auto()

        PROPERTY_HANDLE = auto()
        PROPERTY_BLEND = auto()

    # public:  (we are all consenting adults here)
    def SetName(self, strName) -> None: ...
    def SetUV(self, uv) -> None: ...
    def SetRect(self, rect) -> None: ...
    def SetResourceInfo(self, strResourcename, strResourceFilename) -> None: ...
    def FillSurfaceProperty(self, pSurfaceData) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_PropertyTree: "CPropTree" = None
    self.m_bInitialized: "BOOL" = None

    # protected:  (we are all consenting adults here)
    # Internal Function
    def InitProperty(self) -> None: ...  # 항목 설정.

    def AddCaptionToList(self) -> None: ...  # List 표기
    def AddData(self) -> None: ...  # Data를 List에 추가.
    def InputData(self, pSurfaceData, bFix=False) -> "BOOL": ...  # Data 입력
    def InputCheck(self, pSurfaceData, bFix=False) -> "BOOL": ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnBnClickedAddSurfacelist(self) -> "afx_msg void": ...
    def OnBnClickedFixSurfacelist(self) -> "afx_msg void": ...
