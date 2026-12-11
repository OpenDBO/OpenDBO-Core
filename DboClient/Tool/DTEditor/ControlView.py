# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/ControlView.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/ControlView.cpp` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ControlView.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from DTEditor import *  # noqa: F403 (it is fine)
from ControlView import *  # noqa: F403 (it is fine)


# CControlView

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CResizeFormView(CControlView::IDD)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CResizeFormView.DoDataExchange(pDX)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():


        # CControlView 진단입니다.

        # #ifdef _DEBUG  (preprocessor? i barely know her)
        def AssertValid(self) -> None:
            CResizeFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CResizeFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CControlView 메시지 처리기입니다.
