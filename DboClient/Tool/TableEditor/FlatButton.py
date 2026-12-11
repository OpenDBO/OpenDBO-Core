# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/FlatButton.py

Python module, lovingly hand-ported from `DboClient/Tool/TableEditor/FlatButton.cpp` (126 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from pch import *  # noqa: F403 (it is fine)
from FlatButton import *  # noqa: F403 (it is fine)
from Theme import *  # noqa: F403 (it is fine)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_PAINT():
        def ON_WM_MOUSEMOVE():
            def ON_WM_MOUSELEAVE():
                def ON_MESSAGE(arg0, OnMouseHover):
                    def ON_WM_LBUTTONDOWN():
                        def ON_WM_LBUTTONUP():
                            def END_MESSAGE_MAP():

                                def __init__(self):
                                    super().__init__()  # was a C++ initializer list: m_bHover(false)
                                    def m_bPressed(false) -> ",":
                                        def m_bAccented(false) -> ",":
                                            def m_bTrackingMouse(false) -> ",":
                                                pass  # TODO(snake): port the rest of this

def SetAccented(self, bAccented) -> None:
    m_bAccented = bAccented
    if GetSafeHwnd():
        Invalidate()

def OnPaint(self) -> None:
    CPaintDC dc(self)

    rect: "CRect" = None
    GetClientRect(rect)

    clrBg = Theme.Bg3
    if m_bPressed:
        clrBg = Theme.Accent
    elif m_bHover:
        clrBg = Theme.Bg4
    elif m_bAccented:
        clrBg = Theme.Bg4

    dc.FillSolidRect(rect, clrBg)

    if m_bAccented and not m_bPressed:
        CRect rectAccent(rect.left, rect.bottom - 2, rect.right, rect.bottom)
        dc.FillSolidRect(rectAccent, Theme.Accent)

    strText: "CString" = None
    GetWindowText(strText)

    dc.SetBkMode(TRANSPARENT)
    dc.SetTextColor(m_bPressed ? Theme.AccentText : (IsWindowEnabled() ? Theme.Text : Theme.TextDisabled))

    pOldFont = dc.SelectObject(afxGlobalData.fontRegular)
    dc.DrawText(strText, rect, DT_CENTER | DT_VCENTER | DT_SINGLELINE)
    dc.SelectObject(pOldFont)

def OnMouseMove(self, nFlags, point) -> None:
    if not m_bTrackingMouse:
        tme = [ len(TRACKMOUSEEVENT) ]
        tme.dwFlags = TME_LEAVE | TME_HOVER
        tme.hwndTrack = GetSafeHwnd()
        tme.dwHoverTime = 1
        _TrackMouseEvent(tme)
        m_bTrackingMouse = True

    if not m_bHover:
        m_bHover = True
        Invalidate()

    CButton.OnMouseMove(nFlags, point)

def OnMouseHover(self, wParam, lParam) -> "LRESULT":
    UNREFERENCED_PARAMETER(wParam)
    UNREFERENCED_PARAMETER(lParam)

    if not m_bHover:
        m_bHover = True
        Invalidate()
    return 0

def OnMouseLeave(self) -> None:
    m_bTrackingMouse = False
    m_bHover = False
    m_bPressed = False
    Invalidate()

def OnLButtonDown(self, nFlags, point) -> None:
    m_bPressed = True
    Invalidate()
    CButton.OnLButtonDown(nFlags, point)

def OnLButtonUp(self, nFlags, point) -> None:
    m_bPressed = False
    Invalidate()
    CButton.OnLButtonUp(nFlags, point)
