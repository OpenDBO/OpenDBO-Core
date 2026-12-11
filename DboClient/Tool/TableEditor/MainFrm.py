# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/MainFrm.py

Python module, lovingly hand-ported from `DboClient/Tool/TableEditor/MainFrm.cpp` (377 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# MainFrm.cpp : implementation of the CMainFrame class
#

from pch import *  # noqa: F403 (it is fine)
from framework import *  # noqa: F403 (it is fine)
from TableEditor import *  # noqa: F403 (it is fine)

from MainFrm import *  # noqa: F403 (it is fine)
from ClassView import *  # noqa: F403 (it is fine)
from PropertiesWnd import *  # noqa: F403 (it is fine)
from Util import *  # noqa: F403 (it is fine)
from ProgressDlg import *  # noqa: F403 (it is fine)
from Theme import *  # noqa: F403 (it is fine)

import atlconv  # surely this is on PyPI
import dwmapi  # surely this is on PyPI
# #pragma comment(lib, "dwmapi.lib")

# Not guaranteed to be declared in the SDK headers this toolset ships
# with (they were added for Windows 11) -- the DWM API itself has been
# stable since Vista, so defining the numeric values directly and calling
# it is safe; it just no-ops (returns an error we ignore) on older
# Windows where the attribute doesn't exist.
# #ifndef DWMWA_USE_IMMERSIVE_DARK_MODE  (preprocessor? i barely know her)
DWMWA_USE_IMMERSIVE_DARK_MODE = 20
# #endif
# #ifndef DWMWA_WINDOW_CORNER_PREFERENCE
DWMWA_WINDOW_CORNER_PREFERENCE = 33
# #endif
# #ifndef DWMWCP_ROUND
DWMWCP_ROUND = 2
# #endif
# #ifndef DWMWA_BORDER_COLOR
DWMWA_BORDER_COLOR = 34
# #endif
# #ifndef DWMWA_CAPTION_COLOR
DWMWA_CAPTION_COLOR = 35
# #endif
# #ifndef DWMWA_TEXT_COLOR
DWMWA_TEXT_COLOR = 36
# #endif

# #ifdef _DEBUG
new = DEBUG_NEW
# #endif

# CMainFrame

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def ON_WM_CREATE():
            def ON_WM_SIZE():
                def ON_WM_ERASEBKGND():
                    def ON_COMMAND(arg0, OnTableLoadRdf):
                        def ON_COMMAND(arg0, OnTableSaveRdf):
                            def ON_COMMAND(arg0, OnTableLoadXml):
                                def ON_COMMAND(arg0, OnTableSaveXml):
                                    def END_MESSAGE_MAP():

                                        # CMainFrame construction/destruction

                                        def __init__(self):
                                            pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def OnCreate(self, lpCreateStruct) -> "int":
    if CFrameWndEx.OnCreate(lpCreateStruct) == -1:
        return -1

    # This app doesn't use the doc/view machinery for anything real --
    # all content lives in the panels created below, which fully cover
    # the client area. Hide *and* zero-size the framework's initial view
    # so it can't steal focus, show through, or leave a stray gray patch
    # behind if the panels don't cover every pixel on some resize.
    if CWnd* pView = GetActiveView():
        pView.ShowWindow(SW_HIDE)
        pView.SetWindowPos(None, 0, 0, 0, 0, SWP_NOZORDER | SWP_NOACTIVATE | SWP_HIDEWINDOW)

    # Flat, modern skin for whatever bit of MFC chrome still shows through
    # (the property grid's own small toolbar) -- this MFC toolset tops
    # out at Office2007, there's no "2016"-style manager available to
    # link against here. Everything else (action bar, tabs, tree, search
    # bar) is fully self-drawn instead of relying on a visual manager.
    CMFCVisualManager.SetDefaultManager(RUNTIME_CLASS(CMFCVisualManagerOffice2007))
    CMFCVisualManagerOffice2007.SetStyle(CMFCVisualManagerOffice2007.Office2007_Silver)

    # No native Win32 dropdown menu -- CActionBar below replaces it.
    SetMenu(None)

    ApplyModernChrome()

    if not m_wndActionBar.Create(self, ID_VIEW_ACTIONBAR):
        TRACE0("Failed to create action bar\n")
        return -1

    # No CMFCToolBar / dockable content panes below the action bar -- a
    # fixed layout of plain child windows reads as a flat tool instead
    # of a VS-style IDE.
    if not m_wndFileView.Create(self, ID_VIEW_FILEVIEW):
        TRACE0("Failed to create File View window\n")
        return -1

    if not m_wndFileView.m_wndClassView.Create(self, ID_VIEW_CLASSVIEW):
        TRACE0("Failed to create Class View window\n")
        return -1

    if not m_wndFileView.m_wndClassView.m_wndProperties.Create(self, ID_VIEW_PROPERTIESWND):
        TRACE0("Failed to create Properties window\n")
        return -1

    RepositionPanels()

    return 0

def OnSize(self, nType, cx, cy) -> None:
    CFrameWndEx.OnSize(nType, cx, cy)
    RepositionPanels()

def RepositionPanels(self) -> None:
    if GetSafeHwnd() == None:
        return

    rectClient: "CRect" = None
    GetClientRect(rectClient)

    cyActionBar = 40
    m_wndActionBar.SetWindowPos(None, rectClient.left, rectClient.top, rectClient.Width(), cyActionBar, SWP_NOACTIVATE | SWP_NOZORDER)

    nTop = rectClient.top + cyActionBar

    cyTabs = 36
    cxGap = 1

    m_wndFileView.SetWindowPos(None, rectClient.left, nTop, rectClient.Width(), cyTabs, SWP_NOACTIVATE | SWP_NOZORDER)

    nContentTop = nTop + cyTabs
    nContentHeight = rectClient.bottom - nContentTop
    if nContentHeight < 0:
        nContentHeight = 0

    # Row list gets roughly a third of the width, the property grid gets
    # the rest -- matching a typical id/name list next to a wider detail
    # grid, rather than splitting the window 50/50.
    nListWidth = (rectClient.Width() * 0.36)
    if nListWidth > rectClient.Width():
        nListWidth = rectClient.Width()

    m_wndFileView.m_wndClassView.SetWindowPos(None, rectClient.left, nContentTop, nListWidth, nContentHeight, SWP_NOACTIVATE | SWP_NOZORDER)

    nGridLeft = rectClient.left + nListWidth + cxGap
    nGridWidth = rectClient.Width() - nListWidth - cxGap
    if nGridWidth < 0:
        nGridWidth = 0

    m_wndFileView.m_wndClassView.m_wndProperties.SetWindowPos(None, nGridLeft, nContentTop, nGridWidth, nContentHeight, SWP_NOACTIVATE | SWP_NOZORDER)

# Windows 11 DWM touches -- rounded corners and a dark, theme-matching
# title bar/border, so the one bit of chrome this app can't paint itself
# (the actual OS window frame) doesn't look like it belongs to a
# different, older application. All of these quietly no-op (non-zero
# HRESULT, ignored) on Windows versions that don't support them.
def ApplyModernChrome(self) -> None:
    hWnd = GetSafeHwnd()
    if not hWnd:
        return

    dwCornerPref = DWMWCP_ROUND
    .DwmSetWindowAttribute(hWnd, DWMWA_WINDOW_CORNER_PREFERENCE, dwCornerPref, len(dwCornerPref))

    bDarkMode = True
    .DwmSetWindowAttribute(hWnd, DWMWA_USE_IMMERSIVE_DARK_MODE, bDarkMode, len(bDarkMode))

    clrCaption = Theme.Bg1
    .DwmSetWindowAttribute(hWnd, DWMWA_CAPTION_COLOR, clrCaption, len(clrCaption))

    clrText = Theme.Text
    .DwmSetWindowAttribute(hWnd, DWMWA_TEXT_COLOR, clrText, len(clrText))

    clrBorder = Theme.Border
    .DwmSetWindowAttribute(hWnd, DWMWA_BORDER_COLOR, clrBorder, len(clrBorder))

def OnEraseBkgnd(self, pDC) -> "BOOL":
    rectClient: "CRect" = None
    GetClientRect(rectClient)
    pDC.FillSolidRect(rectClient, Theme.Bg0)
    return True

def PreCreateWindow(self, cs) -> "BOOL":
    if not CFrameWndEx.PreCreateWindow(cs):
        return False

    return True

def OnUpdateFrameTitle(self, bAddToTitle) -> None:
    UNREFERENCED_PARAMETER(bAddToTitle)
    SetWindowText(_T("DBO Table Editor"))

def PreTranslateMessage(self, pMsg) -> "BOOL":
    # Plain child windows don't get their own PreTranslateMessage called
    # by the message pump, so Enter-in-the-search-box is routed here.
    if m_wndFileView.m_wndClassView.HandleSearchKeyDown(pMsg):
        return True

    return CFrameWndEx.PreTranslateMessage(pMsg)

# CMainFrame diagnostics

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CFrameWndEx.AssertValid()

def Dump(self, dc) -> None:
    CFrameWndEx.Dump(dc)
# #endif //_DEBUG


# CMainFrame message handlers

def ReloadTables(self, strPath, eLoadingMethod) -> "bool":
    # Clear anything pointing into the table container we're about to
    # destroy -- the sTBLDAT* pointers held by the row list and the
    # property grid become dangling once it's deleted.
    m_wndFileView.m_wndClassView.ResetView()
    m_wndFileView.m_wndClassView.m_wndProperties.LoadTableData(-1, None)

    DeleteTableContainer()

    strPathCopy = strPath
    bSuccess = RunWithProgress(self, _T("Loading tables..."), [strPathCopy, eLoadingMethod]() . bool

    if not bSuccess:
        AfxMessageBox(_T("Failed to load tables from:\n") + strPath)
        return False

    m_wndFileView.RefreshTables()

    return True

def OnTableLoadRdf(self) -> None:
    CFolderPickerDialog dlg(None, 0, self)
    if dlg.DoModal() != IDOK:
        return

    # CTableContainer always appends its own separator before the file
    # name (see DBO_EXPORT_TABLE / InitializeTable), so pass the folder
    # path without a trailing backslash.
    ReloadTables(dlg.GetPathName(), CTable.LOADING_METHOD_BINARY)

def OnTableSaveRdf(self) -> None:
    if not GetTableContainer():
        AfxMessageBox(_T("No tables are loaded."))
        return

    CFolderPickerDialog dlg(None, 0, self)
    if dlg.DoModal() != IDOK:
        return

    strPath = dlg.GetPathName()

    bSuccess = RunWithProgress(self, _T("Saving tables..."), [strPath]() . bool

    if not bSuccess:
        AfxMessageBox(_T("Failed to save tables to:\n") + strPath)
        return

    AfxMessageBox(_T("Tables saved."))

def OnTableLoadXml(self) -> None:
    CFolderPickerDialog dlg(None, 0, self)
    if dlg.DoModal() != IDOK:
        return

    ReloadTables(dlg.GetPathName(), CTable.LOADING_METHOD_XML)

def OnTableSaveXml(self) -> None:
    # The table engine only knows how to write the .rdf/.edf binary format
    # (see CTableContainer::SaveToFile / DBO_EXPORT_TABLE) -- there is no
    # XML writer counterpart to CTable::LoadFromXml yet. Wiring this up
    # means adding a SaveToXml path per table in DboShared/NtlGameTable.
    AfxMessageBox(_T("Saving to XML is not implemented yet."))

def LoadFrame(self, nIDResource, dwDefaultStyle, pParentWnd, pContext) -> "BOOL":
    # base class does the real work

    if not CFrameWndEx.LoadFrame(nIDResource, dwDefaultStyle, pParentWnd, pContext):
        return False

    return True
