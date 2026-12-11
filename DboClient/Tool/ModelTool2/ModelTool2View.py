# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/ModelTool2View.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/ModelTool2View.cpp` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ModelTool2View.cpp : implementation of the CModelTool2View class
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool2 import *  # noqa: F403 (it is fine)

from ModelTool2Doc import *  # noqa: F403 (it is fine)
from ModelTool2View import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CModelTool2View

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def ON_WM_SIZE():
            def END_MESSAGE_MAP():

                # CModelTool2View construction/destruction

                def __init__(self):
                    pass  # TODO(snake): port the rest of this
                    # TODO: add construction code here


def __del__(self):
    pass  # TODO(snake): port the rest of this

def PreCreateWindow(self, cs) -> "BOOL":
    # TODO: Modify the Window class or styles here by modifying
    #  the CREATESTRUCT cs

    return CView.PreCreateWindow(cs)

# CModelTool2View drawing

def OnDraw(self, pDC) -> None:
    pDoc = GetDocument()
    ASSERT_VALID(pDoc)
    if not pDoc:
        return

    # TODO: add draw code for native data here


# CModelTool2View diagnostics

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CView.AssertValid()

def Dump(self, dc) -> None:
    CView.Dump(dc)

def GetDocument(self) -> "CModelTool2Doc":  # non-debug version is inline
    ASSERT(m_pDocument.IsKindOf(RUNTIME_CLASS(CModelTool2Doc)))
    return m_pDocument
# #endif //_DEBUG


# CModelTool2View message handlers

def PreTranslateMessage(self, pMsg) -> "BOOL":

    theApp.m_ModelToolApplication.WndProc(pMsg.hwnd, pMsg.message, pMsg.wParam, pMsg.lParam)
    return CView.PreTranslateMessage(pMsg)

def OnSize(self, nType, cx, cy) -> None:
    CView.OnSize(nType, cx, cy)

    theApp.m_ModelToolApplication.Resize(cx, cy, True)
