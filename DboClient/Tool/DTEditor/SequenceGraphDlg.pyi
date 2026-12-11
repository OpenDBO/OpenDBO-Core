# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/SequenceGraphDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/SequenceGraphDlg.h` (151 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)
import list  # surely this is on PyPI

SSplineProp = object  # forward declaration (python: "what is a forward declaration")
CNtlDTProp = object  # forward declaration (python: "what is a forward declaration")
CNtlDTSpline = object  # forward declaration (python: "what is a forward declaration")

# CSequenceGraphDlg 대화 상자입니다.

@dataclass  # was a struct
class _SSeqCtrlInfo:
    self.pt: "CPoint" = None
    self.rt: "CRect" = None
    self.nIdx: "int" = None


class CSequenceGraphDlg(CDialog):
    class CSequenceEditView(CStatic):
        # private:  (we are all consenting adults here)

        self.m_ptScrollOffset: "CPoint" = None

        self.m_pPrevCtrlSel: "SSeqCtrlInfo" = None
        self.m_pNextCtrlSel: "SSeqCtrlInfo" = None
        self.m_pCurrCtrlSel: "SSeqCtrlInfo" = None

        ListSeqCtrl = list
        self.m_listSeqCtrl: "ListSeqCtrl" = None

        self.m_penGrid: "CPen" = None
        self.m_penBlockGrid: "CPen" = None
        self.m_penPropPoint: "CPen" = None

        def CalcSeqCtrl(self) -> None: ...
        def DeleteSeqCtrl(self) -> None: ...
        def PrevSeqCtrl(self, pCtrlInfo) -> "SSeqCtrlInfo": ...
        def NextSeqCtrl(self, pCtrlInfo) -> "SSeqCtrlInfo": ...
        def GetSeqPosition(self, nIdx, fTime) -> "CPoint": ...

        def GetRulerGrid(self) -> "int": ...
        def GetRulerTime(self) -> "float": ...

        def OnGridPaint(self, dc) -> None: ...
        def OnProPointPaint(self, dc) -> None: ...

        # public:  (we are all consenting adults here)

        def GetSeqCtrl(self, pt) -> "SSeqCtrlInfo": ...
        def GetSeqTime(self, pt) -> "float": ...
        def GetSeqTime(self, pCtrlInfo) -> "float": ...
        def GetPrevSeqCtrl(self) -> "SSeqCtrlInfo":
            return m_pPrevCtrlSel
        def GetCurrSeqCtrl(self) -> "SSeqCtrlInfo":
            return m_pCurrCtrlSel
        def GetNextSeqCtrl(self) -> "SSeqCtrlInfo":
            return m_pNextCtrlSel
        def GetScrollPosition(self) -> "CPoint":
            return m_ptScrollOffset

        def OnSelPropPoint(self, point) -> "SSeqCtrlInfo": ...
        def OnSelPropPointClear(self) -> None: ...
        def OnScrollPositionClear(self) -> None: ...

        def OnPaneMove(self, nDeltaX, nDeltaY) -> None: ...
        def OnPropPointMove(self, point, pDTSpilne) -> None: ...

        def OnProPointUpdate(self) -> None: ...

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

    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum7766(IntEnum):
        IDD = IDD_SEQUENCE_GRAPH

    # protected:  (we are all consenting adults here)

    self.m_nRulerSize: "int" = None
    self.m_fRulderTime: "float" = None
    self.m_nCurrGridX: "int" = None
    self.m_nCurrGridY: "int" = None

    self.m_bSelPoint: "BOOL" = None
    self.m_bWndZoomInOut: "BOOL" = None
    self.m_bPanMove: "BOOL" = None

    self.m_ptOldPane: "CPoint" = None
    self.m_ptOldWndZoomInOut: "CPoint" = None
    self.m_rtWndZoomInOut: "CRect" = None

    self.m_penRuler: "CPen" = None

    self.m_rtSeqEdit: "CRect" = None
    self.m_SeqEditView: "CSequenceEditView" = None

    def CalcSeqEditView(self) -> None: ...
    def GetLocalEditView(self, point) -> "CPoint": ...

    def DrawAxis(self, dc) -> None: ...

    # public:  (we are all consenting adults here)

    self.m_pDTSpilne: "CNtlDTSpline" = None
    self.m_pSplineProp: "SSplineProp" = None

    def ActiveSplineProp(self, pDTProp, pPropData) -> None: ...
    def DeActiveSplineProp(self) -> None: ...
    def DeleteSplineProp(self, pDTProp) -> None: ...
    def RebuildProp(self) -> None: ...

    def ChangeControlPointTime(self) -> None: ...

    # protected:  (we are all consenting adults here)

    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    self.m_ctrlTimeInfo: "CStatic" = None
    def OnInitDialog(self) -> "BOOL": ...
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnShowWindow(self, bShow, nStatus) -> "afx_msg void": ...
    def OnPaint(self) -> "afx_msg void": ...
    def OnDestroy(self) -> "afx_msg void": ...
    def OnBnClickedSequenceGraphCenter(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    def OnRButtonDown(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnRButtonUp(self, nFlags, point) -> "afx_msg void": ...
