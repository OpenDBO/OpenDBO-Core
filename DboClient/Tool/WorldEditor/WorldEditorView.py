# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/WorldEditorView.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/WorldEditorView.cpp` (121 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# WorldEditorView.cpp : CWorldEditorView 클래스의 구현
#

from stdafx import *  # noqa: F403 (it is fine)
from WorldEditor import *  # noqa: F403 (it is fine)

from WorldEditorDoc import *  # noqa: F403 (it is fine)
from WorldEditorView import *  # noqa: F403 (it is fine)
from CEditorApplication import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CWorldEditorView

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        # 표준 인쇄 명령입니다.
        def ON_COMMAND(arg0, OnFilePrint):
            def ON_COMMAND(arg0, OnFilePrint):
                def ON_COMMAND(arg0, OnFilePrintPreview):
                    def ON_WM_MOUSEWHEEL():
                        def ON_WM_SIZE():
                            def END_MESSAGE_MAP():

                                # CWorldEditorView 생성/소멸

                                def __init__(self):
                                    pass  # TODO(snake): port the rest of this
                                    # TODO: 여기에 생성 코드를 추가합니다.



def __del__(self):
    pass  # TODO(snake): port the rest of this

def PreCreateWindow(self, cs) -> "BOOL":
    # TODO: CREATESTRUCT cs를 수정하여 여기에서
    # Window 클래스 또는 스타일을 수정합니다.

    return CView.PreCreateWindow(cs)

# CWorldEditorView 그리기

def OnDraw(self, pDC) -> None:
    pDoc = GetDocument()
    ASSERT_VALID(pDoc)
    if not pDoc:
        return

    # TODO: 여기에 원시 데이터에 대한 그리기 코드를 추가합니다.


# CWorldEditorView 인쇄

def OnPreparePrinting(self, pInfo) -> "BOOL":
    # 기본적인 준비
    return DoPreparePrinting(pInfo)

def OnBeginPrinting(self, pDC, pInfo) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: 인쇄하기 전에 추가 초기화 작업을 추가합니다.

def OnEndPrinting(self, pDC, pInfo) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: 인쇄 후 정리 작업을 추가합니다.


# CWorldEditorView 진단

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CView.AssertValid()

def Dump(self, dc) -> None:
    CView.Dump(dc)

def GetDocument(self) -> "CWorldEditorDoc":  # 디버그되지 않은 버전은 인라인으로 지정됩니다.
    ASSERT(m_pDocument.IsKindOf(RUNTIME_CLASS(CWorldEditorDoc)))
    return m_pDocument
# #endif //_DEBUG


# CWorldEditorView 메시지 처리기

def OnMouseWheel(self, nFlags, zDelta, pt) -> "BOOL":
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    g_pEngineApp.OnMouseWheel( zDelta )
    return CView.OnMouseWheel(nFlags, zDelta, pt)

def OnSize(self, nType, cx, cy) -> None:
    CView.OnSize(nType, cx, cy)

    # the engine renders into this view without its own window procedure, so it is told the new size here
    if g_pEngineApp != None and g_pEngineApp.GetHWnd() == GetSafeHwnd() and nType != SIZE_MINIMIZED:
        CNtlApplication(g_pEngineApp).Resize(cx, cy, True, False)
