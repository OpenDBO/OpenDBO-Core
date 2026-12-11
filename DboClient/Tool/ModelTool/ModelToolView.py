# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/ModelToolView.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool/ModelToolView.cpp` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ModelToolView.cpp : implementation of the CModelToolView class
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool import *  # noqa: F403 (it is fine)

from ModelToolDoc import *  # noqa: F403 (it is fine)
from ModelToolView import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CModelToolView

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def ON_WM_SIZE():
            def END_MESSAGE_MAP():

                # CModelToolView construction/destruction

                def __init__(self):
                    pass  # TODO(snake): port the rest of this
                    # TODO: add construction code here


def __del__(self):
    pass  # TODO(snake): port the rest of this

def PreCreateWindow(self, cs) -> "BOOL":
    # TODO: Modify the Window class or styles here by modifying
    #  the CREATESTRUCT cs

    return CView.PreCreateWindow(cs)

# CModelToolView drawing

def OnDraw(self, pDC) -> None:
    pDoc = GetDocument()
    ASSERT_VALID(pDoc)
    if not pDoc:
        return

    # TODO: add draw code for native data here


# CModelToolView diagnostics

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CView.AssertValid()

def Dump(self, dc) -> None:
    CView.Dump(dc)

def GetDocument(self) -> "CModelToolDoc":  # non-debug version is inline
    ASSERT(m_pDocument.IsKindOf(RUNTIME_CLASS(CModelToolDoc)))
    return m_pDocument
# #endif //_DEBUG


# CModelToolView message handlers

def PreTranslateMessage(self, pMsg) -> "BOOL":
    # TODO: Add your specialized code here and/or call the base class
    return CView.PreTranslateMessage(pMsg)

def OnSize(self, nType, cx, cy) -> None:
    CView.OnSize(nType, cx, cy)

    a = 0
