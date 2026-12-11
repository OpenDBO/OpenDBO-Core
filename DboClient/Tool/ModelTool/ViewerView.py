# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/ViewerView.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool/ViewerView.cpp` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ViewerView.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool import *  # noqa: F403 (it is fine)
from ViewerView import *  # noqa: F403 (it is fine)
from BottomToolView import *  # noqa: F403 (it is fine)

# CViewerView

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():


        # CViewerView drawing

        def OnDraw(self, pDC) -> None:
            pDoc = GetDocument()
            # TODO: add draw code here


# CViewerView diagnostics

# #ifdef _DEBUG  (preprocessor? i barely know her)
def AssertValid(self) -> None:
    CView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CView.Dump(dc)
# #endif
# #endif //_DEBUG


# CViewerView message handlers

def PreTranslateMessage(self, pMsg) -> "BOOL":
    # TODO: Add your specialized code here and/or call the base class
    theApp.m_ModelToolApplication.WndProc(pMsg.hwnd, pMsg.message, pMsg.wParam, pMsg.lParam)
    CBottomToolView.GetInstance().PreTranslateMessage(pMsg)
    return CView.PreTranslateMessage(pMsg)
