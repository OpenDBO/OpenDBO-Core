# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusFrame.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/VenusFrame.h` (126 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# VenusFrame.h : CVenusFrame 클래스의 인터페이스
#


# pragma once: Python only imports a module once, so this is now a feature

from NtlDebug import *  # noqa: F403 (it is fine)

from SizingTabCtrlBar import *  # noqa: F403 (it is fine)

from VenusConfig import *  # noqa: F403 (it is fine)
from EditDialog import *  # noqa: F403 (it is fine)

from VenusPlayerEventManager import *  # noqa: F403 (it is fine)

from TrueColorToolBar import *  # noqa: F403 (it is fine)

TOOLBAR_DRAW_BUTTON_WIDTH = 24

class CVenusFrame(CFrameWnd):

    # protected:  (we are all consenting adults here)  # serialization에서만 만들어집니다.
    def __init__(self): ...
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # 특성
        # public:  (we are all consenting adults here)
    self.m_wndEditLayer: "CSizingTabCtrlBar" = None

    self.m_wndStatusReBar: "CReBar" = None

    self.m_ToolBar: "CTrueColorToolBar" = None

    # 작업
    # public:  (we are all consenting adults here)
    def InitializeEditLayer(self) -> None: ...
    def InitializeStatusbar(self) -> "BOOL": ...
    def InitializeToolbar(self) -> "BOOL": ...

    # 재정의
    # public:  (we are all consenting adults here)
    def PreCreateWindow(self, cs) -> "BOOL": ...

    # 구현
    # public:  (we are all consenting adults here)
    def __del__(self): ...
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)  # 컨트롤 모음이 포함된 멤버입니다.
    self.m_wndStatusBar: "CStatusBar" = None

    # 메시지 맵 함수를 생성했습니다.
    # protected:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def ActivateFrame(self, nCmdShow=-1) -> None: ...
    def OnClose(self) -> "afx_msg void": ...
    def OnViewEffectList(self) -> "afx_msg void": ...
    def OnUpdateViewEffectList(self, pCmdUI) -> "afx_msg void": ...
    #	afx_msg void OnFileNew();
    #	afx_msg void OnFileOpen();
    #	afx_msg void OnFileSave();
    #	afx_msg void OnFileSaveAs();
    def OnViewOption(self) -> "afx_msg void": ...
    def OnEditModeMove(self) -> "afx_msg void": ...
    def OnEditModeRotate(self) -> "afx_msg void": ...
    def OnEditModeScale(self) -> "afx_msg void": ...
    def OnUpdateEditModeMove(self, pCmdUI) -> "afx_msg void": ...
    def OnUpdateEditModeRotate(self, pCmdUI) -> "afx_msg void": ...
    def OnUpdateEditModeScale(self, pCmdUI) -> "afx_msg void": ...
    def OnViewEditDialog(self) -> "afx_msg void": ...
    def OnFileEffectNew(self) -> "afx_msg void": ...
    def OnFileEffectOpen(self) -> "afx_msg void": ...
    def OnFileEffectSave(self) -> "afx_msg void": ...
    def OnFileEffectSaveAs(self) -> "afx_msg void": ...
    def OnViewUpdateNews(self) -> "afx_msg void": ...
    def OnUpdateViewUpdateNews(self, pCmdUI) -> "afx_msg void": ...
    def OnViewLight(self) -> "afx_msg void": ...
    def OnFileEffectMerge(self) -> "afx_msg void": ...
    def OnViewPostEffect(self) -> "afx_msg void": ...
    def OnViewBlurfilter(self) -> "afx_msg void": ...
    def OnUpdateViewBlurfilter(self, pCmdUI) -> "afx_msg void": ...
    def OnViewFramefix(self) -> "afx_msg void": ...
    def OnUpdateViewFramefix(self, pCmdUI) -> "afx_msg void": ...
    def OnViewBoundingSphere(self) -> "afx_msg void": ...
    def OnUpdateViewBoundingSphere(self, pCmdUI) -> "afx_msg void": ...
    def OnToolGenarateBoundingSphereAll(self) -> "afx_msg void": ...


def gGetEditLayer(index) -> "CView":
    NTL_ASSERTE(index < EDIT_LAYER_MAX_COUNT)

    pMainfrm = AfxGetMainWnd()
    NTL_ASSERTE(pMainfrm)

    pView = pMainfrm.m_wndEditLayer.GetView(index)
    NTL_ASSERTE(pView)

    return pView

def gSetEditLayer(layer) -> None:
    nOldLayer = CVenusConfig.GetInstance().m_nCurrentLayer
    CVenusConfig.GetInstance().m_nCurrentLayer = layer

    if nOldLayer == EDIT_LAYER_PATH or layer == EDIT_LAYER_PATH:
        CEditDialog.GetInstance().Reset()
    if nOldLayer == EDIT_LAYER_EVENT and layer != EDIT_LAYER_EVENT:
        CVenusPlayerEventManager.GetInstance().DeleteEffectEntity()
