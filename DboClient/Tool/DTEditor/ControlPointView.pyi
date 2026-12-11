# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/ControlPointView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/ControlPointView.h` (109 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from afxwin import *  # noqa: F403 (it is fine)
from afxcmn import *  # noqa: F403 (it is fine)

from resource import *  # noqa: F403 (it is fine)
# CControlPointView 폼 뷰입니다.

CPointEditDlg = object  # forward declaration (python: "what is a forward declaration")
CPointAttrDlg = object  # forward declaration (python: "what is a forward declaration")

SSplineProp = object  # forward declaration (python: "what is a forward declaration")
CNtlDTProp = object  # forward declaration (python: "what is a forward declaration")
CNtlDTSpline = object  # forward declaration (python: "what is a forward declaration")

class CControlPointView(CFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)

    def __init__(self): ...  # 동적 만들기에 사용되는 protected 생성자입니다.
    def __del__(self): ...

    self.m_nRulerScaleNum: "int" = None
    self.m_nRulerSelNum: "int" = None
    self.m_nSelSx: "int" = None
    self.m_nSelEx: "int" = None

    self.m_bLBtnDown: "BOOL" = None
    self.m_bCaptureMouse: "BOOL" = None

    self.m_rtPointRuler: "CRect" = None
    self.m_rtSeqMark: "CRect" = None
    self.m_rtPointRulerSel: "CRect" = None

    self.m_penShadow: "CPen" = None
    self.m_penRulerNumber: "CPen" = None
    self.m_penRulerSel: "CPen" = None

    self.m_hbm: "HBITMAP" = None
    self.m_hbmMask: "HBITMAP" = None
    self.m_bmSize: "CSize" = None  # size of item in pixels

    # protected:  (we are all consenting adults here)

    def LoadSequencdBitmap(self) -> None: ...

    def DrawFace(self, dc) -> None: ...
    def DrawSel(self, dc) -> None: ...
    def DrawSequenceMark(self, dc) -> None: ...
    def DrawSequenceMark(self, dc, nPointIdx) -> None: ...

    def GetSequenceMarkNum(self) -> "int": ...
    def GetRulerSequenceMarkPosition(self, nPointIdx) -> "CPoint": ...

    # public:  (we are all consenting adults here)

    def SetSelectPointStart(self, nSx) -> None: ...
    def SetSelectPointEnd(self, nEx) -> None: ...
    def SetSelectPoint(self, nSx, nEx) -> None: ...

    def PossibleControlPointTime(self) -> "BOOL": ...
    def ChangeControlPointTime(self) -> None: ...
    def PointClick(self, nSx, nEx) -> None: ...

    # public:  (we are all consenting adults here)

    self.m_pEditDlg: "CPointEditDlg" = None
    self.m_pAttrtDlg: "CPointAttrDlg" = None

    self.m_pDTSpilne: "CNtlDTSpline" = None
    self.m_pSplineProp: "SSplineProp" = None

    def ActiveSplineProp(self, pDTProp, pPropData) -> None: ...
    def DeActiveSplineProp(self) -> None: ...
    def DeleteSplineProp(self, pDTProp) -> None: ...
    def RebuildProp(self) -> None: ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum4141(IntEnum):
        IDD = IDD_CONTROL_POINT
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)

    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnPaint(self) -> "afx_msg void": ...
    def OnDestroy(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnKeyDown(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnKeyUp(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
