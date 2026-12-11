# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/src/ctrl/ProgressWnd.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/src/ctrl/ProgressWnd.cpp` (502 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ProgressWnd.cpp : implementation file
#
# Written by Chris Maunder (cmaunder@mail.com)
# Copyright 1998.
#
# CProgressWnd is a drop-in popup progress window for use in
# programs that a time consuming. Check out the header file
# or the accompanying HTML doc file for details.
#
# This code may be used in compiled form in any way you desire. This
# file may be redistributed by any means PROVIDING it is not sold for
# profit without the authors written consent, and providing that this
# notice and the authors name is included. If the source code in
# this file is used in any commercial application then an email to
# the me would be nice.
#
# This file is provided "as is" with no expressed or implied warranty.
# The author accepts no liability if it causes any damage to your
# computer, causes your pet cat to fall ill, increases baldness or
# makes you car start emitting strange noises when you start it up.
#
# Expect bugs.
#
# Please use and enjoy. Please let me know of any bugs/mods/improvements
# that you have found/implemented and I will fix/incorporate them into this
# file.
#
# Updated May 18 1998 - added PeekAndPump function to allow modal operation,
#					   with optional "Cancel on ESC" (Michael <mbh-ep@post5.tele.dk>)
#		 Nov 27 1998 - Removed modal stuff from PeekAndPump
#		 Dec 18 1998 - added WS_EX_TOPMOST to the creation flag


from stdafx import *  # noqa: F403 (it is fine)
from ProgressWnd import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

IDC_CANCEL = 10
IDC_TEXT = 11
IDC_PROGRESS = 12

szSection = _T("Settings")
szEntryX = _T("X")
szEntryY = _T("Y")

#///////////////////////////////////////////////////////////////////////////
# CProgressWnd

def __init__(self):
    CommonConstruct()

def __init__(self, pParent, pszTitle, bSmooth=False */):
    CommonConstruct()
    m_strTitle = pszTitle

    Create(pParent, pszTitle, bSmooth)

def CommonConstruct(self) -> None:
    m_nNumTextLines = 4
    m_nPrevPos = 0
    m_nPrevPercent = 0
    m_nStep = 1
    m_nMinValue = 0
    m_nMaxValue = 100

    m_strTitle = _T("Progress")
    m_strCancelLabel = _T(" Cancel ")
    m_bCancelled = False
    m_bModal = False

    m_bPersistantPosition = True  # saves and restores position automatically

def __del__(self):
    DestroyWindow()

def Create(self, pParent, pszTitle, bSmooth=False */) -> "BOOL":
    bSuccess: "BOOL" = None

    # Register window class
    csClassName = AfxRegisterWndClass(CS_OWNDC|CS_HREDRAW|CS_VREDRAW, .LoadCursor(None, IDC_APPSTARTING), CBrush(.GetSysColor(COLOR_BTNFACE)))

    # Get the system window message font for use in the cancel button and text area
    ncm: "NONCLIENTMETRICS" = None
    ncm.cbSize = len(NONCLIENTMETRICS)
    VERIFY(SystemParametersInfo(SPI_GETNONCLIENTMETRICS, len(NONCLIENTMETRICS), ncm, 0))
    m_font.CreateFontIndirect(&(ncm.lfMessageFont))

    # If no parent supplied then try and get a pointer to it anyway
    if not pParent:
        pParent = AfxGetMainWnd()

    # Create popup window
    bSuccess = CreateEx(WS_EX_DLGMODALFRAME|WS_EX_TOPMOST, csClassName, pszTitle, WS_POPUP|WS_BORDER|WS_CAPTION, 0,0, 390,130, pParent.GetSafeHwnd(), 0, None)
    if not bSuccess:
        return False

    # Now create the controls
    CRect TempRect(0,0,10,10)

    bSuccess = m_Text.Create(_T(""), WS_CHILD|WS_VISIBLE|SS_NOPREFIX|SS_LEFTNOWORDWRAP, TempRect, self, IDC_TEXT)
    if not bSuccess:
        return False

    dwProgressStyle = WS_CHILD|WS_VISIBLE
    # #ifdef PBS_SMOOTH
    if bSmooth:
        dwProgressStyle |= PBS_SMOOTH
    # #endif
    bSuccess = m_wndProgress.Create(dwProgressStyle, TempRect, self, IDC_PROGRESS)
    if not bSuccess:
        return False

    bSuccess = m_CancelButton.Create(m_strCancelLabel, WS_CHILD|/*WS_VISIBLE|*/WS_TABSTOP| BS_PUSHBUTTON, TempRect, self, IDC_CANCEL)
    if not bSuccess:
        return False

    m_CancelButton.SetFont(m_font, True)
    m_Text.SetFont(m_font, True)

    # Resize the whole thing according to the number of text lines, desired window
    # width and current font.
    SetWindowSize(m_nNumTextLines, 390)

    # Center and show window
    if m_bPersistantPosition:
        GetPreviousSettings()
    else:
        CenterWindow()

    Show()

    return True

def GoModal(self, pszTitle=_T("Progress")"*/, bSmooth=False*/) -> "BOOL":
    pMainWnd = AfxGetMainWnd()

    if not .IsWindow(m_hWnd) and not Create(pMainWnd, pszTitle, bSmooth):
        return False

    # Disable main window
    if pMainWnd:
        pMainWnd.EnableWindow(False)

    # Re-enable this window
    EnableWindow(True)

    m_bModal = True

    return True

def SetWindowSize(self, nNumTextLines, nWindowWidth=390*/) -> None:
    nMargin = 10
    CSize EdgeSize(.GetSystemMetrics(SM_CXEDGE), .GetSystemMetrics(SM_CYEDGE))

    CRect TextRect, CancelRect, ProgressRect
    CancelSize: "CSize" = None

    # Set up a default size for the text area in case things go wrong
    TextRect.SetRect(nMargin,nMargin, nWindowWidth-2*nMargin, 100+2*nMargin)

    # Get DrawText to tell us how tall the text area will be (while we're at
    # it, we'll see how big the word "Cancel" is)
    pDC = GetDC()
    if pDC:
        pOldFont = pDC.SelectObject(m_font)
        str = _T("M")
        for i in range(0, nNumTextLines-1):
            str += _T("\nM")
        pDC.DrawText(str, TextRect, DT_CALCRECT|DT_NOCLIP|DT_NOPREFIX)
        TextRect.right = TextRect.left + nWindowWidth
        CancelSize = pDC.GetTextExtent(m_strCancelLabel + _T("  ")) +
        CSize(EdgeSize.cx*4, EdgeSize.cy*3)
        pDC.SelectObject(pOldFont)
        ReleaseDC(pDC)

    # Work out how big (and where) the cancel button should be
    CancelRect.SetRect(TextRect.right-CancelSize.cx, TextRect.bottom+nMargin, TextRect.right, TextRect.bottom+nMargin + CancelSize.cy)


    # Work out how big (and where) the progress control should be
    ProgressRect.SetRect(TextRect.left, CancelRect.top + EdgeSize.cy, CancelRect.right/*CancelRect.left-nMargin*/, CancelRect.bottom - EdgeSize.cy)


    # Resize the main window to fit the controls
    CSize ClientSize(nMargin + TextRect.Width() + nMargin, nMargin + TextRect.Height() + nMargin + CancelRect.Height() + nMargin)

    CRect WndRect, ClientRect
    GetWindowRect(WndRect); GetClientRect(ClientRect)
    WndRect.right = WndRect.left + WndRect.Width()-ClientRect.Width()+ClientSize.cx
    WndRect.bottom = WndRect.top + WndRect.Height()-ClientRect.Height()+ClientSize.cy
    MoveWindow(WndRect)

    # Now reposition the controls...
    m_wndProgress.MoveWindow(ProgressRect)
    m_CancelButton.MoveWindow(CancelRect)
    m_Text.MoveWindow(TextRect)

def Clear(self) -> None:
    SetText(_T(""))
    SetPos(0)
    m_bCancelled = False
    m_nPrevPos = 0

    if .IsWindow(GetSafeHwnd()):
        UpdateWindow()

def Hide(self) -> None:
    if not .IsWindow(GetSafeHwnd()):
        return

    if IsWindowVisible():
        ShowWindow(SW_HIDE)
        ModifyStyle(WS_VISIBLE, 0)

def Show(self) -> None:
    if not .IsWindow(GetSafeHwnd()):
        return

    if not IsWindowVisible():
        ModifyStyle(0, WS_VISIBLE)
        ShowWindow(SW_SHOWNA)
        RedrawWindow(None,None,RDW_ERASE|RDW_FRAME|RDW_INVALIDATE)

def SetRange(self, nLower, nUpper, nStep=1 */) -> None:
    if not .IsWindow(GetSafeHwnd()):
        return

    # To take advantage of the Extended Range Values we use the PBM_SETRANGE32
    # message intead of calling CProgressCtrl::SetRange directly. If this is
    # being compiled under something less than VC 5.0, the necessary defines
    # may not be available.
    # #ifdef PBM_SETRANGE32
    ASSERT(-0x7FFFFFFF <= nLower and nLower <= 0x7FFFFFFF)
    ASSERT(-0x7FFFFFFF <= nUpper and nUpper <= 0x7FFFFFFF)
    m_wndProgress.SendMessage(PBM_SETRANGE32, nLower, nUpper)
    # #else
    ASSERT(0 <= nLower and nLower <= 65535)
    ASSERT(0 <= nUpper and nUpper <= 65535)
    m_wndProgress.SetRange(nLower, nUpper)
    # #endif

    m_nMaxValue = nUpper
    m_nMinValue = nLower
    m_nStep = nStep

    m_wndProgress.SetStep(nStep)

def OffsetPos(self, nPos) -> "int":
    if not .IsWindow(GetSafeHwnd()):
        return m_nPrevPos

    Show()

    return SetPos(m_nPrevPos + nPos)

def StepIt(self) -> "int":
    if not .IsWindow(GetSafeHwnd()):
        return m_nPrevPos

    Show()

    return SetPos(m_nPrevPos + m_nStep)

def SetStep(self, nStep) -> "int":
    nOldStep = m_nStep
    m_nStep = nStep
    if not .IsWindow(GetSafeHwnd()):
        return nOldStep

    return m_wndProgress.SetStep(nStep)

def SetPos(self, nPos) -> "int":
    # #ifdef PBM_SETRANGE32
    ASSERT(-0x7FFFFFFF <= nPos and nPos <= 0x7FFFFFFF)
    # #else
    ASSERT(0 <= nPos and nPos <= 65535)
    # #endif

    if not .IsWindow(GetSafeHwnd()):
        return m_nPrevPos

    Show()

    strTitle: "CString" = None
    nPercentage: "int" = None

    m_nPrevPos = nPos

    if m_nMaxValue > m_nMinValue:
        nPercentage = (nPos*100)/(m_nMaxValue - m_nMinValue)
    else:
        nPercentage = 0

    if nPercentage != m_nPrevPercent:
        m_nPrevPercent = nPercentage
        strTitle.Format(_T("%s [%d%%]"),m_strTitle,nPercentage)
        SetWindowText(strTitle)
    return m_wndProgress.SetPos(nPos)

#
# bContinue = filefind.FindNextFile();
# m_Text = filefind.GetFileName();

def GetText(self, _pText) -> "VOID":
    if not .IsWindow(GetSafeHwnd()):
        ZeroMemory(_pText, 64)
        return

    Temp: "CString" = None
    m_Text.GetWindowText(Temp)
    strcpy_s(_pText, 64, Temp.GetBuffer(0))

def SetText(self, fmt, *args) -> None:
    if not .IsWindow(GetSafeHwnd()):
        return

    args: "va_list" = None
    buffer = [None] * 512  # was TCHAR[512]

    va_start(args, fmt)
    _vstprintf_s(buffer, 512, fmt, args)
    va_end(args)

    m_Text.SetWindowText(buffer)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CProgressWnd)
    def ON_WM_ERASEBKGND():
        #}}AFX_MSG_MAP
        def ON_BN_CLICKED(arg0, arg1):
            def END_MESSAGE_MAP():


                #///////////////////////////////////////////////////////////////////////////
                # CProgressWnd message handlers

                def OnEraseBkgnd(self, pDC) -> "BOOL":
                    # Fill background with Catchment background colour
                    CBrush backBrush(GetSysColor(COLOR_BTNFACE))
                    pOldBrush = pDC.SelectObject(backBrush)
                    rect: "CRect" = None
                    pDC.GetClipBox(rect)  # Erase the area needed
                    pDC.PatBlt(rect.left, rect.top, rect.Width(), rect.Height(), PATCOPY)
                    pDC.SelectObject(pOldBrush)

                    return True

def OnCancel(self) -> None:
    pass  # TODO(snake): port the rest of this
    #
    # m_bCancelled = TRUE;
    # Hide();
    #
    # if (m_bModal)
    # SendMessage(WM_CLOSE);
    #
    # CWnd *pWnd = AfxGetMainWnd();
    # if (pWnd && ::IsWindow(pWnd->m_hWnd))
    # pWnd->SetForegroundWindow();


def DestroyWindow(self) -> "BOOL":
    if m_bPersistantPosition:
        SaveCurrentSettings()

    if m_bModal:
        m_bModal = False
        pMainWnd = AfxGetMainWnd()

        if pMainWnd:
            pMainWnd.EnableWindow(True)

    return CWnd.DestroyWindow()

# Message pumping function that can either be used to pump messages during
# long operations. This version will only pass messages to this window (and
# all child windows). (Thanks to Michael <mbh-ep@post5.tele.dk> for this)
def PeekAndPump(self, bCancelOnESCkey=False*/) -> None:
    if m_bModal and .GetFocus() != m_hWnd:
        SetFocus()

    msg: "MSG" = None
    while not m_bCancelled and .PeekMessage(msg, None,0,0,PM_NOREMOVE):
        #
        # if (bCancelOnESCkey && (msg.message == WM_CHAR) && (msg.wParam == VK_ESCAPE))
        # OnCancel();

        # Cancel button disabled if modal, so we fake it.
        # if (m_bModal && (msg.message == WM_LBUTTONUP))
        # {
        # CRect rect;
        # m_CancelButton.GetWindowRect(rect);
        # if (rect.PtInRect(msg.pt))
        # OnCancel();
        # }

        if not AfxGetApp().PumpMessage():
            .PostQuitMessage(0)
            return

# Retores the previous window size from the registry
def GetPreviousSettings(self) -> None:
    x = AfxGetApp().GetProfileInt(szSection, szEntryX, -1)
    y = AfxGetApp().GetProfileInt(szSection, szEntryY, -1)

    if x >= 0 and x < GetSystemMetrics(SM_CXSCREEN) and y >= 0 and y < GetSystemMetrics(SM_CYSCREEN):
        SetWindowPos(None, x,y, 0,0, SWP_NOSIZE|SWP_NOZORDER)
    else:
        CenterWindow()

# Saves the current window position registry
def SaveCurrentSettings(self) -> None:
    if not IsWindow(m_hWnd):
        return

    rect: "CRect" = None
    GetWindowRect(rect)

    AfxGetApp().WriteProfileInt(szSection, szEntryX, rect.left)
    AfxGetApp().WriteProfileInt(szSection, szEntryY, rect.top)
