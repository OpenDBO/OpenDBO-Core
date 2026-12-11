# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/DTEditorView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/DTEditorView.h` (144 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# DTEditorView.h : interface of the CDTEditorView class
#


# pragma once: Python only imports a module once, so this is now a feature

from NtlSLDef import *  # noqa: F403 (it is fine)

NTL_ZOOM_INOUT_SENSITIVITY = 0.03
NTL_MOUSE_SENSITIVITY_SCALE = 0.5
NTL_HEADING_UPDATE_TIME = 1.0

class ECameraRotateFlag(IntEnum):
    CAMERA_ROTATE_FLAG_NONE = auto()
    CAMERA_ROTATE_FLAG_ADJUST = auto()
    CAMERA_ROTATE_FLAG_ACCORD = auto()

class CDTEditorView(CView):
    # protected:  (we are all consenting adults here)  # create from serialization only
    def __init__(self): ...
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Attributes
        # public:  (we are all consenting adults here)
    def GetDocument(self) -> "CDTEditorDoc": ...

    # Operations
    # private:  (we are all consenting adults here)

    def ViewerModeMouseLBtnDown(self, point) -> None: ...

    def ViewerModeMouseLBtnUp(self, nFlags, point) -> None: ...
    def SplineModeMouseLBtnUp(self, point) -> None: ...

    def ViewerModeMouseRBtnDown(self, point) -> None: ...

    def ViewerModeMouseRBtnUp(self, point) -> None: ...
    def SplineModeMouseRBtnUp(self, point) -> None: ...

    def ViewerModeMouseMove(self, nFlags, point) -> None: ...
    def SplineModeMouseMove(self, nFlags, point) -> None: ...

    def ViewerModeMouseMoveLBtn(self, point) -> None: ...
    def ViewerModeMouseMoveRBtn(self, point) -> None: ...
    def ViewerModeMouseMoveNotBtn(self, point) -> None: ...


    def Picking(self, point) -> None: ...

    def GetFocusControlPointIndex(self, point, fDistance) -> "int": ...

    def CalcCameraRotateSensitivity(self, iPosX, iPosY, iMouseDeltaX, iMouseDeltaY) -> None: ...
    def CalcCameraRotateToCharBack(self) -> None: ...
    def UpdateCameraRotateToCharBack(self, fElapsed) -> None: ...
    def CreateMoveMark(self, pPos) -> None: ...
    def DeleteMoveMark(self) -> None: ...
    def UpdateMoveMark(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)



    self.m_fMoveMarkTime: "RwReal" = None
    self.m_pMoveMark: "CNtlPLEntity" = None

    self.m_ptPrev: "CPoint" = None

    self.m_dwLBtnDownTime: "DWORD" = None
    self.m_dwRBtnDownTime: "DWORD" = None

    self.m_eRotFlag: "ECameraRotateFlag" = None

    self.m_bLButtonMoveFlag: "RwBool" = None
    self.m_iOldLButtonMouseX: "RwInt32" = None
    self.m_iOldLButtonMouseY: "RwInt32" = None

    self.m_bRButtonMoveFlag: "RwBool" = None
    self.m_iOldRButtonMouseX: "RwInt32" = None
    self.m_iOldRButtonMouseY: "RwInt32" = None

    self.m_bChangeHeadingFlag: "RwBool" = None

    self.m_iMouseX: "RwInt32" = None
    self.m_iMouseY: "RwInt32" = None

    # public:  (we are all consenting adults here)


    def Update(self, fElapsed) -> None: ...

    # Overrides
    # public:  (we are all consenting adults here)
    def OnDraw(self, pDC) -> None: ...  # overridden to draw this view
    def PreCreateWindow(self, cs) -> "BOOL": ...
    # protected:  (we are all consenting adults here)
    def OnPreparePrinting(self, pInfo) -> "BOOL": ...
    def OnBeginPrinting(self, pDC, pInfo) -> None: ...
    def OnEndPrinting(self, pDC, pInfo) -> None: ...

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnMouseWheel(self, nFlags, zDelta, pt) -> "afx_msg BOOL": ...
    # public:  (we are all consenting adults here)
    def OnLButtonDblClk(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnMButtonUp(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnRButtonUp(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnRButtonDown(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnKeyDown(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnKeyUp(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...

# #ifndef _DEBUG  // debug version in DTEditorView.cpp
def GetDocument(self) -> "CDTEditorDoc":
    pass  # TODO(snake): port the rest of this
# #endif
