# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/_2DParticleEditorView.py

Python module, lovingly hand-ported from `DboClient/Tool/2DParticleEditor/2DParticleEditorView.cpp` (101 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# 2DParticleEditorView.cpp : implementation of the CMy2DParticleEditorView class
#

from stdafx import *  # noqa: F403 (it is fine)
from 2DParticleEditor import *  # noqa: F403 (it is fine)

from 2DParticleEditorDoc import *  # noqa: F403 (it is fine)
from 2DParticleEditorView import *  # noqa: F403 (it is fine)

from InfomationPane import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif

CMy2DParticleEditorView* CMy2DParticleEditorView.m_pInstance = None

# CMy2DParticleEditorView

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def ON_WM_MOUSEMOVE():
            def END_MESSAGE_MAP():

                # CMy2DParticleEditorView construction/destruction

                def __init__(self):
                    # TODO: add construction code here
                    m_pInstance = self

def __del__(self):
    pass  # TODO(snake): port the rest of this

def PreCreateWindow(self, cs) -> "BOOL":
    # TODO: Modify the Window class or styles here by modifying
    #  the CREATESTRUCT cs

    return CView.PreCreateWindow(cs)

# CMy2DParticleEditorView drawing

def OnDraw(self, pDC) -> None:
    pDoc = GetDocument()
    ASSERT_VALID(pDoc)
    if not pDoc:
        return

    # TODO: add draw code for native data here


# CMy2DParticleEditorView diagnostics

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CView.AssertValid()

def Dump(self, dc) -> None:
    CView.Dump(dc)

def GetDocument(self) -> "CMy2DParticleEditorDoc":  # non-debug version is inline
    ASSERT(m_pDocument.IsKindOf(RUNTIME_CLASS(CMy2DParticleEditorDoc)))
    return m_pDocument
# #endif //_DEBUG


# CMy2DParticleEditorView message handlers

def OnMouseMove(self, nFlags, point) -> None:

    CView.OnMouseMove(nFlags, point)

def OnInitialUpdate(self) -> None:
    CView.OnInitialUpdate()

def SetViewCenterPbOffset(self) -> None:
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
    rect: "CRect" = None
    GetWindowRect( rect )

    GetParticleApp().SetParticleBoxOffsetXY( rect.Width()/2, rect.Height()/2 )
