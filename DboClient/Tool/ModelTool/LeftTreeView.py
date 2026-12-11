# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/LeftTreeView.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool/LeftTreeView.cpp` (103 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# LeftTreeView.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool import *  # noqa: F403 (it is fine)
from LeftTreeView import *  # noqa: F403 (it is fine)

# CLeftTreeView
CLeftTreeView* CLeftTreeView.m_pInstance = None

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CFormView(CLeftTreeView::IDD)
        m_pInstance = self

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CFormView.DoDataExchange(pDX)

def BEGIN_MESSAGE_MAP(arg0, arg1):

    def ON_WM_SIZE():
        def END_MESSAGE_MAP():


            # CLeftTreeView diagnostics

            # #ifdef _DEBUG  (preprocessor? i barely know her)
            def AssertValid(self) -> None:
                CFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CLeftTreeView message handlers


def Create(self, lpszClassName, lpszWindowName, dwStyle, rect, pParentWnd, nID, pContext) -> "BOOL":
    # TODO: Add your specialized code here and/or call the base class

    return CFormView.Create(lpszClassName, lpszWindowName, dwStyle, rect, pParentWnd, nID, pContext)

def OnInitialUpdate(self) -> None:
    CFormView.OnInitialUpdate()

    # TODO: Add your specialized code here and/or call the base class


    # Property Sheet를 초기화 한다.
    m_propSheet.AddPage(m_pageClump)
    m_propSheet.AddPage(m_pagePC)
    m_propSheet.AddPage(m_pageMob)
    m_propSheet.AddPage(m_pageNPC)
    m_propSheet.AddPage(m_pageItem)
    m_propSheet.AddPage(m_pageGround)


    m_propSheet.Create(self, WS_CHILD | WS_VISIBLE, 0)
    m_propSheet.ModifyStyleEx(0, WS_EX_CONTROLPARENT)
    m_propSheet.ModifyStyle(0, WS_TABSTOP)

    rect: "CRect" = None
    GetClientRect(rect)

    tabCtrl = m_propSheet.GetTabControl()
    tabCtrl.MoveWindow(0, 0, rect.Width(), rect.Height())
    m_propSheet.SetWindowPos(None, rect.left, rect.top, rect.Width(), rect.Height(), SWP_NOZORDER | SWP_NOACTIVATE)
    m_propSheet.SetActivePage(0)

def OnSize(self, nType, cx, cy) -> None:
    CFormView.OnSize(nType, cx, cy)

    if m_pagePC.GetSafeHwnd():
        m_pagePC.OnSize(nType, cx, cy)
    if m_pageMob.GetSafeHwnd():
        m_pageMob.OnSize(nType, cx, cy)
