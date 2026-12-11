# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/GUIDebugView.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/GUIDebugView.cpp` (86 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# GUIDebugView.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from GUIEditor import *  # noqa: F403 (it is fine)
from GUIDebugView import *  # noqa: F403 (it is fine)
from GUIResourceView import *  # noqa: F403 (it is fine)

g_pDebugView = None

# CGUIDebugView

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def END_MESSAGE_MAP():


            # CGUIDebugView 그리기입니다.

            def OnInitialUpdate(self) -> None:
                CScrollView.OnInitialUpdate()

                sizeTotal: "CSize" = None
                # TODO: 이 뷰의 전체 크기를 계산합니다.
                sizeTotal.cx = sizeTotal.cy = 100
                SetScrollSizes(MM_TEXT, sizeTotal)

def OnDraw(self, pDC) -> None:
    pDoc = GetDocument()
    # TODO: 여기에 그리기 코드를 추가합니다.

    if g_DevILImage.IsLoaded():
        rect = g_pResourceView.GetSelectRect()
        g_DevILImage.DrawMemDC( pDC, rect.left, rect.top, 0, 0, rect.Width(), rect.Height() )


# CGUIDebugView 진단입니다.

# #ifdef _DEBUG  (preprocessor? i barely know her)
def AssertValid(self) -> None:
    CScrollView.AssertValid()

def Dump(self, dc) -> None:
    CScrollView.Dump(dc)
# #endif //_DEBUG


# CGUIDebugView 메시지 처리기입니다.

def OnSize(self, nType, cx, cy) -> None:
    CScrollView.OnSize(nType, cx, cy)

    # TODO: Add your message handler code here
    if g_DevILImage.IsLoaded():
        rect = g_pResourceView.GetSelectRect()
        sizeRect: "CSize" = None
        sizeRect.cx = rect.Width()
        sizeRect.cy = rect.Height()

        SetScrollSizes( MM_TEXT, sizeRect )
