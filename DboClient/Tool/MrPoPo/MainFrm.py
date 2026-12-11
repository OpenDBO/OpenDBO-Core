# -*- coding: utf-8 -*-
"""
DboClient/Tool/MrPoPo/MainFrm.py

Python module, lovingly hand-ported from `DboClient/Tool/MrPoPo/MainFrm.cpp` (109 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MainFrm.cpp : implementation of the CMainFrame class
#

from stdafx import *  # noqa: F403 (it is fine)
from MrPoPo import *  # noqa: F403 (it is fine)

from MainFrm import *  # noqa: F403 (it is fine)
from MrPoPoDoc import *  # noqa: F403 (it is fine)
from MrPoPoView import *  # noqa: F403 (it is fine)
from MPPLogView import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif

# height of the log view under the pane tabs
LOGVIEW_HEIGHT = 150


# CMainFrame

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def ON_WM_CREATE():
            def END_MESSAGE_MAP():

                static UINT indicators[] =
    ID_SEPARATOR,  # status line indicator
    ID_INDICATOR_CAPS,
    ID_INDICATOR_NUM,
    ID_INDICATOR_SCRL,


# CMainFrame construction/destruction

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnCreate(self, lpCreateStruct) -> "int":
    if CFrameWnd.OnCreate(lpCreateStruct) == -1:
        return -1

    if not m_wndStatusBar.Create(self) or not m_wndStatusBar.SetIndicators(indicators, len(indicators)/len(UINT)):
        TRACE0("Failed to create status bar\n")
        return -1  # fail to create

    return 0

def OnCreateClient(self, lpcs, pContext) -> "BOOL":
    if not m_wndSplitter.CreateStatic(self, 2, 1):
        return False

    nPaneHeight = max(lpcs.cy - LOGVIEW_HEIGHT, LOGVIEW_HEIGHT)

    if not m_wndSplitter.CreateView(0, 0, RUNTIME_CLASS(CMrPoPoView), CSize(0, nPaneHeight), pContext) or not m_wndSplitter.CreateView(1, 0, RUNTIME_CLASS(CMPPLogView), CSize(0, LOGVIEW_HEIGHT), pContext):
        m_wndSplitter.DestroyWindow()
        return False

    SetActiveView(m_wndSplitter.GetPane(0, 0))
    return True

def PreCreateWindow(self, cs) -> "BOOL":
    if not CFrameWnd.PreCreateWindow(cs):
        return False

    cs.style |= WS_CLIPCHILDREN|WS_CLIPSIBLINGS

    # the title is just the app name, no document name
    cs.style &= ~FWS_ADDTOTITLE
    return True


# CMainFrame diagnostics

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CFrameWnd.AssertValid()

def Dump(self, dc) -> None:
    CFrameWnd.Dump(dc)

# #endif //_DEBUG
