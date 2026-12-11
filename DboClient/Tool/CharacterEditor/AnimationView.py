# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/AnimationView.py

Python module, lovingly hand-ported from `DboClient/Tool/CharacterEditor/AnimationView.cpp` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# AnimationView.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from CharacterEditor import *  # noqa: F403 (it is fine)
from AnimationView import *  # noqa: F403 (it is fine)
from ..animationview import *  # noqa: F403 (it is fine)


# CAnimationView

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def END_MESSAGE_MAP():


            # CAnimationView 그리기입니다.

            def OnDraw(self, pDC) -> None:
                pDoc = GetDocument()
                # TODO: 여기에 그리기 코드를 추가합니다.


# CAnimationView 진단입니다.

# #ifdef _DEBUG  (preprocessor? i barely know her)
def AssertValid(self) -> None:
    CView.AssertValid()

def Dump(self, dc) -> None:
    CView.Dump(dc)
# #endif //_DEBUG


# CAnimationView 메시지 처리기입니다.

def OnInitialUpdate(self) -> None:
    CView.OnInitialUpdate()

    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
    m_AnimationTreeDialog.Create(IDD_ANIMASSETDLG, self)
    m_AnimationSetDialog.Create(IDD_ANIMASSETANIMSETDLG, self)

    m_AnimationTreeDialog.ShowWindow(SW_SHOW)
    m_AnimationSetDialog.ShowWindow(SW_SHOW)

def OnSize(self, nType, cx, cy) -> None:
    CView.OnSize(nType, cx, cy)
    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    if m_AnimationTreeDialog.GetSafeHwnd():
        m_AnimationTreeDialog.MoveWindow(0, 0, cx, 300)

    if m_AnimationSetDialog.GetSafeHwnd():
        m_AnimationSetDialog.MoveWindow(0, 300, cx, 300 + 250)
