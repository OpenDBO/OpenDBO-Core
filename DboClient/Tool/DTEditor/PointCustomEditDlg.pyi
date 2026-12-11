# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/PointCustomEditDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/PointCustomEditDlg.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from CustomItems import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)

# CPointCustomEditDlg 대화 상자입니다.

class CPointCustomEditDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    self.m_nCurveNum: "INT" = None
    self.m_nSelIdx: "INT" = None
    self.m_rtCurveArea: "CRect" = None

    def GetCurveRect(self, nIdx) -> "CRect": ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum8643(IntEnum):
        IDD = IDD_POINTCUSTOMEDIT

    # public:  (we are all consenting adults here)

    def InData(self) -> None: ...
    def OutData(self) -> None: ...

    def OnPropUpdate(self) -> None: ...
    def OnPropSelectUpdate(self, nSx, nEx) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnAttributeNotify(self, wParam, lParam) -> "afx_msg LRESULT": ...
    # public:  (we are all consenting adults here)
    def OnPaint(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnDestroy(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    self.m_btnLoop: "CButton" = None
    # public:  (we are all consenting adults here)
    self.m_editFileName: "CEdit" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedCusveSoundLoop(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnEnChangeCusveSoundFilename(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedCusveSoundClear(self) -> "afx_msg void": ...
