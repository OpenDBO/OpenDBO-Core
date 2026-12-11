# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/AnimationView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/CharacterEditor/AnimationView.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CAnimationView 뷰입니다.
from AnimationTreeDialog import *  # noqa: F403 (it is fine)
from AnimationSetDialog import *  # noqa: F403 (it is fine)

class CAnimationView(CView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # 동적 만들기에 사용되는 protected 생성자입니다.
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    self.m_AnimationTreeDialog: "CAnimationTreeDialog" = None
    self.m_AnimationSetDialog: "CAnimationSetDialog" = None
    # public:  (we are all consenting adults here)
    def OnDraw(self, pDC) -> None: ...  # 이 뷰를 그리기 위해 재정의되었습니다.
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
