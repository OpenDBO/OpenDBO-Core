# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/HTTPTransparent.py

Python module, lovingly hand-ported from `DboClient/Tool/Launcher/HTTPTransparent.cpp` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from HTTPTransparent import *  # noqa: F403 (it is fine)
from Resource import *  # noqa: F403 (it is fine)

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def ON_WM_CTLCOLOR():
            def ON_WM_ERASEBKGND():
                def ON_WM_CREATE():
                    def END_MESSAGE_MAP():


                        def __init__(self):
                            pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnCtlColor(self, pDC, pWnd, nCtlColor) -> "HBRUSH":
    #HBRUSH hbr = CExplorer_information::OnCtlColor(pDC, pWnd, nCtlColor);

    # TODO:  여기서 DC의 특성을 변경합니다.

    # TODO:  기본값이 적당하지 않으면 다른 브러시를 반환합니다.

    pDC.SetBkMode(TRANSPARENT)
    return GetStockObject(NULL_BRUSH)

def OnEraseBkgnd(self, pDC) -> "BOOL":
    if not m_hBitMap:
        return False

    rect: "CRect" = None
    GetClientRect(rect)

    dc: "CDC" = None
    dc.CreateCompatibleDC(pDC)

    pbmpOldBmp = (HBITMAP).SelectObject(dc.m_hDC, m_hBitMap)

    pDC.BitBlt(0, 0, rect.Width(), rect.Height(), dc, 0, 0,SRCCOPY)

    .SelectObject(dc.m_hDC, m_hBitMap)

    return False

    return CExplorer_information.OnEraseBkgnd(pDC)

def OnCreate(self, lpCreateStruct) -> "int":
    if CExplorer_information.OnCreate(lpCreateStruct) == -1:
        return -1

    hInstResource = None
    # Find correct resource handle
    hInstResource = AfxFindResourceHandle(MAKEINTRESOURCE(IDB_HTTP_BACK), RT_BITMAP)
    # Load bitmap In
    m_hBitMap = (HBITMAP).LoadImage(hInstResource, MAKEINTRESOURCE(IDB_HTTP_BACK), IMAGE_BITMAP, 0, 0, 0)

    return 0
