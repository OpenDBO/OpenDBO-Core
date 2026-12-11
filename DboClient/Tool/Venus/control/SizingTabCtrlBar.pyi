# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/control/SizingTabCtrlBar.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/control/SizingTabCtrlBar.h` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef AFX_SIZINGTABCTRLBAR_H__3804CCE3_C325_11D1_91F5_B4375BB20A38__INCLUDED_  (preprocessor? i barely know her)
AFX_SIZINGTABCTRLBAR_H__3804CCE3_C325_11D1_91F5_B4375BB20A38__INCLUDED_ = True

# SizingTabCtrlBar.h : Header-Datei
#
import afxtempl  # surely this is on PyPI
from sizecbar import *  # noqa: F403 (it is fine)

from BtnST import *  # noqa: F403 (it is fine)
from SXButton import *  # noqa: F403 (it is fine)
from WBButton import *  # noqa: F403 (it is fine)
from Dib import *  # noqa: F403 (it is fine)

from resource import *  # noqa: F403 (it is fine)

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    pWnd: "CWnd" = None
    szLabel = [None] * 32  # was CHAR[32]

#///////////////////////////////////////////////////////////////////////////
# Fenster CSizingTabCtrlBar

class CSizingTabCtrlBar(CSizingControlBar):
    # Konstruktion
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Attribute
    # public:  (we are all consenting adults here)

    self.m_font: "CFont" = None

    # Operationen
    # public:  (we are all consenting adults here)

    # ?erschreibungen
    def SetActiveView(self, nNewTab) -> None: ...
    def SetActiveView(self, pViewClass) -> None: ...
    def GetActiveViewIndex(self) -> "int":
        return m_nActiveTab
    # Vom Klassen-Assistenten generierte virtuelle Funktions?erschreibungen

    #{{AFX_VIRTUAL(CSizingTabCtrlBar)
    # public:  (we are all consenting adults here)
    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support
    #}}AFX_VIRTUAL

    # Implementierung
    # public:  (we are all consenting adults here)
    def GetActiveView(self) -> "CView": ...
    def GetView(self, nView) -> "CView": ...
    def GetView(self, pViewClass) -> "CView": ...
    def AddView(self, lpszLabel, pViewClass, pContext=None) -> "BOOL": ...
    def RemoveView(self, nView) -> None: ...
    def __del__(self): ...

    self.m_tabctrl: "CTabCtrl" = None

    # Generierte Nachrichtenzuordnungsfunktionen
    # protected:  (we are all consenting adults here)
    self.m_nActiveTab: "int" = None
    self.m_pActiveView: "CView" = None
    CList <TCB_ITEM *,TCB_ITEM *> m_views
    self.m_images: "CImageList" = None
    #{{AFX_MSG(CSizingTabCtrlBar)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnTabSelChange(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnPaint(self) -> "afx_msg void": ...
    def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonDblClk(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnRButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnRButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnWindowPosChanged(self, lpwndpos) -> "afx_msg void": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    #///////////////////////////////////////////////////////////////////////////

    #{{AFX_INSERT_LOCATION}}
    # Microsoft Developer Studio f?t zus?zliche Deklarationen unmittelbar vor der vorhergehenden Zeile ein.

    # #endif // AFX_SIZINGTABCTRLBAR_H__3804CCE3_C325_11D1_91F5_B4375BB20A38__INCLUDED_
