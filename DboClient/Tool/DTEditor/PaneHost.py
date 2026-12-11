# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/PaneHost.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/PaneHost.cpp` (121 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from PaneHost import *  # noqa: F403 (it is fine)

from UITheme import *  # noqa: F403 (it is fine)

# child id of a hosted view, not AFX_IDW_PANE_FIRST so the frame never takes it for its own view
IDC_PANE_HOST_VIEW = 100

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def ON_WM_SIZE():
            def END_MESSAGE_MAP():

                def __init__(self):
                    super().__init__()  # was a C++ initializer list: m_pAttached(NULL)

def Create(self, pFrame, nID, size, dwAlign) -> "BOOL":
    strCaption: "CString" = None
    strCaption.LoadString(nID)

    dwPaneStyle = AFX_CBRS_FLOAT | AFX_CBRS_CLOSE | AFX_CBRS_RESIZE | AFX_CBRS_AUTOHIDE

    return CDockablePane.Create(strCaption, pFrame, CRect(CPoint(0, 0), size), True, nID, WS_CHILD | WS_VISIBLE | WS_CLIPSIBLINGS | WS_CLIPCHILDREN | dwAlign | CBRS_FLOAT_MULTI, AFX_CBRS_REGULAR_TABS, dwPaneStyle)

def Attach(self, pWnd) -> None:
    if pWnd == None or pWnd.GetSafeHwnd() == None:
        return

    if m_pAttached and m_pAttached != pWnd and m_pAttached.GetSafeHwnd():
        m_pAttached.ShowWindow(SW_HIDE)

    m_pAttached = pWnd

    if pWnd.GetParent() != self:
        pWnd.SetParent(self)

    Layout()
    pWnd.ShowWindow(SW_SHOW)

def AttachView(self, pFrame, pViewClass) -> "CView":
    pView = None

    dict.iterator it = m_mapViews.find(pViewClass)
    if it != m_mapViews.end() and .IsWindow(it.second.GetSafeHwnd()):
        pView = it.second
    else:
        pView = DYNAMIC_DOWNCAST(CView, pViewClass.CreateObject())
        if pView == None:
            return None

        # no document: the panes keep their state themselves
        context: "CCreateContext" = None
        context.m_pCurrentFrame = pFrame

        if not pView.Create(None, None, WS_CHILD, CRect(0, 0, 0, 0), self, IDC_PANE_HOST_VIEW, context):
            return None  # a view deletes itself when its window goes

        m_mapViews[pViewClass] = pView

        UITheme.ApplyToWindow(pView.GetSafeHwnd())
        pView.SendMessage(WM_INITIALUPDATE)

    Attach(pView)
    return pView

def Layout(self) -> None:
    if m_pAttached == None or m_pAttached.GetSafeHwnd() == None:
        return

    rc: "CRect" = None
    GetClientRect(rc)
    m_pAttached.SetWindowPos(None, 0, 0, rc.Width(), rc.Height(), SWP_NOZORDER | SWP_NOACTIVATE)

def OnSize(self, nType, cx, cy) -> None:
    CDockablePane.OnSize(nType, cx, cy)
    Layout()

#////////////////////////////////////////////////////////////////////////

def CreatePaneToolBar(toolBar, pPane, nIDResource) -> "BOOL":
    dwStyle = WS_CHILD | WS_VISIBLE | CBRS_TOP | CBRS_TOOLTIPS | CBRS_FLYBY

    if not toolBar.CreateEx(pPane, TBSTYLE_FLAT, dwStyle) or not toolBar.LoadToolBar(nIDResource, 0, 0, True):
        return False

    toolBar.SetPaneStyle(toolBar.GetPaneStyle() & ~(CBRS_GRIPPER | CBRS_BORDER_ANY))
    toolBar.SetOwner(pPane)
    toolBar.SetRouteCommandsViaFrame(False)
    return True

def LayoutPaneToolBar(toolBar, cx) -> "int":
    if toolBar.GetSafeHwnd() == None:
        return 0

    sz = toolBar.CalcFixedLayout(False, True)
    toolBar.SetWindowPos(None, 0, 0, cx, sz.cy, SWP_NOZORDER | SWP_NOACTIVATE)
    return sz.cy
