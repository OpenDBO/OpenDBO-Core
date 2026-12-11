# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/MainFrm.py

Python module, lovingly hand-ported from `DboClient/Tool/2DParticleEditor/MainFrm.cpp` (210 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MainFrm.cpp : implementation of the CMainFrame class
#

from stdafx import *  # noqa: F403 (it is fine)
from 2DParticleEditor import *  # noqa: F403 (it is fine)

from PathManager import *  # noqa: F403 (it is fine)
from UITheme import *  # noqa: F403 (it is fine)
from ToolVisualManager import *  # noqa: F403 (it is fine)

from MainFrm import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif

THEME_SECTION = _T("Settings")
THEME_ENTRY = _T("Theme")

PANE_WIDTH = 340
PANE_STYLE = (WS_CHILD | WS_VISIBLE | WS_CLIPSIBLINGS | WS_CLIPCHILDREN | CBRS_RIGHT | CBRS_FLOAT_MULTI)
PANE_CONTROL_STYLE = (AFX_CBRS_FLOAT | AFX_CBRS_CLOSE | AFX_CBRS_RESIZE | AFX_CBRS_AUTOHIDE)

# CMainFrame

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def ON_WM_CREATE():
            def ON_COMMAND_RANGE(arg0, arg1, OnViewTheme):
                def ON_UPDATE_COMMAND_UI_RANGE(arg0, arg1, OnUpdateViewTheme):
                    def END_MESSAGE_MAP():

                        static UINT indicators[] =
    ID_SEPARATOR,  # status line indicator
    ID_INDICATOR_CAPS,
    ID_INDICATOR_NUM,
    ID_INDICATOR_SCRL,

# CMainFrame construction/destruction

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_nThemeID(ID_VIEW_THEME_DARK)
    nThemeID = AfxGetApp().GetProfileInt(THEME_SECTION, THEME_ENTRY, ID_VIEW_THEME_DARK)
    if nThemeID == ID_VIEW_THEME_DARK or nThemeID == ID_VIEW_THEME_LIGHT:
        m_nThemeID = nThemeID

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnCreate(self, lpCreateStruct) -> "int":
    if CFrameWndEx.OnCreate(lpCreateStruct) == -1:
        return -1

    # the look comes first, the bars and panes take their metrics from it
    ApplyTheme(m_nThemeID)

    if not m_wndMenuBar.Create(self):
        TRACE0("Failed to create menu bar\n")
        return -1
    m_wndMenuBar.SetPaneStyle((m_wndMenuBar.GetPaneStyle() & ~CBRS_GRIPPER) | CBRS_SIZE_DYNAMIC | CBRS_TOOLTIPS | CBRS_FLYBY)
    CMFCPopupMenu.SetForceMenuFocus(False)

    if not m_wndToolBar.CreateEx(self, TBSTYLE_FLAT, WS_CHILD | WS_VISIBLE | CBRS_TOP | CBRS_TOOLTIPS | CBRS_FLYBY | CBRS_SIZE_DYNAMIC) or not m_wndToolBar.LoadToolBar(IDR_MAINFRAME, 0, 0, True):
        TRACE0("Failed to create main toolbar\n")
        return -1
    m_wndToolBar.SetWindowText(_T("Standard"))

    if not m_wndStatusBar.Create(self) or not m_wndStatusBar.SetIndicators(indicators, len(indicators)/len(UINT)):
        TRACE0("Failed to create status bar\n")
        return -1

    EnableDocking(CBRS_ALIGN_ANY)
    EnableAutoHidePanes(CBRS_ALIGN_ANY)

    m_wndMenuBar.EnableDocking(CBRS_ALIGN_ANY)
    m_wndToolBar.EnableDocking(CBRS_ALIGN_ANY)
    DockPane(m_wndMenuBar)
    DockPane(m_wndToolBar)

    # dividers wide enough to grab
    CPaneDivider.m_nDefaultWidth = 6

    if not CreatePanes():
        return -1

    DockPanes()

    return 0

def CreatePanes(self) -> "BOOL":
    strCaption: "CString" = None

    strCaption.LoadString(IDR_PANE_ATTRIBUTE)
    if not m_AttrPane.Create(strCaption, self, CRect(0, 0, PANE_WIDTH, 300), True, IDR_PANE_ATTRIBUTE, PANE_STYLE, AFX_CBRS_REGULAR_TABS, PANE_CONTROL_STYLE):
        return False

    strCaption.LoadString(IDR_PANE_PROPERTIES)
    if not m_PropertisPane.Create(strCaption, self, CRect(0, 0, PANE_WIDTH, 400), True, IDR_PANE_PROPERTIES, PANE_STYLE, AFX_CBRS_REGULAR_TABS, PANE_CONTROL_STYLE):
        return False

    if not m_wndPaneSystem.Create(self, IDR_PANE_SYSTEM, RUNTIME_CLASS(CSystemPane), CSize(PANE_WIDTH, 300), CBRS_RIGHT):
        return False

    if not m_wndPaneInfomation.Create(self, IDR_PANE_INFOMATION, RUNTIME_CLASS(CInfomationPane), CSize(PANE_WIDTH, 150), CBRS_RIGHT):
        return False

    m_AttrPane.EnableDocking(CBRS_ALIGN_ANY)
    m_PropertisPane.EnableDocking(CBRS_ALIGN_ANY)
    m_wndPaneSystem.EnableDocking(CBRS_ALIGN_ANY)
    m_wndPaneInfomation.EnableDocking(CBRS_ALIGN_ANY)
    return True

def DockPanes(self) -> None:
    # right: mouse information on top, the particles with the background as tabs, their properties under them
    pTabs = None
    DockPane(m_AttrPane)
    m_wndPaneSystem.AttachToTabWnd(m_AttrPane, DM_SHOW, False, pTabs)
    m_AttrPane.ShowPane(True, False, True)

    m_PropertisPane.DockToWindow(pTabs, CBRS_ALIGN_BOTTOM)
    m_wndPaneInfomation.DockToWindow(pTabs, CBRS_ALIGN_TOP)

    RecalcLayout()

def PreCreateWindow(self, cs) -> "BOOL":
    if not CFrameWndEx.PreCreateWindow(cs):
        return False

    # the caption is the name of the tool only, the document has no name
    cs.style = WS_OVERLAPPED | WS_CAPTION
    | WS_THICKFRAME | WS_MINIMIZEBOX | WS_MAXIMIZEBOX | WS_MAXIMIZE | WS_SYSMENU

    cs.style |= WS_CLIPCHILDREN|WS_CLIPSIBLINGS
    return True


# CMainFrame diagnostics

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CFrameWndEx.AssertValid()

def Dump(self, dc) -> None:
    CFrameWndEx.Dump(dc)

# #endif //_DEBUG


# CMainFrame message handlers

def ApplyTheme(self, nThemeID) -> None:
    m_nThemeID = (nThemeID == ID_VIEW_THEME_LIGHT) ? ID_VIEW_THEME_LIGHT : ID_VIEW_THEME_DARK

    # the palette first: the visual manager takes its colors from it when it is made
    UITheme.SetDark(m_nThemeID == ID_VIEW_THEME_DARK)

    # plain tabs, drawn flat by the visual manager; set before it resets the tab groups
    CTabbedPane.m_StyleTabWnd = CMFCTabCtrl.STYLE_3D
    CMFCVisualManager.SetDefaultManager(RUNTIME_CLASS(CToolVisualManager))

    # a new visual manager puts the docking back to the plain one
    CDockingManager.SetDockingMode(DT_SMART)

    # also themes the controls and redraws every window
    if GetSafeHwnd():
        UITheme.ApplyToAllWindows()

def OnViewTheme(self, nID) -> None:
    wait: "CWaitCursor" = None
    ApplyTheme(nID)
    AfxGetApp().WriteProfileInt(THEME_SECTION, THEME_ENTRY, m_nThemeID)

def OnUpdateViewTheme(self, pCmdUI) -> None:
    pCmdUI.SetRadio(pCmdUI.m_nID == m_nThemeID)
