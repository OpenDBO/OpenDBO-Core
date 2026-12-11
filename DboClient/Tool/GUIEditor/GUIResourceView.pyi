# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/GUIResourceView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/GUIResourceView.h` (84 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# GUIResourceView.h : iCGUIResourceView 클래스의 인터페이스
#

# pragma once: Python only imports a module once, so this is now a feature

from CDevILMFCMemDC import *  # noqa: F403 (it is fine)
from KMSelectBox import *  # noqa: F403 (it is fine)
from CoordManager import *  # noqa: F403 (it is fine)

CGUIEditorDoc = object  # forward declaration (python: "what is a forward declaration")

class CGUIResourceView(CScrollView):
    # protected:  (we are all consenting adults here)  # serialization에서만 만들어집니다.
    def __init__(self): ...
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # 특성
        # public:  (we are all consenting adults here)
    def GetDocument(self) -> "CGUIEditorDoc": ...

    # 작업
    # public:  (we are all consenting adults here)
    #void SSetClientSizeFromImage();

    # 재정의
    # public:  (we are all consenting adults here)
    def OnDraw(self, pDC) -> None: ...  # 이 뷰를 그리기 위해 재정의되었습니다.
    def PreCreateWindow(self, cs) -> "BOOL": ...
    # protected:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...  # 생성 후 처음 호출되었습니다.

    # 구현
    # public:  (we are all consenting adults here)
    def __del__(self): ...
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif

    def LoadImage(self, strFullPath, strFileName) -> "BOOL": ...
    def SetSelectBox(self, rcRect) -> None: ...  # 선택 박스 옮김.
    def ResizeBuffer(self) -> None: ...
    def UpdateRectInfo(self) -> None: ...
    def UpdateRsrInfo(self, strFilename) -> None: ...
    def GetSelectRect(self) -> "CRect":
        return m_selectBox.GetCurRect()
    def ShowSelected(self) -> None: ...

    # Variables
    # protected:  (we are all consenting adults here)
    self.m_selectBox: "CKMSelectBox" = None  # RectTracker.
    self.m_dcBuffer: "CKMMemDC" = None  # 더블버퍼링.
    self.m_CoordMgr: "CCoordManager" = None  # 좌표관리.

    self.m_ptRBtnDown: "CPoint" = None  # RButtonDown시 좌표.

    self.m_bInitialized: "BOOL" = None

    # 메시지 맵 함수를 생성했습니다.
    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnMouseWheel(self, nFlags, zDelta, pt) -> "afx_msg BOOL": ...
    def OnTimer(self, nIDEvent) -> "afx_msg void": ...
    def OnRButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnRButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnDestroy(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnKeyDown(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...

# #ifndef _DEBUG  // GUIResourceView.cpp의 디버그 버전
def GetDocument(self) -> "CGUIEditorDoc":
    pass  # TODO(snake): port the rest of this
# #endif

g_pResourceView: "CGUIResourceView" = None
