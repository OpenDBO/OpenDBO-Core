# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/TableEditorView.py

Python module, lovingly hand-ported from `DboClient/Tool/TableEditor/TableEditorView.cpp` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# TableEditorView.cpp : implementation of the CTableEditorView class
#

from pch import *  # noqa: F403 (it is fine)
from framework import *  # noqa: F403 (it is fine)
# SHARED_HANDLERS can be defined in an ATL project implementing preview, thumbnail
# and search filter handlers and allows sharing of document code with that project.
# #ifndef SHARED_HANDLERS  (preprocessor? i barely know her)
from TableEditor import *  # noqa: F403 (it is fine)
# #endif

from TableEditorDoc import *  # noqa: F403 (it is fine)
from TableEditorView import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG
new = DEBUG_NEW
# #endif


# CTableEditorView

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def ON_WM_CONTEXTMENU():
            def ON_WM_RBUTTONUP():
                def END_MESSAGE_MAP():

                    # CTableEditorView construction/destruction

                    def __init__(self):
                        pass  # TODO(snake): port the rest of this
                        # TODO: add construction code here


def __del__(self):
    pass  # TODO(snake): port the rest of this

def PreCreateWindow(self, cs) -> "BOOL":
    # TODO: Modify the Window class or styles here by modifying
    #  the CREATESTRUCT cs

    return CView.PreCreateWindow(cs)

# CTableEditorView drawing

def OnDraw(self, pDC) -> None:
    pDoc = GetDocument()
    ASSERT_VALID(pDoc)
    if not pDoc:
        return

    # TODO: add draw code for native data here

def OnRButtonUp(self, nFlags, point) -> None:
    ClientToScreen(point)
    OnContextMenu(self, point)

def OnContextMenu(self, pWnd, point) -> None:
    # #ifndef SHARED_HANDLERS
    theApp.GetContextMenuManager().ShowPopupMenu(IDR_POPUP_EDIT, point.x, point.y, self, True)
    # #endif


# CTableEditorView diagnostics

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CView.AssertValid()

def Dump(self, dc) -> None:
    CView.Dump(dc)

def GetDocument(self) -> "CTableEditorDoc":  # non-debug version is inline
    ASSERT(m_pDocument.IsKindOf(RUNTIME_CLASS(CTableEditorDoc)))
    return m_pDocument
# #endif //_DEBUG


# CTableEditorView message handlers
