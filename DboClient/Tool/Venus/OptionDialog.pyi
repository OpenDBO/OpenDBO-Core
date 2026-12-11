# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/OptionDialog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/OptionDialog.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)


# COptionDialog 대화 상자입니다.

from Resource import *  # noqa: F403 (it is fine)

from MacSliderCtrl import *  # noqa: F403 (it is fine)
from ColorButton import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)

class COptionDialog(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    def GetInstance(self) -> "COptionDialog": ...


    def BuildGridWidth(self) -> None: ...
    def BuildGridCount(self) -> None: ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum3404(IntEnum):
        IDD = IDD_OPTION

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    self.m_GridWidthSlider: "CMacSliderCtrl" = None
    self.m_GridCountSlider: "CMacSliderCtrl" = None
    def OnHScroll(self, nSBCode, nPos, pScrollBar) -> "afx_msg void": ...
    self.m_fObjectMoveSpeed: "float" = None
    self.m_fObjectRotateSpeed: "float" = None
    self.m_fObjectScaleSpeed: "float" = None
    self.m_ObjectMoveSpeedSlider: "CMacSliderCtrl" = None
    self.m_ObjectRotateSpeedSlider: "CMacSliderCtrl" = None
    self.m_ObjectScaleSpeedSlider: "CMacSliderCtrl" = None
    self.m_CameraMoveSpeedSlider: "CMacSliderCtrl" = None
    self.m_CameraRotateSpeedSlider: "CMacSliderCtrl" = None
    self.m_CameraWheelSpeedSlider: "CMacSliderCtrl" = None
    self.m_fCameraMoveSpeed: "float" = None
    self.m_fCameraRotateSpeed: "float" = None
    self.m_fCameraWheelSpeed: "float" = None
    self.m_BackGroundButton: "CColorButton" = None
    def OnBnClickedBackground(self) -> "afx_msg void": ...
    self.m_strGridWidth: "CString" = None
    self.m_strGridCount: "CString" = None
