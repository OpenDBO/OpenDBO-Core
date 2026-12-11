# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/GUIControlView.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/GUIControlView.cpp` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# GUIControlView.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from GUIEditor import *  # noqa: F403 (it is fine)
from GUIControlView import *  # noqa: F403 (it is fine)

g_pControlView = None

# CGUIControlView

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CFormView(CGUIControlView::IDD)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CFormView.DoDataExchange(pDX)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():


        # CGUIControlView 진단입니다.

        # #ifdef _DEBUG  (preprocessor? i barely know her)
        def AssertValid(self) -> None:
            CFormView.AssertValid()

def Dump(self, dc) -> None:
    CFormView.Dump(dc)
# #endif //_DEBUG


# CGUIControlView 메시지 처리기입니다.
