# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/CharacterEditorView.py

Python module, lovingly hand-ported from `DboClient/Tool/CharacterEditor/CharacterEditorView.cpp` (120 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# CharacterEditorView.cpp : CCharacterEditorView 클래스의 구현
#

from stdafx import *  # noqa: F403 (it is fine)
from DboCharacterApplication import *  # noqa: F403 (it is fine)
from CharacterEditor import *  # noqa: F403 (it is fine)

from CharacterEditorDoc import *  # noqa: F403 (it is fine)
from CharacterEditorView import *  # noqa: F403 (it is fine)
from ..charactereditorview import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CCharacterEditorView

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        # 표준 인쇄 명령입니다.
        def ON_COMMAND(arg0, OnFilePrint):
            def ON_COMMAND(arg0, OnFilePrint):
                def ON_COMMAND(arg0, OnFilePrintPreview):
                    def ON_WM_SIZE():
                        def END_MESSAGE_MAP():

                            # CCharacterEditorView 생성/소멸

                            def __init__(self):
                                pass  # TODO(snake): port the rest of this
                                # TODO: 여기에 생성 코드를 추가합니다.


def __del__(self):
    pass  # TODO(snake): port the rest of this

def PreCreateWindow(self, cs) -> "BOOL":
    # TODO: CREATESTRUCT cs를 수정하여 여기에서
    # Window 클래스 또는 스타일을 수정합니다.

    return CView.PreCreateWindow(cs)

# CCharacterEditorView 그리기

def OnDraw(self, pDC) -> None:
    pDoc = GetDocument()
    ASSERT_VALID(pDoc)
    if not pDoc:
        return

    # TODO: 여기에 원시 데이터에 대한 그리기 코드를 추가합니다.


# CCharacterEditorView 인쇄

def OnPreparePrinting(self, pInfo) -> "BOOL":
    # 기본적인 준비
    return DoPreparePrinting(pInfo)

def OnBeginPrinting(self, pDC, pInfo) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: 인쇄하기 전에 추가 초기화 작업을 추가합니다.

def OnEndPrinting(self, pDC, pInfo) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: 인쇄 후 정리 작업을 추가합니다.


# CCharacterEditorView 진단

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CView.AssertValid()

def Dump(self, dc) -> None:
    CView.Dump(dc)

def GetDocument(self) -> "CCharacterEditorDoc":  # 디버그되지 않은 버전은 인라인으로 지정됩니다.
    ASSERT(m_pDocument.IsKindOf(RUNTIME_CLASS(CCharacterEditorDoc)))
    return m_pDocument
# #endif //_DEBUG


# CCharacterEditorView 메시지 처리기

def OnSize(self, nType, cx, cy) -> None:
    CView.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    rc: "RECT" = None
    GetClientRect(rc)
    CDboCharacterApplication.GetInstance().Resize(rc.right-rc.left, rc.bottom - rc.top, True)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
    theApp.m_DboApplication.WndProc(pMsg.hwnd, pMsg.message, pMsg.wParam, pMsg.lParam)
    return CView.PreTranslateMessage(pMsg)
