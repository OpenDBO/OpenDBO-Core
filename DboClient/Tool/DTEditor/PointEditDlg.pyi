# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/PointEditDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/PointEditDlg.h` (177 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CPointEditDlg 대화 상자입니다.


class CPointEditDlg(CDialog):
    class CPointEditView(CStatic):
        # public:  (we are all consenting adults here)

        @dataclass  # was a struct
        class SPropPointInfo:
            self.nIndex: "int" = None
            self.bSelect: "BOOL" = None
            self.pt: "CPoint" = None

        ListPropPoint = list

        # private:  (we are all consenting adults here)

        self.m_bActive: "BOOL" = None
        self.m_nViewType: "int" = None
        self.m_fScale: "float" = None
        self.m_nGridXNum: "int" = None
        self.m_nGridYNum: "int" = None
        self.m_nGridRulerIndex: "int" = None
        self.m_nGridRulerSize: "int" = None

        self.m_nGridScrollOffsetX: "int" = None
        self.m_nGridScrollOffsetY: "int" = None
        self.m_fCameraCenterX: "float" = None
        self.m_fCameraCenterY: "float" = None

        self.m_rtBackground: "CRect" = None
        self.m_ptGridCenter: "CPoint" = None
        self.m_strViewName: "CString" = None

        self.m_nFocusPropPoint: "int" = None
        self.m_ptFocusPropPoint: "CPoint" = None
        self.m_rtSelectCursor: "CRect" = None
        self.m_listPropPoint: "ListPropPoint" = None

        self.m_penCenter: "CPen" = None
        self.m_penBlock: "CPen" = None
        self.m_penElement: "CPen" = None
        self.m_penPropPoint: "CPen" = None

        def CalcBackgourndSize(self) -> None: ...
        def CalcGridNum(self) -> None: ...
        def CaleScale(self) -> "RwReal": ...
        def CalePropPoint(self) -> None: ...
        def CalcPropPointOne(self, iIdx) -> "CPoint": ...

        def OnBackgroundPaint(self, dc) -> None: ...
        def OnGridPaint(self, dc) -> None: ...
        def OnNumberPaint(self, dc) -> None: ...
        def OnPropPointPaint(self, dc) -> None: ...
        def OnFocusPropPointPaint(self, dc) -> None: ...
        def OnSelectCursorPaint(self, dc) -> None: ...

        # public:  (we are all consenting adults here)

        def IncScale(self) -> None: ...
        def DecScale(self) -> None: ...
        def GetScale(self) -> "float": ...

        def OnPaneMove(self, nDeltaX, nDeltaY) -> None: ...
        def OnPaneCenter(self) -> None: ...
        def OnPaneSerachPoint(self, nIdx) -> None: ...
        def OnFocusPropPoint(self, point) -> None: ...
        def OnSelectPoint(self, rt, listSelPoint) -> None: ...
        def OnSelectPoint(self, nSx, nEx) -> None: ...
        def OnSelectPointClear(self) -> None: ...
        def OnSelectCursor(self, rt) -> None: ...
        def OnSelectCursorClear(self) -> None: ...

        def OnPropPointMove(self, nDeltaX, nDeltaY) -> None: ...
        def OnRecalcPropPoint(self) -> None: ...

        def SetViewType(self, nType) -> None: ...
        def SetViewName(self, pViewName) -> None: ...
        def SetActive(self, bActive) -> None: ...

        # public:  (we are all consenting adults here)
        def DECLARE_MESSAGE_MAP(self):
            pass  # TODO(snake): port the rest of this
            # public:  (we are all consenting adults here)
        def OnPaint(self) -> "afx_msg void": ...
        # public:  (we are all consenting adults here)
        def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
        # public:  (we are all consenting adults here)
        def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
        # public:  (we are all consenting adults here)
        def OnDestroy(self) -> "afx_msg void": ...
        # public:  (we are all consenting adults here)
        def OnMouseWheel(self, nFlags, zDelta, pt) -> "afx_msg BOOL": ...

    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    self.m_bQuaterView: "BOOL" = None
    self.m_nActiveView: "int" = None

    self.m_rtFullView: "CRect" = None
    self.m_rtView = [None] * 4  # was CRect[4]
    self.m_EditView = [None] * 4  # was CPointEditView[4]

    self.m_bPaneActive: "BOOL" = None
    self.m_ptOldPane: "CPoint" = None

    self.m_bSelectActive: "BOOL" = None
    self.m_ptSelectPoint: "CPoint" = None

    self.m_bPointMove: "BOOL" = None
    self.m_ptOldPointMove: "CPoint" = None

    self.m_bWndZoomInOut: "BOOL" = None
    self.m_ptOldWndZoomInOut: "CPoint" = None
    self.m_rtWndZoomInOut: "CRect" = None

    def CalcViewSize(self) -> None: ...
    def CalcSelectDrag(self, point) -> "CRect": ...
    def SelectView(self, point) -> "int": ...
    def VisibleScale(self, fScale) -> None: ...
    def VisibleWorldCenter(self, f1, f2) -> None: ...

    def CalcControlPosition(self, nCx, nCy) -> None: ...

    # public:  (we are all consenting adults here)

    def OnPropUpdate(self) -> None: ...
    def OnPropSelectUpdate(self, nSx, nEx) -> None: ...


    # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum7918(IntEnum):
        IDD = IDD_POINTEDIT

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnLButtonDblClk(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnMouseWheel(self, nFlags, zDelta, pt) -> "afx_msg BOOL": ...
    # public:  (we are all consenting adults here)
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnRButtonDown(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnRButtonUp(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedPointeditCenterMove(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnShowWindow(self, bShow, nStatus) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnPaint(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedPointeditSearchMove(self) -> "afx_msg void": ...
