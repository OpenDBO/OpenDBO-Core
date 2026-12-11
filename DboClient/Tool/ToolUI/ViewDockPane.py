# -*- coding: utf-8 -*-
"""
DboClient/Tool/ToolUI/ViewDockPane.py

Python module, lovingly hand-ported from `DboClient/Tool/ToolUI/ViewDockPane.cpp` (85 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ViewDockPane import *  # noqa: F403 (it is fine)

from UITheme import *  # noqa: F403 (it is fine)

# child id of the view, not AFX_IDW_PANE_FIRST so the frame never takes it for its own view
IDC_DOCK_PANE_VIEW = 100

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def ON_WM_CREATE():
            def ON_WM_SIZE():
                def ON_WM_SHOWWINDOW():
                    def END_MESSAGE_MAP():

                        def __init__(self):
                            super().__init__()  # was a C++ initializer list: m_pFrame(NULL)
                            def m_pViewClass(arg0) -> ",":
                                def m_pView(arg0) -> ",":
                                    pass  # TODO(snake): port the rest of this

def Create(self, pFrame, nID, pViewClass, size, dwAlign) -> "BOOL":
    m_pFrame = pFrame
    m_pViewClass = pViewClass

    strCaption: "CString" = None
    strCaption.LoadString(nID)

    dwPaneStyle = AFX_CBRS_FLOAT | AFX_CBRS_CLOSE | AFX_CBRS_RESIZE | AFX_CBRS_AUTOHIDE

    return CDockablePane.Create(strCaption, pFrame, CRect(CPoint(0, 0), size), True, nID, WS_CHILD | WS_VISIBLE | WS_CLIPSIBLINGS | WS_CLIPCHILDREN | dwAlign | CBRS_FLOAT_MULTI, AFX_CBRS_REGULAR_TABS, dwPaneStyle)

def OnCreate(self, lpCreateStruct) -> "int":
    if CDockablePane.OnCreate(lpCreateStruct) == -1:
        return -1

    m_pView = DYNAMIC_DOWNCAST(CView, m_pViewClass.CreateObject())
    if m_pView == None:
        return -1

    # no document: the panes keep their state themselves
    context: "CCreateContext" = None
    context.m_pCurrentFrame = m_pFrame

    dwStyle = WS_CHILD
    if GetStyle() & WS_VISIBLE:
        dwStyle |= WS_VISIBLE

    # WM_INITIALUPDATE comes from the frame, it sends it to all its descendants once it is created
    if not m_pView.Create(None, None, dwStyle, CRect(0, 0, 0, 0), self, IDC_DOCK_PANE_VIEW, context):
        # a view deletes itself when its window goes
        m_pView = None
        return -1

    # the controls of the dialog template take the look now, the ones made at the initial update when the frame is done
    UITheme.ApplyToWindow(m_pView.GetSafeHwnd())

    return 0

def OnSize(self, nType, cx, cy) -> None:
    CDockablePane.OnSize(nType, cx, cy)

    if m_pView and m_pView.GetSafeHwnd():
        m_pView.SetWindowPos(None, 0, 0, cx, cy, SWP_NOZORDER | SWP_NOACTIVATE)

def OnShowWindow(self, bShow, nStatus) -> None:
    CDockablePane.OnShowWindow(bShow, nStatus)

    if m_pView and m_pView.GetSafeHwnd():
        m_pView.ShowWindow(bShow ? SW_SHOWNOACTIVATE : SW_HIDE)
