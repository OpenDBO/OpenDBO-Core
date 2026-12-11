# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/ActionBar.py

Python module, lovingly hand-ported from `DboClient/Tool/TableEditor/ActionBar.cpp` (133 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from pch import *  # noqa: F403 (it is fine)
from ActionBar import *  # noqa: F403 (it is fine)
from Resource import *  # noqa: F403 (it is fine)
from Theme import *  # noqa: F403 (it is fine)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CREATE():
        def ON_WM_SIZE():
            def ON_WM_PAINT():
                def ON_BN_CLICKED(arg0, OnLoadRdf):
                    def ON_BN_CLICKED(arg0, OnSaveRdf):
                        def ON_BN_CLICKED(arg0, OnLoadXml):
                            def ON_BN_CLICKED(arg0, OnSaveXml):
                                def END_MESSAGE_MAP():

                                    def __init__(self):
                                        pass  # TODO(snake): port the rest of this

def Create(self, pParentWnd, nID) -> "BOOL":
    strClass = AfxRegisterWndClass(CS_HREDRAW | CS_VREDRAW, .LoadCursor(None, IDC_ARROW), None, None)

    return CWnd.Create(strClass, _T(""), WS_CHILD | WS_VISIBLE, CRect(0, 0, 0, 0), pParentWnd, nID)

def OnCreate(self, lpCreateStruct) -> "int":
    if CWnd.OnCreate(lpCreateStruct) == -1:
        return -1

    rectDummy: "CRect" = None
    rectDummy.SetRectEmpty()

    dwStyle = WS_CHILD | WS_VISIBLE | BS_PUSHBUTTON | BS_FLAT

    m_btnLoadRdf.Create(_T("Load RDF..."), dwStyle, rectDummy, self, ID_TABLE_LOAD_RDF)
    m_btnSaveRdf.Create(_T("Save RDF..."), dwStyle, rectDummy, self, ID_TABLE_SAVE_RDF)
    m_btnLoadXml.Create(_T("Load XML..."), dwStyle, rectDummy, self, ID_TABLE_LOAD_XML)
    m_btnSaveXml.Create(_T("Save XML..."), dwStyle, rectDummy, self, ID_TABLE_SAVE_XML)

    AdjustLayout()

    return 0

def OnSize(self, nType, cx, cy) -> None:
    CWnd.OnSize(nType, cx, cy)
    AdjustLayout()

def AdjustLayout(self) -> None:
    if GetSafeHwnd() == None:
        return

    rectClient: "CRect" = None
    GetClientRect(rectClient)

    cyMargin = 6
    cxBtn = 96
    cxGap = 4

    x = rectClient.right - cyMargin - cxBtn
    cyBtn = rectClient.Height() - cyMargin * 2

    m_btnSaveXml.SetWindowPos(None, x, cyMargin, cxBtn, cyBtn, SWP_NOACTIVATE | SWP_NOZORDER)
    x -= cxBtn + cxGap
    m_btnLoadXml.SetWindowPos(None, x, cyMargin, cxBtn, cyBtn, SWP_NOACTIVATE | SWP_NOZORDER)
    x -= cxBtn + cxGap * 2
    m_btnSaveRdf.SetWindowPos(None, x, cyMargin, cxBtn, cyBtn, SWP_NOACTIVATE | SWP_NOZORDER)
    x -= cxBtn + cxGap
    m_btnLoadRdf.SetWindowPos(None, x, cyMargin, cxBtn, cyBtn, SWP_NOACTIVATE | SWP_NOZORDER)

def OnPaint(self) -> None:
    CPaintDC dc(self)

    rectClient: "CRect" = None
    GetClientRect(rectClient)

    dc.FillSolidRect(rectClient, Theme.Bg2)

    CRect rectBorder(rectClient.left, rectClient.bottom - 1, rectClient.right, rectClient.bottom)
    dc.FillSolidRect(rectBorder, Theme.Border)

    CRect rectTitle(12, 0, 260, rectClient.bottom)
    dc.SetBkMode(TRANSPARENT)
    dc.SetTextColor(Theme.Text)
    pOldFont = dc.SelectObject(afxGlobalData.fontBold)
    dc.DrawText(_T("DBO Table Editor"), rectTitle, DT_LEFT | DT_VCENTER | DT_SINGLELINE)
    dc.SelectObject(pOldFont)

def OnLoadRdf(self) -> None:
    if CWnd* pFrame = GetParentFrame():
        pFrame.SendMessage(WM_COMMAND, MAKEWPARAM(ID_TABLE_LOAD_RDF, 0))

def OnSaveRdf(self) -> None:
    if CWnd* pFrame = GetParentFrame():
        pFrame.SendMessage(WM_COMMAND, MAKEWPARAM(ID_TABLE_SAVE_RDF, 0))

def OnLoadXml(self) -> None:
    if CWnd* pFrame = GetParentFrame():
        pFrame.SendMessage(WM_COMMAND, MAKEWPARAM(ID_TABLE_LOAD_XML, 0))

def OnSaveXml(self) -> None:
    if CWnd* pFrame = GetParentFrame():
        pFrame.SendMessage(WM_COMMAND, MAKEWPARAM(ID_TABLE_SAVE_XML, 0))
