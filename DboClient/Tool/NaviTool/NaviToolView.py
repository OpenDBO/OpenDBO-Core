# -*- coding: utf-8 -*-
"""
DboClient/Tool/NaviTool/NaviToolView.py

Python module, lovingly hand-ported from `DboClient/Tool/NaviTool/NaviToolView.cpp` (101 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# NaviToolView.cpp : CNaviToolView 클래스의 구현
#

from stdafx import *  # noqa: F403 (it is fine)
from NaviTool import *  # noqa: F403 (it is fine)

from NaviToolDoc import *  # noqa: F403 (it is fine)
from NaviToolView import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CNaviToolView

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        # 표준 인쇄 명령입니다.
        def ON_COMMAND(arg0, OnFilePrint):
            def ON_COMMAND(arg0, OnFilePrint):
                def ON_COMMAND(arg0, OnFilePrintPreview):
                    def END_MESSAGE_MAP():

                        # CNaviToolView 생성/소멸

                        def __init__(self):
                            pass  # TODO(snake): port the rest of this
                            # TODO: 여기에 생성 코드를 추가합니다.


def __del__(self):
    pass  # TODO(snake): port the rest of this

def PreCreateWindow(self, cs) -> "BOOL":
    # TODO: CREATESTRUCT cs를 수정하여 여기에서
    #  Window 클래스 또는 스타일을 수정합니다.

    return CView.PreCreateWindow(cs)

# CNaviToolView 그리기

def OnDraw(self, pDC) -> None:
    pDoc = GetDocument()
    ASSERT_VALID(pDoc)
    if not pDoc:
        return

    # TODO: 여기에 원시 데이터에 대한 그리기 코드를 추가합니다.


# CNaviToolView 인쇄

def OnPreparePrinting(self, pInfo) -> "BOOL":
    # 기본적인 준비
    return DoPreparePrinting(pInfo)

def OnBeginPrinting(self, pDC, pInfo) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: 인쇄하기 전에 추가 초기화 작업을 추가합니다.

def OnEndPrinting(self, pDC, pInfo) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: 인쇄 후 정리 작업을 추가합니다.


# CNaviToolView 진단

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CView.AssertValid()

def Dump(self, dc) -> None:
    CView.Dump(dc)

def GetDocument(self) -> "CNaviToolDoc":  # 디버그되지 않은 버전은 인라인으로 지정됩니다.
    ASSERT(m_pDocument.IsKindOf(RUNTIME_CLASS(CNaviToolDoc)))
    return m_pDocument
# #endif //_DEBUG
def OnWndMsg(self, message, wParam, lParam, pResult) -> "BOOL":
    return CView.OnWndMsg(message, wParam, lParam, pResult)
